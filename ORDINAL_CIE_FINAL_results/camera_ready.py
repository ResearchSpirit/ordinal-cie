"""Camera-ready analyses of ORDINAL-CIE, computed from the stored test predictions only.

Usage: python camera_ready.py <project root>      results: <project root>/camera_ready/
"""
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from matplotlib.lines import Line2D

ROOT = Path(sys.argv[1]).resolve()
PRED, STATS, OUT = ROOT / "predictions", ROOT / "statistics", ROOT / "camera_ready"
FIG = OUT / "figures"
FIG.mkdir(parents=True, exist_ok=True)

SPLITS = json.loads((ROOT / "configs/split_manifest.json").read_text("utf8"))["splits"]
CONFIG = json.loads((ROOT / "configs/config.json").read_text("utf8"))
DATASETS, HEADS, SEEDS = list(SPLITS), CONFIG["heads"], CONFIG["seed_list"]
KS = {d: len(s["train_class_counts"]) for d, s in SPLITS.items()}
MAJ = {d: s["majority_grade_train"] for d, s in SPLITS.items()}
FOLDER = {"fp32": "fp32", "fp32_ft": "fp32_ft", "ptq": "ptq", "qat_a0": "qat",
          "qat_a1": "odg_qat", "qat_a2": "odg_qat", "odg_qat": "odg_qat"}
INT8 = ["ptq", "qat_a0", "qat_a1", "qat_a2", "odg_qat"]
ODG = INT8[2:]
N_BOOT, SEED = CONFIG["n_bootstrap"], CONFIG["bootstrap_seed"]
MARGIN, THR = CONFIG["qwk_noninferiority_margin"], CONFIG["min_ocie_effect"]
CELLS = [(d, h, c) for d in DATASETS for h in HEADS for c in INT8 if h == "coral" or c not in ODG]


# ---------------------------------------------------------------- loading
def read(ds, head, seed, cond, split="test"):
    f = PRED / FOLDER[cond] / f"paper__{ds}__{head}__seed{seed}__{split}__{cond}.csv"
    return pd.read_csv(f, dtype={"sample_id": str, "group_id": str}).sort_values(
        "sample_id", ignore_index=True)


def logit_key(d):
    return d[[c for c in d if c.startswith("z_")]].astype(str).agg("|".join, axis=1)


class Cell:
    """Aligned FP32 / compressed predictions of one dataset x head x condition, all seeds."""

    def __init__(self, ds, head, cond, ref="fp32"):
        self.K, self.m = KS[ds], MAJ[ds]
        a = [read(ds, head, s, ref) for s in SEEDS]
        b = [read(ds, head, s, cond) for s in SEEDS]
        for x, y in zip(a, b):
            assert (x.sample_id.values == y.sample_id.values).all()
            assert (x.sample_id.values == a[0].sample_id.values).all()
        self.f32 = a
        self.y = a[0].y_true.to_numpy(int)
        self.g = pd.factorize(a[0].group_id, sort=True)[0]
        self.pf = np.stack([x.pred.to_numpy(int) for x in a])
        self.pc = np.stack([x.pred.to_numpy(int) for x in b])
        k = self.K - 1
        self.delta = (self.pc - self.pf) / k
        self.ocie = np.abs(self.delta)
        self.h = (np.abs(self.pc - self.y) - np.abs(self.pf - self.y)) / k
        self.harmful, self.benef = self.h > 0, self.h < 0
        self.mai = (np.abs(self.pf - self.m) - np.abs(self.pc - self.m)) / k


# ---------------------------------------------------------------- statistics
def cluster_sums(x, g):
    return np.bincount(g, weights=x, minlength=g.max() + 1)


_PICKS = {}


def picks(C, seed):
    """Bootstrap cluster multiplicities, drawn exactly as in the notebook."""
    if (C, seed) not in _PICKS:
        rng = np.random.default_rng(seed)
        W = np.empty((N_BOOT, C), np.float32)
        for b in range(N_BOOT):
            W[b] = np.bincount(rng.integers(0, C, size=C), minlength=C)
        _PICKS.clear()
        _PICKS[(C, seed)] = W
    return _PICKS[(C, seed)]


