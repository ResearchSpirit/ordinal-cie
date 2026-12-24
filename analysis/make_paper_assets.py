"""Draw the figures and build the table rows of the paper from the stored results.

Input   ORDINAL_CIE_FINAL_results/camera_ready/*.csv   (written by camera_ready.py)
        ORDINAL_CIE_FINAL_results/metrics/aggregate/efficiency_benchmark.csv
Output  figures/*.pdf, figures/*.png and figures/table_rows.txt (LaTeX rows)

Every figure is a matplotlib plot of the experimental data.

Usage, from the repository root:  python analysis/make_paper_assets.py
Needs numpy, pandas and matplotlib.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "ORDINAL_CIE_FINAL_results"
OUT = ROOT / "figures"
COL_W, TEXT_W = 3.5, 7.16
plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "mathtext.fontset": "stix", "font.size": 8.5, "axes.labelsize": 9, "axes.titlesize": 9,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8, "axes.linewidth": 0.7,
    "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42})
C_PTQ, C_QAT, C_ODG, MUTED = "#E69F00", "#0072B2", "#D55E00", "#444444"
TEXT_COL = {C_PTQ: "#9A6700", C_QAT: C_QAT, C_ODG: "#B84F00"}   # darker, for small text
ROUTE = {"ptq": C_PTQ, "qat_a0": C_QAT, "qat_a1": C_ODG, "qat_a2": C_ODG, "odg_qat": C_ODG}
MARK = {"adience": "o", "aesthetics": "s", "aptos": "^"}
NAME = {"adience": "Adience", "aesthetics": "Aesthetics", "aptos": "APTOS 2019"}
ORDER, HEADS = list(NAME), ("ce", "coral", "corn")
ARMS = ("qat_a1", "qat_a2", "odg_qat")


def csv(name):
    return pd.read_csv(RES / "camera_ready" / f"{name}.csv")


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    # No time stamp, so that the same data always gives the same file.
    fig.savefig(OUT / f"{name}.pdf", metadata={"CreationDate": None})
    fig.savefig(OUT / f"{name}.png", dpi=600)
    plt.close(fig)


# ---------------------------------------------------------------- figures
def fig_retention():
    d = csv("main_results")
    fig, axes = plt.subplots(1, 2, figsize=(TEXT_W, 1.80))
    lo, hi = d.retention.min() - 0.005, d.retention.max() + 0.005
    for ax, (col, lab, title) in zip(axes, [
            ("ocie", "Mean O-CIE", "(a) Displacement"),
            ("harm", "Harmful-drift rate", "(b) Harmful drift")]):
        ax.axvspan(0.98, hi, color="#f0f0f0", zorder=0, lw=0)
        ax.axvline(0.98, color=MUTED, lw=0.9, ls="--", zorder=1)
        for _, r in d.iterrows():
            odg = r.condition in ARMS
            ax.scatter(r.retention, r[col], s=30, marker=MARK[r.dataset], zorder=3,
                       facecolor="white" if odg else ROUTE[r.condition],
                       edgecolor=ROUTE[r.condition] if odg else "white", linewidth=1.2 if odg else 0.6)
        ax.set(xlim=(lo, hi), ylim=(0, 1.12 * d[col].max()),
               xlabel="QWK retention (INT8 / FP32 parent)", ylabel=lab)
        ax.set_title(title, loc="left", pad=3)
        ax.grid(True, color="#dddddd", lw=0.5)
        ax.set_axisbelow(True)
    axes[0].axhline(0.005, color=MUTED, lw=0.9, ls=":")
    axes[0].text(lo + 0.001, 0.0062, "threshold 0.005", fontsize=8, color=MUTED, ha="left")
    h = [Line2D([], [], ls="", marker="o", mfc=c, mec="white", ms=6.5, label=n)
         for n, c in (("PTQ", C_PTQ), ("Standard QAT", C_QAT))]
    h += [Line2D([], [], ls="", marker="o", mfc="white", mec=C_ODG, mew=1.2, ms=6, label="ODG-QAT arms A1–A3")]
    h += [Line2D([], [], ls="", marker=m, mfc="#808080", mec="white", ms=6.5, label=NAME[k]) for k, m in MARK.items()]
    fig.legend(handles=h, loc="upper center", ncol=6, frameon=False, bbox_to_anchor=(0.5, 1.02),
               handletextpad=0.2, columnspacing=1.2)
    fig.tight_layout(pad=0.25, w_pad=1.5, rect=(0, 0, 1, 0.9))
    save(fig, "fig_retention_drift")


def fig_margin():
    d = csv("margin_deciles")
    style = {"ptq": ("PTQ", C_PTQ, "o", "-"), "qat_a0": ("Standard QAT (A0)", C_QAT, "s", "-"),
             "odg_qat": ("Full ODG-QAT (A3)", C_ODG, "^", "--")}
    fig, axes = plt.subplots(1, 3, figsize=(TEXT_W, 1.90), sharey=True)
    for ax, ds in zip(axes, ORDER):
        for j, (cond, (lab, c, mk, ls)) in enumerate(style.items()):
            s = d[(d.dataset == ds) & (d.condition == cond)].sort_values("decile")
            ax.plot(s.decile, s.rate, color=c, marker=mk, ms=3.8, lw=1.3, ls=ls, label=lab)
            for x, v in zip(s.decile, s.harmful):
                ax.text(x, -0.32 - 0.125 * j, str(v), color=TEXT_COL[c], fontsize=7, ha="center", va="center",
                        transform=ax.get_xaxis_transform())
        n = d[(d.dataset == ds) & (d.condition == "ptq")].n_image_seed
        ax.set_title(NAME[ds], pad=3)
        ax.text(0.98, 0.95, f"$n$ = {n.min():,}–{n.max():,}\nper decile", transform=ax.transAxes,
                ha="right", va="top", fontsize=7.5, color=MUTED, linespacing=1.1)
        ax.set_xticks(range(1, 11))
        ax.set_xlim(0.4, 10.6)
        ax.set_ylim(0, 1.08 * d.rate.max())
        ax.grid(True, color="#dddddd", lw=0.5)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("Harmful-drift rate")
    axes[0].text(-0.045, -0.445, "Harmful\ncases", fontsize=7.5, color=MUTED, ha="right", va="center",
                 transform=axes[0].transAxes)
    hd, lb = axes[0].get_legend_handles_labels()
    fig.legend(hd, lb, loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.5, 1.02))
    fig.subplots_adjust(left=0.075, right=0.995, top=0.79, bottom=0.325, wspace=0.06)
    save(fig, "fig_margin_deciles")


def fig_transitions():
    d = csv("aptos_transitions")
    fig, axes = plt.subplots(1, 2, figsize=(COL_W, 1.85), sharey=True)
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
        # Boundary between grades 1 and 2, the usual referral line.
        ax.axhline(1.5, color=C_ODG, lw=0.9, ls="--")
        ax.axvline(1.5, color=C_ODG, lw=0.9, ls="--")
        ax.set_xticks(range(5))
        ax.set_yticks(range(5))
        ax.set_title(title, pad=3)
        ax.set_xlabel("INT8 grade")
        ax.tick_params(length=0)
        ax.spines[:].set_visible(False)
    axes[0].set_ylabel("FP32 grade")
    fig.subplots_adjust(left=0.10, right=0.99, top=0.90, bottom=0.17, wspace=0.08)
    save(fig, "fig_aptos_transitions")


def fig_age():
    d = csv("adience_age_groups").query("head == 'coral'")
    ages = list(dict.fromkeys(d.age))
    fig, ax = plt.subplots(figsize=(COL_W, 1.70))
    for k, (cond, lab, c, mk) in enumerate((("ptq", "PTQ", C_PTQ, "o"), ("qat_a0", "Standard QAT", C_QAT, "s"))):
        s = d[d.condition == cond].set_index("age").loc[ages]
        x, y = np.arange(8) + (-0.19, 0.19)[k], 100 * s.harm.to_numpy()
        err = np.array([y - 100 * s.lo, 100 * s.hi - y])
        ax.errorbar(x, y, yerr=err, fmt=mk, color=c, ms=4, lw=1, capsize=2, label=lab)
        for a, b, top in zip(x, y, 100 * s.hi):
            ax.text(a, top + 0.45, f"{b:.1f}", color=TEXT_COL[c], fontsize=7, ha="center", va="bottom")
    n = d[d.condition == "ptq"].set_index("age").loc[ages]
    ax.set_xticks(range(8), [f"{a.replace('-', '–')}\n{i}/{s}" for a, i, s in zip(ages, n.n, n.subjects)],
                  fontsize=7)
    ax.set(xlim=(-0.55, 7.55), ylim=(0, 23.5), ylabel="Harmful drift (%)")
    ax.set_xlabel("True age group (images/Flickr accounts in the test set)", fontsize=8, labelpad=2)
    ax.grid(True, axis="y", color="#dddddd", lw=0.5)
    ax.set_axisbelow(True)
    ax.legend(loc="upper left", ncol=2, frameon=False, borderaxespad=0.1, handletextpad=0.3)
    fig.subplots_adjust(left=0.115, right=0.995, top=0.985, bottom=0.255)
    save(fig, "fig_age_groups")


# ---------------------------------------------------------------- tables
def sg(v, k=4):
    return f"${v:+.{k}f}$"


def latency():
    b = pd.read_csv(RES / "metrics/aggregate/efficiency_benchmark.csv")
    f = b[b.condition == "fp32"].set_index(["dataset", "head"])
    b["route"] = b.condition.map(lambda c: "odg" if c in ARMS else c)
    for s in (1, 8):
        m = f"latency_ms_bs{s}_median"
        b[f"x{s}"] = [f.loc[(r.dataset, r["head"])][m] / r[m] for _, r in b.iterrows()]
    return b


def tables():
    m = csv("main_results")
    t = m.set_index(["head", "condition", "dataset"])
    out = {}
    q = csv("datasets").set_index("dataset")
    out["datasets"] = [
        f"{NAME[d]} & {q.images[d]:,} & {q.test[d]:,} & {q.K[d]} & {q.majority[d]} & {q.imbalance[d]:.1f} & ".replace(",", "{,}")
        + " & ".join(f"{t.loc[(h, 'ptq', d)].qwk_fp32:.3f}" for h in HEADS) for d in ORDER]
    rows = []
    for h in HEADS:
        for c, cn in (("ptq", "PTQ"), ("qat_a0", "QAT")):
            cells = []
            for ds in ORDER:
                r = t.loc[(h, c, ds)]
                star = "" if r.qwk_verdict == "NON_INFERIOR" else r"^{\ast}"
                dag = r"^{\dagger}" if r.sdi_supported else ""
                cells.append(f"${r.dqwk:+.4f}{star}$ & {r.ocie:.4f} & ${r.sdi:+.4f}{dag}$ & {r.harm:.3f}/{r.benef:.3f}")
            rows.append(f"{h.upper()} & {cn} & " + " & ".join(cells))
    out["main"] = rows
    s = csv("sensitivity")
    a, b = s[s.kind == "ocie_threshold"].iloc[:5], s[s.kind == "qwk_margin"]
    nn = int((m.qwk_verdict == "NON_INFERIOR").sum())
    out["sens_ocie"] = [
        r"Retention $\ge$ 98\%, O-CIE above (of 27) & " + " & ".join(f"{v:.0f}" for v in a.retention_and_ocie_ci),
        rf"Non-inferior, O-CIE above (of {nn}) & " + " & ".join(f"{v:.0f}" for v in a.noninferior_and_ocie_ci)]
    out["sens_qwk"] = ["Non-inf./inconclusive/inferior & " + " & ".join(
        f"{r.non_inferior:.0f}/{r.inconclusive:.0f}/{r.inferior:.0f}" for r in b.itertuples())]
    rows = []
    for i, r in enumerate(csv("fp32_control").itertuples()):
        rows.append((r"\addlinespace[1pt]" + "\n" if i in (3, 6) else "")
                    + f"{NAME[r.dataset].split()[0]} & {r.head.upper()} & {r.ocie_ptq:.4f} & {r.ocie_ft:.4f} & {r.ocie_qat:.4f} & "
                    f"{100 * r.ft_share_of_qat:.0f}\\% & {sg(r.qat_minus_ft)} $[{r.qat_lo:.4f}, {r.qat_hi:.4f}]$")
    out["control"] = rows
    a = csv("rq3_ablation").set_index(["arm", "dataset"])
    base = m.query("condition == 'qat_a0' and head == 'coral'").set_index("dataset")
    rows = ["A0 standard QAT & " + " & ".join(f"{base.loc[d].qwk_int8:.3f} & {base.loc[d].harm:.3f} & ---" for d in ORDER)]
    for arm, lab in zip(ARMS, (r"A1 $+\mathcal{L}_{\text{dist}}$", r"A2 $+\mathcal{L}_{\text{guard}}$", "A3 full ODG-QAT")):
        cells = []
        for d in ORDER:
            r = a.loc[(arm, d)]
            star = "" if r.qwk_verdict == "NON_INFERIOR" else r"$^{\ast}$"
            k = 4 if abs(r.lo) < 5e-4 else 3          # show the sign of a bound very close to zero
            cells.append(f"{r.qwk:.3f}{star} & {r.harm:.3f} & {sg(r['diff'])} $[{r.lo:.{k}f}, {r.hi:.3f}]$")
        rows.append(f"{lab} & " + " & ".join(cells))
    out["ablation"] = rows
    b = latency()
    out["latency"] = []
    for route, lab in (("fp32", "FP32"), ("ptq", "PTQ"), ("qat_a0", "Standard QAT"), ("odg", "ODG-QAT")):
        r = b[b.route == route]
        assert len(r) == 9
        out["latency"].append(f"{lab} & {r.size_mb.median():.2f} & " + " & ".join(
            f"{r[k].median():.1f} [{r[k].min():.1f}, {r[k].max():.1f}] & {r[x].median():.2f}"
            for k, x in (("latency_ms_bs1_median", "x1"), ("latency_ms_bs8_median", "x8"))))
    return {k: [r + r" \\" for r in v] for k, v in out.items()}


def draw_all():
    fig_retention()
    fig_margin()
    fig_transitions()
    fig_age()


if __name__ == "__main__":
    draw_all()
    lines = []
    for name, rows in tables().items():
        lines += [f"[{name}]", *rows, ""]
    (OUT / "table_rows.txt").write_text("\n".join(lines), "utf8")
    print(f"figures and table rows written to {OUT.relative_to(ROOT)}/")