def boot_mean(x, g):
    W = picks(g.max() + 1, SEED)
    r = (W @ cluster_sums(x, g)) / (W @ np.bincount(g).astype(float))
    return x.mean(), *np.percentile(r, [2.5, 97.5])


def signflip_p(x, g, seed):
    rng = np.random.default_rng(seed)
    s = rng.choice([-1.0, 1.0], size=(N_BOOT, g.max() + 1))
    m = np.abs(s @ cluster_sums(x, g)) / len(x)
    return ((m >= abs(x.mean()) - 1e-15).sum() + 1) / (N_BOOT + 1)


def holm(p):
    p = np.asarray(p, float)
    o, adj, run = np.argsort(p), np.empty(len(p)), 0.0
    for r, i in enumerate(o):
        run = max(run, (len(p) - r) * p[i])
        adj[i] = min(1.0, run)
    return adj


def qwk_from_conf(O, K):
    i, j = np.meshgrid(np.arange(K), np.arange(K), indexing="ij")
    w = ((i - j) ** 2 / (K - 1) ** 2).ravel()
    O = O.reshape(-1, K, K)
    E = np.einsum("bi,bj->bij", O.sum(2), O.sum(1)) / O.sum((1, 2))[:, None, None]
    return 1 - O.reshape(len(O), -1) @ w / (E.reshape(len(O), -1) @ w)


def conf(y, p, g, K):
    C = g.max() + 1
    return np.bincount(g * K * K + y * K + p, minlength=C * K * K).reshape(C, K * K).astype(np.float32)


def boot_qwk(c):
    W = picks(c.g.max() + 1, SEED + 3)
    est, rep = [], []
    for s in range(3):
        A, B = conf(c.y, c.pf[s], c.g, c.K), conf(c.y, c.pc[s], c.g, c.K)
        est.append((qwk_from_conf(B.sum(0), c.K) - qwk_from_conf(A.sum(0), c.K))[0])
        rep.append(qwk_from_conf((W @ B).astype(float), c.K) - qwk_from_conf((W @ A).astype(float), c.K))
    lo, hi = np.percentile(np.mean(rep, 0), [2.5, 97.5])
    return np.mean(est), lo, hi


def verdict(lo, hi, m=MARGIN):
    return "NON_INFERIOR" if lo > -m else ("INFERIOR" if hi <= -m else "INCONCLUSIVE")


def qwk_mean(c, p):
    return [qwk_from_conf(conf(c.y, p[s], c.g * 0, c.K).sum(0), c.K)[0] for s in range(3)]


def main_rows(ds):
    rows = []
    # QWK first, then means, so that the bootstrap draws are reused
    cells = {(h, k): Cell(ds, h, k)
             for d, h, k in CELLS if d == ds}
    q = {k: boot_qwk(c) for k, c in cells.items()}
    for (h, k), c in cells.items():
        o, sd, ma = (boot_mean(x.mean(0), c.g) for x in (c.ocie, c.delta, c.mai))
        hb = c.harmful.mean(0) - c.benef.mean(0)
        qf, qc = qwk_mean(c, c.pf), qwk_mean(c, c.pc)
        rows.append(dict(
            dataset=ds, head=h, condition=k, n=len(c.y), n_clusters=c.g.max() + 1,
            qwk_fp32=np.mean(qf), qwk_fp32_sd=np.std(qf, ddof=1), qwk_int8=np.mean(qc),
            retention=np.mean(np.array(qc) / qf), dqwk=q[h, k][0], dqwk_lo=q[h, k][1],
            dqwk_hi=q[h, k][2], qwk_verdict=verdict(*q[h, k][1:]),
            ocie=o[0], ocie_lo=o[1], ocie_hi=o[2], sdi=sd[0], sdi_lo=sd[1], sdi_hi=sd[2],
            mai=ma[0], changed=(c.pc != c.pf).mean(), harm=c.harmful.mean(),
            benef=c.benef.mean(), harm_minus_benef=hb.mean(),
            p_sdi=signflip_p(c.delta.mean(0), c.g, SEED + 2),
            p_mai=signflip_p(c.mai.mean(0), c.g, SEED + 2),
            p_hb=signflip_p(hb, c.g, SEED + 1)))
    return pd.DataFrame(rows)


def finish_main(parts):
    """Holm correction over the RQ1 family needs the p-values of all three datasets."""
    d = pd.concat(parts, ignore_index=True)
    adj = holm(d[["p_sdi", "p_mai", "p_hb"]].to_numpy().ravel()).reshape(-1, 3)
    d[["holm_sdi", "holm_mai", "holm_hb"]] = adj
    d["sdi_supported"] = (d.holm_sdi < .05) & (d.sdi.abs() >= THR)
    d["mai_supported"] = (d.holm_mai < .05) & (d.mai.abs() >= THR)
    d["original_inferential_rule"] = (d.qwk_verdict == "NON_INFERIOR") & (
        d.sdi_supported | d.mai_supported | (d.ocie >= 2 * THR))
    return d


# ---------------------------------------------------------------- reviewer analyses
def control_table(ds):
    rows = []
    for h in HEADS:
        c = {k: Cell(ds, h, k) for k in ("fp32_ft", "ptq", "qat_a0")}
        x = {k: v.ocie.mean(0) for k, v in c.items()}
        g = c["ptq"].g
        q = boot_mean(x["qat_a0"] - x["fp32_ft"], g)
        p = boot_mean(x["ptq"] - x["fp32_ft"], g)
        rows.append(dict(dataset=ds, head=h, ocie_ptq=x["ptq"].mean(), ocie_ft=x["fp32_ft"].mean(),
                         ocie_qat=x["qat_a0"].mean(), qat_minus_ft=q[0], qat_lo=q[1], qat_hi=q[2],
                         ptq_minus_ft=p[0], ptq_lo=p[1], ptq_hi=p[2],
                         ft_share_of_qat=x["fp32_ft"].mean() / x["qat_a0"].mean(),
                         harm_ptq=c["ptq"].harmful.mean(), harm_ft=c["fp32_ft"].harmful.mean(),
                         harm_qat=c["qat_a0"].harmful.mean()))
    return pd.DataFrame(rows)


def deciles():
    """Seed-averaged harmful drift by margin decile; each image is ranked by the margin of the
    checkpoint its INT8 model was derived from."""
    rows = []
    for ds, h, k in CELLS:
        if h != "coral" or k in ("qat_a1", "qat_a2"):
            continue
        c = Cell(ds, h, k)
        n, ev = np.zeros(10, int), np.zeros(10, int)
        for s in range(3):
            r = pd.Series(c.f32[s].margin.to_numpy()).rank(method="first").to_numpy() - 1
            b = (r * 10 // len(r)).astype(int)
            n += np.bincount(b, minlength=10)
            ev += np.bincount(b, weights=c.harmful[s], minlength=10).astype(int)
        assert abs(ev.sum() / n.sum() - c.harmful.mean()) < 1e-12
        rows += [dict(dataset=ds, condition=k, decile=i + 1, n_image_seed=n[i], harmful=ev[i],
                      rate=ev[i] / n[i], table2_rate=c.harmful.mean()) for i in range(10)]
    return pd.DataFrame(rows)


def rq2():
    """Pooled logit: one row per image and seed; SEs clustered on the split group, so the three
    rows of an image and all images of one group share a cluster."""
    rows, z = [], lambda v: (v - v.mean()) / v.std()
    for ds, h, k in CELLS:
        if k in ("qat_a1", "qat_a2"):
            continue
        c = Cell(ds, h, k)
        cnt = np.array(SPLITS[ds]["train_class_counts"], float)
        raw = np.concatenate([f.margin.to_numpy() for f in c.f32])
        X = pd.DataFrame({
            "log_margin": z(np.log(np.maximum(raw, 1e-3))),
            "log_freq": z(np.tile(np.log(cnt / cnt.sum())[c.y], 3)),
            "confidence": z(np.concatenate([f.confidence.to_numpy() for f in c.f32])),
            "edge": np.tile(((c.y == 0) | (c.y == c.K - 1)).astype(float), 3),
            "fp32_error": z(np.abs(c.pf - c.y).ravel().astype(float))})
        y, g = c.harmful.ravel().astype(float), np.tile(c.g, 3)
        for scale, XX in (("log_margin", X), ("raw_margin", X.assign(log_margin=z(raw)))):
            info = dict(dataset=ds, head=h, condition=k, scale=scale, events=int(y.sum()),
                        rows=len(y), clusters=int(g.max() + 1), raw_margin_sd=raw.std(),
                        raw_margin_median=np.median(raw))
            try:
                r = sm.Logit(y, sm.add_constant(XX)).fit(
                    disp=0, method="bfgs", maxiter=1000, cov_type="cluster",
                    cov_kwds={"groups": g})
            except np.linalg.LinAlgError:       # too few events: report "not estimable"
                rows += [dict(info, predictor=v, converged=False) for v in ("log_margin", "log_freq")]
                continue
            for v in ("log_margin", "log_freq"):
                rows.append(dict(info, predictor=v, coef=r.params[v], se=r.bse[v], p=r.pvalues[v],
                                 odds_ratio=np.exp(r.params[v]), lo=r.conf_int().loc[v, 0],
                                 hi=r.conf_int().loc[v, 1],
                                 converged=bool(r.mle_retvals["converged"])))
    d = pd.DataFrame(rows)
    for s in d.scale.unique():
        m = (d.scale == s) & d.p.notna()
        d.loc[m, "p_holm"] = holm(d.loc[m, "p"])
    return d


def rq3(ds):
    rows = []
    cs = {k: Cell(ds, "coral", k, ref="qat_a0") for k in ODG}
    q = {k: boot_qwk(c) for k, c in cs.items()}
    base = Cell(ds, "coral", "qat_a0").harmful.mean(0)
    for k in ODG:
        new = Cell(ds, "coral", k).harmful.mean(0)
        e = boot_mean(new - base, cs[k].g)
        rows.append(dict(dataset=ds, arm=k, harm_a0=base.mean(), harm=new.mean(), diff=e[0],
                         lo=e[1], hi=e[2], qwk=np.mean(qwk_mean(cs[k], cs[k].pc)),
                         dqwk_vs_a0=q[k][0], dqwk_lo=q[k][1], dqwk_hi=q[k][2],
                         qwk_verdict=verdict(*q[k][1:])))
    return pd.DataFrame(rows)


def subgroup():
    """Adience age groups: harmful drift, net harm and the largest between-group gap."""
    rows, names = [], ["0-2", "4-6", "8-12", "15-20", "25-32", "38-43", "48-53", "60+"]
    for h in HEADS:
        for k in ("ptq", "qat_a0"):
            c = Cell("adience", h, k)
            W = picks(c.g.max() + 1, SEED)
            hs, reps = c.harmful.mean(0), []
            for a in range(8):
                m = (c.y == a).astype(float)
                num, den = W @ cluster_sums(hs * m, c.g), W @ cluster_sums(m, c.g)
                rp = num / np.where(den > 0, den, np.nan)
                reps.append(rp)
                lo, hi = np.nanpercentile(rp, [2.5, 97.5])
                w = c.y == a
                rows.append(dict(head=h, condition=k, age=names[a], n=int(w.sum()),
                                 subjects=len(np.unique(c.g[w])), harm=hs[w].mean(), lo=lo, hi=hi,
                                 benef=c.benef[:, w].mean(), ocie=c.ocie[:, w].mean(),
                                 sdi=c.delta[:, w].mean(),
                                 recall_fp32=(c.pf[:, w] == a).mean(), recall_int8=(c.pc[:, w] == a).mean()))
    return pd.DataFrame(rows)


def transitions():
    rows = []
    for h in HEADS:
        for k in ("ptq", "qat_a0"):
            c = Cell("aptos", h, k)
            T = np.bincount((c.pf * 5 + c.pc).ravel(), minlength=25).reshape(5, 5)
            rows += [dict(head=h, condition=k, fp32_grade=i, int8_grade=j, count=T[i, j],
                          row_pct=100 * T[i, j] / max(T[i].sum(), 1)) for i in range(5) for j in range(5)]
    return pd.DataFrame(rows)


def identical_outputs():
    """Test images whose FP32 logits equal those of a train/val image for every seed. Duplicate
    grouping should leave none; large groups would mean a placeholder image is still present."""
    out = {}
    for ds in DATASETS:
        k = {s: pd.concat([logit_key(read(ds, "coral", x, "fp32", s)) for x in SEEDS], axis=1)
             .agg("#".join, axis=1) for s in ("val", "test")}
        out[ds] = dict(test_images=len(k["test"]), test_in_val=int(k["test"].isin(k["val"]).sum()),
                       largest_identical_group=int(k["test"].value_counts().iloc[0]))
    return out


def sensitivity(t):
    a = [dict(kind="ocie_threshold", value=v, retention_and_ocie_point=int(((t.retention >= .98) & (t.ocie > v)).sum()),
              retention_and_ocie_ci=int(((t.retention >= .98) & (t.ocie_lo > v)).sum()),
              noninferior_and_ocie_ci=int(((t.qwk_verdict == "NON_INFERIOR") & (t.ocie_lo > v)).sum()),
              sdi_supported=int(((t.holm_sdi < .05) & (t.sdi.abs() >= v)).sum()))
         for v in (.0025, .005, .0075, .01, .015, .02)]
    b = [dict(kind="qwk_margin", value=m, **{v.lower(): int(sum(verdict(l, h, m) == v for l, h in
              zip(t.dqwk_lo, t.dqwk_hi))) for v in ("NON_INFERIOR", "INCONCLUSIVE", "INFERIOR")})
         for m in (.005, .01, .015, .02, .03)]
    c = [dict(kind="retention_floor", value=r, retention_and_ocie_ci=int(((t.retention >= r) & (t.ocie_lo > THR)).sum()),
              passing=int((t.retention >= r).sum())) for r in (.97, .98, .99, .995)]
    return pd.DataFrame(a + b + c)


def reproduce_stored(t):
    a = pd.read_csv(STATS / "rq1_qwk_noninferiority.csv").merge(t, on=["dataset", "head", "condition"])
    b = pd.read_csv(STATS / "rq1_drift_tests.csv")
    o = b[b.quantity == "O-CIE"].merge(t, on=["dataset", "head", "condition"])
    s = b[b.quantity == "SDI"].merge(t, on=["dataset", "head", "condition"])
    e = dict(dqwk=(a.qwk_diff - a.dqwk).abs().max(),
             dqwk_ci=max((a.ci_low - a.dqwk_lo).abs().max(), (a.ci_high - a.dqwk_hi).abs().max()),
             ocie=(o.estimate - o.ocie).abs().max(), ocie_ci=(o.ci_low - o.ocie_lo).abs().max(),
             sdi_holm=(s["p_holm"] - s.holm_sdi).abs().max(),
             verdicts_equal=bool((a.noninferiority == a.qwk_verdict).all()))
    print("max difference from stored notebook statistics:", e)
    assert e["verdicts_equal"] and max(v for k, v in e.items() if k != "verdicts_equal") < 1e-3
    return e


# ---------------------------------------------------------------- figures and LaTeX tables
COL_W, TEXT_W = 3.5, 7.16
plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "mathtext.fontset": "stix", "font.size": 8.5, "axes.labelsize": 9, "axes.titlesize": 9,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8, "axes.linewidth": 0.7,
    "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42})
C_PTQ, C_QAT, C_ODG, MUTED = "#E69F00", "#0072B2", "#D55E00", "#444444"
ROUTE = {"ptq": C_PTQ, "qat_a0": C_QAT, "qat_a1": C_ODG, "qat_a2": C_ODG, "odg_qat": C_ODG}
MARK = {"adience": "o", "aesthetics": "s", "aptos": "^"}
NAME = {"adience": "Adience", "aesthetics": "Aesthetics", "aptos": "APTOS 2019"}
ORDER = [d for d in NAME if d in DATASETS]


def csv(name):
    return pd.read_csv(OUT / f"{name}.csv")


def save(fig, name):
    fig.savefig(FIG / f"{name}.pdf")
    fig.savefig(FIG / f"{name}.png", dpi=300)
    plt.close(fig)


def fig_retention():
    d = csv("main_results")
    fig, axes = plt.subplots(1, 2, figsize=(TEXT_W, 1.95))
    for ax, (col, lab, top, title) in zip(axes, [
            ("ocie", "Mean O-CIE", 1.12 * d.ocie.max(), "(a) Displacement"),
            ("harm", "Harmful-drift rate", 1.12 * d.harm.max(), "(b) Harmful drift")]):
        ax.axvspan(0.98, 2.0, color="#f0f0f0", zorder=0, lw=0)
        ax.axvline(0.98, color=MUTED, lw=0.9, ls="--", zorder=1)
        for _, r in d.iterrows():
            odg = r.condition in ("qat_a1", "qat_a2", "odg_qat")
            ax.scatter(r.retention, r[col], s=34, marker=MARK[r.dataset], zorder=3,
                       facecolor="white" if odg else ROUTE[r.condition],
                       edgecolor=ROUTE[r.condition] if odg else "white", linewidth=1.3 if odg else 0.6)
        ax.set(xlim=(min(0.972, d.retention.min() - 0.004), max(1.022, d.retention.max() + 0.004)), ylim=(0, top), xlabel="QWK retention (INT8 / FP32 parent)", ylabel=lab)
        ax.set_title(title, loc="left", pad=3)
        ax.grid(True, color="#dddddd", lw=0.5)
        ax.set_axisbelow(True)
    axes[0].axhline(0.005, color=MUTED, lw=0.9, ls=":")
    axes[0].text(1.0165, 0.0058, "threshold 0.005", fontsize=8, color=MUTED, ha="right")
    h = [Line2D([], [], ls="", marker="o", mfc=c, mec="white", ms=6.5, label=l)
         for l, c in (("PTQ", C_PTQ), ("Standard QAT", C_QAT))]
    h += [Line2D([], [], ls="", marker="o", mfc="white", mec=C_ODG, mew=1.3, ms=6, label="ODG-QAT arms A1–A3")]
    h += [Line2D([], [], ls="", marker=m, mfc="#808080", mec="white", ms=6.5, label=NAME[k]) for k, m in MARK.items()]
    fig.legend(handles=h, loc="upper center", ncol=6, frameon=False, bbox_to_anchor=(0.5, 1.02),
               handletextpad=0.2, columnspacing=1.2)
    fig.tight_layout(pad=0.25, w_pad=1.5, rect=(0, 0, 1, 0.9))
    save(fig, "fig_retention_drift")


def fig_margin():
    d = csv("margin_deciles")
    style = {"ptq": ("PTQ", C_PTQ, "o", "-"), "qat_a0": ("Standard QAT (A0)", C_QAT, "s", "-"),
             "odg_qat": ("Full ODG-QAT (A3)", C_ODG, "^", "--")}
    fig, axes = plt.subplots(1, 3, figsize=(TEXT_W, 2.05), sharey=True)
    for ax, ds in zip(axes, ORDER):
        for j, (cond, (lab, c, mk, ls)) in enumerate(style.items()):
            s = d[(d.dataset == ds) & (d.condition == cond)].sort_values("decile")
            ax.plot(s.decile, s.rate, color=c, marker=mk, ms=3.8, lw=1.3, ls=ls, label=lab)
            for x, v in zip(s.decile, s.harmful):
                ax.text(x, -0.30 - 0.115 * j, str(v), color=c, fontsize=7, ha="center", va="center",
                        transform=ax.get_xaxis_transform())
        n = d[(d.dataset == ds) & (d.condition == "ptq")].n_image_seed
        ax.set_title(f"{NAME[ds]} ($n$ = {n.min()}–{n.max()} per decile)" if n.min() != n.max()
                     else f"{NAME[ds]} ($n$ = {n.min()} per decile)", pad=3)
        ax.set_xticks(range(1, 11))
        ax.set_xlim(0.5, 10.5)
        ax.set_ylim(0, 1.08 * d.rate.max())
        ax.grid(True, color="#dddddd", lw=0.5)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("Harmful-drift rate")
    axes[0].text(-0.05, -0.415, "Harmful\ncount", fontsize=7.5, color=MUTED, ha="right", va="center",
                 transform=axes[0].transAxes)
    hd, lb = axes[0].get_legend_handles_labels()
    fig.legend(hd, lb, loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.5, 1.02))
    fig.subplots_adjust(left=0.075, right=0.995, top=0.80, bottom=0.30, wspace=0.06)
    save(fig, "fig_margin_deciles")


def fig_transitions():
    d = csv("aptos_transitions")
    fig, axes = plt.subplots(1, 2, figsize=(COL_W, 1.95), sharey=True)
    for ax, (cond, title) in zip(axes, (("ptq", "PTQ"), ("qat_a0", "Standard QAT"))):
        s = d[(d["head"] == "coral") & (d.condition == cond)]
        n = s.pivot(index="fp32_grade", columns="int8_grade", values="count").to_numpy()
        p = 100 * n / n.sum(1, keepdims=True)
        ax.imshow(p, cmap="Blues", vmin=0, vmax=100)
        for i in range(5):
            for j in range(5):
                if n[i, j]:
                    ax.text(j, i, str(n[i, j]), ha="center", va="center", fontsize=7.5,
                            color="white" if p[i, j] > 55 else "black")
        ax.set_xticks(range(5))
        ax.set_yticks(range(5))
        ax.set_title(title, pad=3)
        ax.set_xlabel("INT8 grade")
        ax.tick_params(length=0)
        ax.spines[:].set_visible(False)
    axes[0].set_ylabel("FP32 grade")
    fig.subplots_adjust(left=0.10, right=0.99, top=0.90, bottom=0.17, wspace=0.08)
    save(fig, "fig_aptos_transitions")


def sg(v, k=4):
    return f"${v:+.{k}f}$"


def tables():
    out, t = [], csv("main_results").set_index(["head", "condition", "dataset"])
    out.append("% MAIN")
    for h in ("ce", "coral", "corn"):
        for c, cn in (("ptq", "PTQ"), ("qat_a0", "QAT")):
            row = [f"{h.upper():5s} & {cn}"]
            for ds in ORDER:
                r = t.loc[(h, c, ds)]
                star = "" if r.qwk_verdict == "NON_INFERIOR" else r"^{\ast}"
                dag = r"^{\dagger}" if r.sdi_supported else ""
                row.append(f"${r.dqwk:+.4f}{star}$ & {r.ocie:.4f} & ${r.sdi:+.4f}{dag}$ & {r.harm:.3f}/{r.benef:.3f}")
            out.append(" & ".join(row) + r" \\")
    out.append("% DATASETS " + " | ".join(
        f"{ds}: " + " ".join(f"{t.loc[(h, 'ptq', ds)].qwk_fp32:.3f}({t.loc[(h, 'ptq', ds)].qwk_fp32_sd:.3f})"
                             for h in ("ce", "coral", "corn")) for ds in ORDER))
    out.append("% CONTROL")
    for r in csv("fp32_control").itertuples():
        out.append(f"{NAME[r.dataset]} & {r.head.upper()} & {r.ocie_ptq:.4f} & {r.ocie_ft:.4f} & {r.ocie_qat:.4f} & "
                   f"{sg(r.qat_minus_ft)} $[{r.qat_lo:.4f}, {r.qat_hi:.4f}]$ " + r"\\")
    out.append("% ABLATION")
    a = csv("rq3_ablation").set_index(["arm", "dataset"])
    base = csv("main_results").query("condition == 'qat_a0' and head == 'coral'").set_index("dataset")
    out.append("A0 & " + " & ".join(f"{base.loc[d].qwk_int8:.3f} & {base.loc[d].harm:.3f} & ---" for d in ORDER) + r" \\")
    for arm in ("qat_a1", "qat_a2", "odg_qat"):
        cells = []
        for d in ORDER:
            r = a.loc[(arm, d)]
            star = "" if r.qwk_verdict == "NON_INFERIOR" else r"$^{\ast}$"
            cells.append(f"{r.qwk:.3f}{star} & {r.harm:.3f} & {sg(r['diff'])} $[{r.lo:.3f}, {r.hi:.3f}]$")
        out.append(f"{arm} & " + " & ".join(cells) + r" \\")
    out.append("% AGE")
    g = csv("adience_age_groups").query("head == 'coral'")
    ages = list(dict.fromkeys(g.age))
    p = g.set_index(["condition", "age"])
    for c in ("ptq", "qat_a0"):
        out.append(f"{c} harm & " + " & ".join(f"{100 * p.loc[(c, x)].harm:.1f}" for x in ages) + r" \\")
        out.append(f"{c} CI & " + " & ".join(f"[{100 * p.loc[(c, x)].lo:.1f}, {100 * p.loc[(c, x)].hi:.1f}]" for x in ages) + r" \\")
        out.append(f"{c} benef & " + " & ".join(f"{100 * p.loc[(c, x)].benef:.1f}" for x in ages) + r" \\")
    out.append("% LATENCY median over configurations [min, max] ms")
    b = pd.read_csv(ROOT / "metrics/aggregate/efficiency_benchmark.csv")
    f = b[b.condition == "fp32"].set_index(["dataset", "head"])
    b["route"] = b.condition.map(lambda c: "odg" if c in ("qat_a1", "qat_a2", "odg_qat") else c)
    for s in (1, 8):
        m = f"latency_ms_bs{s}_median"
        b[f"x{s}"] = [f.loc[(r.dataset, r["head"])][m] / r[m] for _, r in b.iterrows()]
    for route, r in b.groupby("route"):
        out.append(f"{route} & {r.size_mb.median():.2f} & " + " & ".join(
            f"{r[m].median():.1f} [{r[m].min():.1f}, {r[m].max():.1f}] & {r[x].median():.2f}"
            for m, x in (("latency_ms_bs1_median", "x1"), ("latency_ms_bs8_median", "x8"))) + r" \\")
    (OUT / "paper_tables.tex").write_text("\n".join(out) + "\n", "utf8")


def dataset_table():
    rows = []
    for d, s in SPLITS.items():
        n = sum(np.array(s[f"{k}_class_counts"]) for k in ("train", "val", "test"))
        rows.append(dict(dataset=d, images=int(n.sum()), train=s["n_train"], val=s["n_val"],
                         test=s["n_test"], K=KS[d], majority=MAJ[d], imbalance=n.max() / n.min(),
                         test_groups=s["n_groups_test"]))
    return pd.DataFrame(rows)


if __name__ == "__main__":
    # Two independent implementations must agree: this file and Sections 31 and 34 of the notebook.
    with ProcessPoolExecutor(int(os.environ.get("CR_WORKERS", "2"))) as ex:
        rows = [ex.submit(main_rows, d) for d in DATASETS]
        one = {"margin_deciles": ex.submit(deciles), "rq2_logit": ex.submit(rq2),
               "adience_age_groups": ex.submit(subgroup), "aptos_transitions": ex.submit(transitions)}
        ctl = [ex.submit(control_table, d) for d in DATASETS]
        abl = [ex.submit(rq3, d) for d in DATASETS]
        same = ex.submit(identical_outputs)
        res = {k: v.result() for k, v in one.items()}
        res["main_results"] = finish_main([r.result() for r in rows])
        res["fp32_control"] = pd.concat([r.result() for r in ctl])
        res["rq3_ablation"] = pd.concat([r.result() for r in abl])
        audit = {"identical_outputs": same.result()}
    audit["agreement_with_notebook"] = reproduce_stored(res["main_results"])
    res["sensitivity"], res["datasets"] = sensitivity(res["main_results"]), dataset_table()
    for k, v in res.items():
        v.to_csv(OUT / f"{k}.csv", index=False)
    (OUT / "audit.json").write_text(json.dumps(audit, indent=2, default=float), "utf8")
    fig_retention()
    fig_margin()
    fig_transitions()
    tables()
    print(json.dumps(audit, indent=1, default=float))
