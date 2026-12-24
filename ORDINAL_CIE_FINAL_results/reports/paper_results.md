# ORDINAL-CIE - computed results

_Generated 2026-12-24T06:42:57Z | run mode **PAPER** | config_hash `637c06308f5c` | backbone resnet18 | quantization backend `x86` | seeds [42, 1337, 2026]_

_paper_run_id `f75fd440f553168a` | impl `1.1.0` | final_protocol sha256 `d46fbb5cd8c3534a` | test split unlocked at 2026-12-24T05:41:15Z, after the protocol was frozen_

## 0. Scope of this experiment

This run answers **RQ1, RQ2, RQ3**. Every research question of the paper is covered.

Conditions executed: FP32 reference, FP32 extra-finetune control, PTQ INT8, standard QAT INT8 (A0), ODG-QAT with ablations A1/A2/A3. Decision-rule hash `af5148cfb5a511dc`, identical at every protocol freeze recorded in this output directory (1 freeze(s)).

## 1. Datasets and protocol

| Dataset | Domain | N | K | Train | Val | Test | Majority grade (train) | Imbalance ratio | Backbone | Split type |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| adience | Facial age-group estimation | 17516 | 8 | 11390 | 2612 | 3514 | 4 | 6.1217 | resnet18 | subject-exclusive |
| aesthetics | Photographic aesthetic quality | 12779 | 5 | 8182 | 2079 | 2518 | 2 | 281.8889 | resnet18 | photographer-exclusive |
| aptos | Diabetic-retinopathy severity grading | 3662 | 5 | 2380 | 549 | 733 | 0 | 9.3523 | resnet18 | duplicate-exclusive |

* **adience** - OUI-Adience faces (age groups). 17516 samples, K=8, majority training grade 4, split 11390/2612/3514 (group). Source: https://talhassner.github.io/home/projects/Adience/Adience-data.html. Licence/access: Released for research use by the original authors; requires agreeing to their terms. Not redistributed by this notebook.
* **aesthetics** - Image Aesthetics (5-level ordinal, ICWSM 2015). 12779 samples, K=5, majority training grade 2, split 8182/2079/2518 (group). Source: http://www.di.unito.it/~schifane/dataset/beauty-icwsm15/. Licence/access: The release distributes annotations plus public Flickr photo ids; the photographs are Creative Commons images from YFCC100M and are fetched from Flickr, not redistributed by this notebook. Report the recovered coverage from data/manifests/aesthetics_flickr_rebuild.json.
* **aptos** - APTOS 2019 Blindness Detection. 3662 samples, K=5, majority training grade 0, split 2380/549/733 (group). Source: https://www.kaggle.com/competitions/aptos2019-blindness-detection/data. Licence/access: Kaggle competition rules apply and must be accepted in your Kaggle account before the API will serve the files. Only the LABELLED training split is used here; the competition test set has no public labels.

## 2. FP32 predictive performance (test)

| dataset | head | qwk | mae | accuracy | macro_f1 | qwk_sd | mae_sd | accuracy_sd | macro_f1_sd |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| adience | ce | 0.8780 | 0.5875 | 0.5491 | 0.5059 | 0.0041 | 0.0066 | 0.0090 | 0.0047 |
| adience | coral | 0.8998 | 0.6213 | 0.5068 | 0.4482 | 0.0027 | 0.0070 | 0.0054 | 0.0052 |
| adience | corn | 0.8847 | 0.5644 | 0.5568 | 0.5143 | 0.0066 | 0.0160 | 0.0149 | 0.0174 |
| aesthetics | ce | 0.4674 | 0.3221 | 0.6963 | 0.3416 | 0.0270 | 0.0177 | 0.0133 | 0.0036 |
| aesthetics | coral | 0.4579 | 0.4821 | 0.5596 | 0.3251 | 0.0138 | 0.0319 | 0.0250 | 0.0085 |
| aesthetics | corn | 0.4866 | 0.3103 | 0.7040 | 0.3483 | 0.0076 | 0.0051 | 0.0051 | 0.0145 |
| aptos | ce | 0.8761 | 0.2519 | 0.8149 | 0.6101 | 0.0057 | 0.0146 | 0.0055 | 0.0181 |
| aptos | coral | 0.8577 | 0.3770 | 0.6912 | 0.4920 | 0.0042 | 0.0042 | 0.0062 | 0.0091 |
| aptos | corn | 0.8930 | 0.2337 | 0.8172 | 0.6334 | 0.0049 | 0.0106 | 0.0072 | 0.0075 |

## 3. Compression retention and ordinal drift

| Dataset | Head | Condition | QWK | QWK retention | MAE | O-CIE | SDI | Harmful | MAI |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| adience | ce | FP32 + extra finetune | 0.8778 | 0.9998 | 0.5857 | 0.0269 | -0.0030 | 0.0673 | -0.0023 |
| adience | ce | PTQ INT8 | 0.8773 | 0.9991 | 0.5876 | 0.0110 | -0.0020 | 0.0263 | 0.0017 |
| adience | ce | QAT INT8 (A0 standard) | 0.8773 | 0.9992 | 0.5903 | 0.0286 | -0.0019 | 0.0727 | 0.0003 |
| adience | coral | FP32 + extra finetune | 0.9008 | 1.0011 | 0.6177 | 0.0248 | -0.0108 | 0.0841 | -0.0020 |
| adience | coral | PTQ INT8 | 0.8997 | 0.9999 | 0.6310 | 0.0150 | 0.0051 | 0.0573 | -0.0024 |
| adience | coral | QAT INT8 (A0 standard) | 0.9022 | 1.0027 | 0.6217 | 0.0285 | -0.0049 | 0.0987 | -0.0031 |
| adience | coral | QAT + distance (A1) | 0.8998 | 1.0000 | 0.6355 | 0.0288 | -0.0028 | 0.1060 | -0.0086 |
| adience | coral | QAT + guard (A2) | 0.8988 | 0.9988 | 0.6351 | 0.0319 | -0.0109 | 0.1155 | -0.0040 |
| adience | coral | ODG-QAT (A3 full) | 0.8968 | 0.9967 | 0.6488 | 0.0325 | -0.0079 | 0.1241 | -0.0088 |
| adience | corn | FP32 + extra finetune | 0.8912 | 1.0074 | 0.5435 | 0.0273 | 0.0043 | 0.0728 | -0.0057 |
| adience | corn | PTQ INT8 | 0.8853 | 1.0007 | 0.5599 | 0.0094 | 0.0011 | 0.0283 | -0.0006 |
| adience | corn | QAT INT8 (A0 standard) | 0.8885 | 1.0043 | 0.5523 | 0.0283 | 0.0068 | 0.0777 | -0.0036 |
| aesthetics | ce | FP32 + extra finetune | 0.4592 | 0.9830 | 0.3298 | 0.0252 | -0.0003 | 0.0522 | 0.0011 |
| aesthetics | ce | PTQ INT8 | 0.4615 | 0.9880 | 0.3242 | 0.0073 | -0.0057 | 0.0150 | 0.0046 |
| aesthetics | ce | QAT INT8 (A0 standard) | 0.4598 | 0.9848 | 0.3308 | 0.0232 | -0.0020 | 0.0478 | 0.0001 |
| aesthetics | coral | FP32 + extra finetune | 0.4549 | 0.9940 | 0.5032 | 0.0415 | 0.0165 | 0.0935 | -0.0128 |
| aesthetics | coral | PTQ INT8 | 0.4615 | 1.0084 | 0.4821 | 0.0160 | -0.0038 | 0.0319 | 0.0009 |
| aesthetics | coral | QAT INT8 (A0 standard) | 0.4565 | 0.9975 | 0.4936 | 0.0442 | 0.0141 | 0.0941 | -0.0094 |
| aesthetics | coral | QAT + distance (A1) | 0.4481 | 0.9793 | 0.5252 | 0.0491 | 0.0219 | 0.1197 | -0.0207 |
| aesthetics | coral | QAT + guard (A2) | 0.4487 | 0.9794 | 0.5372 | 0.0520 | 0.0173 | 0.1316 | -0.0219 |
| aesthetics | coral | ODG-QAT (A3 full) | 0.4399 | 0.9598 | 0.5568 | 0.0522 | 0.0201 | 0.1418 | -0.0286 |
| aesthetics | corn | FP32 + extra finetune | 0.4742 | 0.9750 | 0.3135 | 0.0193 | -0.0050 | 0.0400 | 0.0042 |
| aesthetics | corn | PTQ INT8 | 0.4817 | 0.9902 | 0.3099 | 0.0076 | -0.0059 | 0.0151 | 0.0046 |
| aesthetics | corn | QAT INT8 (A0 standard) | 0.4745 | 0.9757 | 0.3140 | 0.0205 | -0.0069 | 0.0425 | 0.0050 |
| aptos | ce | FP32 + extra finetune | 0.8799 | 1.0044 | 0.2419 | 0.0155 | -0.0039 | 0.0173 | 0.0039 |
| aptos | ce | PTQ INT8 | 0.8656 | 0.9879 | 0.2688 | 0.0160 | -0.0038 | 0.0268 | 0.0038 |
| aptos | ce | QAT INT8 (A0 standard) | 0.8653 | 0.9877 | 0.2619 | 0.0225 | -0.0064 | 0.0314 | 0.0064 |
| aptos | coral | FP32 + extra finetune | 0.8542 | 0.9960 | 0.3793 | 0.0254 | -0.0076 | 0.0518 | 0.0076 |
| aptos | coral | PTQ INT8 | 0.8450 | 0.9852 | 0.3965 | 0.0281 | -0.0060 | 0.0650 | 0.0060 |
| aptos | coral | QAT INT8 (A0 standard) | 0.8513 | 0.9926 | 0.3706 | 0.0405 | -0.0118 | 0.0741 | 0.0118 |
| aptos | coral | QAT + distance (A1) | 0.8395 | 0.9789 | 0.4075 | 0.0431 | -0.0122 | 0.0960 | 0.0122 |
| aptos | coral | QAT + guard (A2) | 0.8468 | 0.9873 | 0.4029 | 0.0394 | -0.0017 | 0.0882 | 0.0017 |
| aptos | coral | ODG-QAT (A3 full) | 0.8476 | 0.9883 | 0.4006 | 0.0416 | -0.0061 | 0.0919 | 0.0061 |
| aptos | corn | FP32 + extra finetune | 0.8873 | 0.9937 | 0.2310 | 0.0152 | -0.0070 | 0.0268 | 0.0070 |
| aptos | corn | PTQ INT8 | 0.8864 | 0.9927 | 0.2365 | 0.0150 | -0.0093 | 0.0296 | 0.0093 |
| aptos | corn | QAT INT8 (A0 standard) | 0.8820 | 0.9877 | 0.2428 | 0.0207 | -0.0102 | 0.0409 | 0.0102 |

**Aggregate performance (primary criterion).** Delta QWK against each model's own FP32 parent, with a cluster-bootstrap CI, judged against the pre-specified non-inferiority margin 0.01. The retention ratio in the table above is descriptive only.

| dataset | head | condition | qwk_diff | ci_low | ci_high | noninferiority | qwk_retention_descriptive |
| --- | --- | --- | --- | --- | --- | --- | --- |
| adience | ce | ptq | -0.0008 | -0.0030 | 0.0014 | NON_INFERIOR | 0.9991 |
| adience | ce | qat_a0 | -0.0007 | -0.0065 | 0.0075 | NON_INFERIOR | 0.9992 |
| adience | coral | ptq | -0.0001 | -0.0029 | 0.0037 | NON_INFERIOR | 0.9999 |
| adience | coral | qat_a0 | 0.0024 | -0.0005 | 0.0071 | NON_INFERIOR | 1.0027 |
| adience | coral | qat_a1 | -0.0000 | -0.0036 | 0.0045 | NON_INFERIOR | 1.0000 |
| adience | coral | qat_a2 | -0.0011 | -0.0038 | 0.0012 | NON_INFERIOR | 0.9988 |
| adience | coral | odg_qat | -0.0030 | -0.0057 | -0.0004 | NON_INFERIOR | 0.9967 |
| adience | corn | ptq | 0.0006 | -0.0032 | 0.0034 | NON_INFERIOR | 1.0007 |
| adience | corn | qat_a0 | 0.0038 | -0.0016 | 0.0109 | NON_INFERIOR | 1.0043 |
| aesthetics | ce | ptq | -0.0059 | -0.0127 | 0.0006 | INCONCLUSIVE | 0.9880 |
| aesthetics | ce | qat_a0 | -0.0076 | -0.0206 | 0.0048 | INCONCLUSIVE | 0.9848 |
| aesthetics | coral | ptq | 0.0036 | -0.0024 | 0.0096 | NON_INFERIOR | 1.0084 |
| aesthetics | coral | qat_a0 | -0.0014 | -0.0104 | 0.0082 | INCONCLUSIVE | 0.9975 |
| aesthetics | coral | qat_a1 | -0.0097 | -0.0189 | 0.0008 | INCONCLUSIVE | 0.9793 |
| aesthetics | coral | qat_a2 | -0.0092 | -0.0200 | 0.0026 | INCONCLUSIVE | 0.9794 |
| aesthetics | coral | odg_qat | -0.0180 | -0.0280 | -0.0075 | INCONCLUSIVE | 0.9598 |
| aesthetics | corn | ptq | -0.0049 | -0.0119 | 0.0020 | INCONCLUSIVE | 0.9902 |
| aesthetics | corn | qat_a0 | -0.0121 | -0.0242 | -0.0003 | INCONCLUSIVE | 0.9757 |
| aptos | ce | ptq | -0.0106 | -0.0194 | -0.0023 | INCONCLUSIVE | 0.9879 |
| aptos | ce | qat_a0 | -0.0108 | -0.0223 | -0.0005 | INCONCLUSIVE | 0.9877 |
| aptos | coral | ptq | -0.0127 | -0.0236 | -0.0027 | INCONCLUSIVE | 0.9852 |
| aptos | coral | qat_a0 | -0.0064 | -0.0170 | 0.0031 | INCONCLUSIVE | 0.9926 |
| aptos | coral | qat_a1 | -0.0181 | -0.0286 | -0.0084 | INCONCLUSIVE | 0.9789 |
| aptos | coral | qat_a2 | -0.0109 | -0.0210 | -0.0006 | INCONCLUSIVE | 0.9873 |
| aptos | coral | odg_qat | -0.0100 | -0.0197 | -0.0008 | INCONCLUSIVE | 0.9883 |
| aptos | corn | ptq | -0.0065 | -0.0145 | 0.0006 | INCONCLUSIVE | 0.9927 |
| aptos | corn | qat_a0 | -0.0110 | -0.0204 | -0.0023 | INCONCLUSIVE | 0.9877 |

**Dissociation.** Of 27 compressed configurations, 22 show a DESCRIPTIVE dissociation (retention >= 98% with drift above a practical threshold) and 9 show a STATISTICALLY SUPPORTED dissociation (QWK non-inferior together with a significant, practically meaningful drift measurement). Only the second licenses the strong wording.

### 4. Displacement (O-CIE)

* adience / ce / PTQ INT8: 0.0110 [0.009, 0.013], seed SD 0.0014
* adience / ce / QAT INT8 (A0 standard): 0.0286 [0.025, 0.033], seed SD 0.0034
* adience / coral / PTQ INT8: 0.0150 [0.012, 0.018], seed SD 0.0006
* adience / coral / QAT INT8 (A0 standard): 0.0285 [0.024, 0.033], seed SD 0.0013
* adience / coral / QAT + distance (A1): 0.0288 [0.024, 0.035], seed SD 0.0012
* adience / coral / QAT + guard (A2): 0.0319 [0.026, 0.038], seed SD 0.0007
* adience / coral / ODG-QAT (A3 full): 0.0325 [0.027, 0.039], seed SD 0.0014
* adience / corn / PTQ INT8: 0.0094 [0.008, 0.011], seed SD 0.0005
* adience / corn / QAT INT8 (A0 standard): 0.0283 [0.025, 0.032], seed SD 0.0063
* aesthetics / ce / PTQ INT8: 0.0073 [0.006, 0.008], seed SD 0.0004
* aesthetics / ce / QAT INT8 (A0 standard): 0.0232 [0.021, 0.025], seed SD 0.0052
* aesthetics / coral / PTQ INT8: 0.0160 [0.015, 0.017], seed SD 0.0025
* aesthetics / coral / QAT INT8 (A0 standard): 0.0442 [0.042, 0.046], seed SD 0.0075
* aesthetics / coral / QAT + distance (A1): 0.0491 [0.047, 0.051], seed SD 0.0106
* aesthetics / coral / QAT + guard (A2): 0.0520 [0.049, 0.055], seed SD 0.0070
* aesthetics / coral / ODG-QAT (A3 full): 0.0522 [0.050, 0.055], seed SD 0.0105
* aesthetics / corn / PTQ INT8: 0.0076 [0.007, 0.009], seed SD 0.0022
* aesthetics / corn / QAT INT8 (A0 standard): 0.0205 [0.018, 0.023], seed SD 0.0022
* aptos / ce / PTQ INT8: 0.0160 [0.012, 0.020], seed SD 0.0070
* aptos / ce / QAT INT8 (A0 standard): 0.0225 [0.018, 0.027], seed SD 0.0033
* aptos / coral / PTQ INT8: 0.0281 [0.024, 0.033], seed SD 0.0026
* aptos / coral / QAT INT8 (A0 standard): 0.0405 [0.035, 0.046], seed SD 0.0043
* aptos / coral / QAT + distance (A1): 0.0431 [0.038, 0.049], seed SD 0.0043
* aptos / coral / QAT + guard (A2): 0.0394 [0.034, 0.045], seed SD 0.0017
* aptos / coral / ODG-QAT (A3 full): 0.0416 [0.037, 0.047], seed SD 0.0063
* aptos / corn / PTQ INT8: 0.0150 [0.012, 0.018], seed SD 0.0015
* aptos / corn / QAT INT8 (A0 standard): 0.0207 [0.017, 0.025], seed SD 0.0017

### 5. Directional drift (SDI)

* adience / ce / PTQ INT8: -0.0020 [-0.003, -0.001], Holm p = 0.6767, seed SD 0.0016
* adience / ce / QAT INT8 (A0 standard): -0.0019 [-0.004, 0.001], Holm p = 1.0000, seed SD 0.0097
* adience / coral / PTQ INT8: 0.0051 [0.004, 0.007], Holm p = 0.0081, seed SD 0.0030
* adience / coral / QAT INT8 (A0 standard): -0.0049 [-0.007, -0.003], Holm p = 0.0800, seed SD 0.0021
* adience / coral / QAT + distance (A1): -0.0028 [-0.006, 0.001], Holm p = 1.0000, seed SD 0.0030
* adience / coral / QAT + guard (A2): -0.0109 [-0.015, -0.007], Holm p = 0.0153, seed SD 0.0037
* adience / coral / ODG-QAT (A3 full): -0.0079 [-0.013, -0.003], Holm p = 0.1222, seed SD 0.0030
* adience / corn / PTQ INT8: 0.0011 [-0.000, 0.003], Holm p = 1.0000, seed SD 0.0021
* adience / corn / QAT INT8 (A0 standard): 0.0068 [0.004, 0.010], Holm p = 0.0081, seed SD 0.0115
* aesthetics / ce / PTQ INT8: -0.0057 [-0.007, -0.005], Holm p = 0.0081, seed SD 0.0012
* aesthetics / ce / QAT INT8 (A0 standard): -0.0020 [-0.004, -0.000], Holm p = 1.0000, seed SD 0.0084
* aesthetics / coral / PTQ INT8: -0.0038 [-0.005, -0.002], Holm p = 0.0081, seed SD 0.0059
* aesthetics / coral / QAT INT8 (A0 standard): 0.0141 [0.012, 0.016], Holm p = 0.0081, seed SD 0.0106
* aesthetics / coral / QAT + distance (A1): 0.0219 [0.019, 0.025], Holm p = 0.0081, seed SD 0.0154
* aesthetics / coral / QAT + guard (A2): 0.0173 [0.013, 0.022], Holm p = 0.0081, seed SD 0.0315
* aesthetics / coral / ODG-QAT (A3 full): 0.0201 [0.017, 0.023], Holm p = 0.0081, seed SD 0.0223
* aesthetics / corn / PTQ INT8: -0.0059 [-0.007, -0.005], Holm p = 0.0081, seed SD 0.0027
* aesthetics / corn / QAT INT8 (A0 standard): -0.0069 [-0.009, -0.005], Holm p = 0.0081, seed SD 0.0086
* aptos / ce / PTQ INT8: -0.0038 [-0.007, -0.000], Holm p = 1.0000, seed SD 0.0111
* aptos / ce / QAT INT8 (A0 standard): -0.0064 [-0.010, -0.003], Holm p = 0.1078, seed SD 0.0087
* aptos / coral / PTQ INT8: -0.0060 [-0.011, -0.001], Holm p = 0.5159, seed SD 0.0043
* aptos / coral / QAT INT8 (A0 standard): -0.0118 [-0.017, -0.007], Holm p = 0.0081, seed SD 0.0082
* aptos / coral / QAT + distance (A1): -0.0122 [-0.018, -0.007], Holm p = 0.0081, seed SD 0.0114
* aptos / coral / QAT + guard (A2): -0.0017 [-0.007, 0.004], Holm p = 1.0000, seed SD 0.0045
* aptos / coral / ODG-QAT (A3 full): -0.0061 [-0.012, -0.001], Holm p = 0.9569, seed SD 0.0095
* aptos / corn / PTQ INT8: -0.0093 [-0.012, -0.006], Holm p = 0.0081, seed SD 0.0026
* aptos / corn / QAT INT8 (A0 standard): -0.0102 [-0.014, -0.007], Holm p = 0.0081, seed SD 0.0038

### 6. Majority attraction (MAI)

* adience / ce / PTQ INT8: 0.0017 [0.000, 0.003], Holm p = 0.7314, seed SD 0.0005
* adience / ce / QAT INT8 (A0 standard): 0.0003 [-0.002, 0.002], Holm p = 1.0000, seed SD 0.0093
* adience / coral / PTQ INT8: -0.0024 [-0.004, -0.001], Holm p = 0.2205, seed SD 0.0023
* adience / coral / QAT INT8 (A0 standard): -0.0031 [-0.006, -0.001], Holm p = 0.5205, seed SD 0.0014
* adience / coral / QAT + distance (A1): -0.0086 [-0.012, -0.006], Holm p = 0.0081, seed SD 0.0020
* adience / coral / QAT + guard (A2): -0.0040 [-0.009, -0.001], Holm p = 1.0000, seed SD 0.0019
* adience / coral / ODG-QAT (A3 full): -0.0088 [-0.014, -0.005], Holm p = 0.0081, seed SD 0.0064
* adience / corn / PTQ INT8: -0.0006 [-0.002, 0.001], Holm p = 1.0000, seed SD 0.0014
* adience / corn / QAT INT8 (A0 standard): -0.0036 [-0.006, -0.001], Holm p = 0.5083, seed SD 0.0080
* aesthetics / ce / PTQ INT8: 0.0046 [0.004, 0.006], Holm p = 0.0081, seed SD 0.0004
* aesthetics / ce / QAT INT8 (A0 standard): 0.0001 [-0.002, 0.002], Holm p = 1.0000, seed SD 0.0074
* aesthetics / coral / PTQ INT8: 0.0009 [-0.001, 0.002], Holm p = 1.0000, seed SD 0.0065
* aesthetics / coral / QAT INT8 (A0 standard): -0.0094 [-0.012, -0.006], Holm p = 0.0081, seed SD 0.0116
* aesthetics / coral / QAT + distance (A1): -0.0207 [-0.023, -0.018], Holm p = 0.0081, seed SD 0.0134
* aesthetics / coral / QAT + guard (A2): -0.0219 [-0.026, -0.018], Holm p = 0.0081, seed SD 0.0143
* aesthetics / coral / ODG-QAT (A3 full): -0.0286 [-0.031, -0.026], Holm p = 0.0081, seed SD 0.0161
* aesthetics / corn / PTQ INT8: 0.0046 [0.004, 0.006], Holm p = 0.0081, seed SD 0.0011
* aesthetics / corn / QAT INT8 (A0 standard): 0.0050 [0.003, 0.007], Holm p = 0.0081, seed SD 0.0073
* aptos / ce / PTQ INT8: 0.0038 [0.000, 0.007], Holm p = 1.0000, seed SD 0.0111
* aptos / ce / QAT INT8 (A0 standard): 0.0064 [0.003, 0.010], Holm p = 0.1078, seed SD 0.0087
* aptos / coral / PTQ INT8: 0.0060 [0.001, 0.011], Holm p = 0.5159, seed SD 0.0043
* aptos / coral / QAT INT8 (A0 standard): 0.0118 [0.007, 0.017], Holm p = 0.0081, seed SD 0.0082
* aptos / coral / QAT + distance (A1): 0.0122 [0.007, 0.018], Holm p = 0.0081, seed SD 0.0114
* aptos / coral / QAT + guard (A2): 0.0017 [-0.004, 0.007], Holm p = 1.0000, seed SD 0.0045
* aptos / coral / ODG-QAT (A3 full): 0.0061 [0.001, 0.012], Holm p = 0.9569, seed SD 0.0095
* aptos / corn / PTQ INT8: 0.0093 [0.006, 0.012], Holm p = 0.0081, seed SD 0.0026
* aptos / corn / QAT INT8 (A0 standard): 0.0102 [0.007, 0.014], Holm p = 0.0081, seed SD 0.0038

### 7. Harmful vs beneficial drift

* adience / ce / PTQ INT8: -0.0009 [-0.008, 0.007], Holm p = 1.0000, seed SD 0.0020
* adience / ce / QAT INT8 (A0 standard): 0.0016 [-0.008, 0.011], Holm p = 1.0000, seed SD 0.0039
* adience / coral / PTQ INT8: 0.0096 [-0.003, 0.020], Holm p = 1.0000, seed SD 0.0081
* adience / coral / QAT INT8 (A0 standard): 0.0008 [-0.010, 0.012], Holm p = 1.0000, seed SD 0.0078
* adience / coral / QAT + distance (A1): 0.0140 [0.001, 0.030], Holm p = 1.0000, seed SD 0.0050
* adience / coral / QAT + guard (A2): 0.0137 [-0.000, 0.031], Holm p = 1.0000, seed SD 0.0029
* adience / coral / ODG-QAT (A3 full): 0.0271 [0.010, 0.048], Holm p = 0.3256, seed SD 0.0140
* adience / corn / PTQ INT8: -0.0043 [-0.014, 0.006], Holm p = 1.0000, seed SD 0.0017
* adience / corn / QAT INT8 (A0 standard): -0.0106 [-0.027, 0.006], Holm p = 1.0000, seed SD 0.0163
* aesthetics / ce / PTQ INT8: 0.0023 [-0.002, 0.006], Holm p = 1.0000, seed SD 0.0024
* aesthetics / ce / QAT INT8 (A0 standard): 0.0079 [0.001, 0.014], Holm p = 0.7921, seed SD 0.0097
* aesthetics / coral / PTQ INT8: 0.0000 [-0.006, 0.006], Holm p = 1.0000, seed SD 0.0036
* aesthetics / coral / QAT INT8 (A0 standard): 0.0115 [0.000, 0.022], Holm p = 1.0000, seed SD 0.0314
* aesthetics / coral / QAT + distance (A1): 0.0430 [0.031, 0.054], Holm p = 0.0081, seed SD 0.0375
* aesthetics / coral / QAT + guard (A2): 0.0551 [0.040, 0.071], Holm p = 0.0081, seed SD 0.0240
* aesthetics / coral / ODG-QAT (A3 full): 0.0747 [0.063, 0.086], Holm p = 0.0081, seed SD 0.0428
* aesthetics / corn / PTQ INT8: -0.0004 [-0.005, 0.004], Holm p = 1.0000, seed SD 0.0069
* aesthetics / corn / QAT INT8 (A0 standard): 0.0034 [-0.003, 0.010], Holm p = 1.0000, seed SD 0.0072
* aptos / ce / PTQ INT8: 0.0118 [0.003, 0.021], Holm p = 0.4816, seed SD 0.0130
* aptos / ce / QAT INT8 (A0 standard): 0.0045 [-0.006, 0.015], Holm p = 1.0000, seed SD 0.0059
* aptos / coral / PTQ INT8: 0.0186 [0.002, 0.035], Holm p = 0.9569, seed SD 0.0104
* aptos / coral / QAT INT8 (A0 standard): -0.0068 [-0.024, 0.011], Holm p = 1.0000, seed SD 0.0102
* aptos / coral / QAT + distance (A1): 0.0286 [0.011, 0.047], Holm p = 0.1610, seed SD 0.0139
* aptos / coral / QAT + guard (A2): 0.0246 [0.006, 0.044], Holm p = 0.4998, seed SD 0.0055
* aptos / coral / ODG-QAT (A3 full): 0.0241 [0.005, 0.043], Holm p = 0.5205, seed SD 0.0152
* aptos / corn / PTQ INT8: 0.0036 [-0.007, 0.015], Holm p = 1.0000, seed SD 0.0028
* aptos / corn / QAT INT8 (A0 standard): 0.0082 [-0.005, 0.021], Holm p = 1.0000, seed SD 0.0063

**MAI caveat.** adience: majority grade 4 is interior, MAI is informative; aesthetics: majority grade 2 is interior, MAI is informative; aptos: majority grade 0 is at an end of the scale, so MAI and -SDI coincide and MAI is NOT independent evidence here.

## 8. RQ2 - who is vulnerable

| dataset | head | condition | model | predictor | margin_type | coef | odds_ratio | ci_low | ci_high | p | p_holm | significant |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| adience | ce | ptq | logit_B_controlled | margin_z | adjacent-class confidence margin | -0.2716 | 0.7621 | -0.3541 | -0.1892 | 0.0000 | 0.0000 | True |
| adience | ce | ptq | logit_B_controlled | log_freq_z | adjacent-class confidence margin | -0.2768 | 0.7582 | -0.4286 | -0.1251 | 0.0004 | 0.0526 | False |
| adience | ce | ptq | logit_B_controlled | confidence_z | adjacent-class confidence margin | -1.8056 | 0.1644 | -1.9600 | -1.6512 | 0.0000 | 0.0000 | True |
| adience | ce | ptq | logit_B_controlled | is_edge_grade | adjacent-class confidence margin | -0.1830 | 0.8327 | -0.6236 | 0.2576 | 0.4156 | 1.0000 | False |
| adience | ce | ptq | logit_B_controlled | fp32_error_z | adjacent-class confidence margin | -1.1570 | 0.3144 | -1.4786 | -0.8353 | 0.0000 | 0.0000 | True |
| adience | ce | qat_a0 | logit_B_controlled | margin_z | adjacent-class confidence margin | -0.0259 | 0.9744 | -0.1269 | 0.0750 | 0.6148 | 1.0000 | False |
| adience | ce | qat_a0 | logit_B_controlled | log_freq_z | adjacent-class confidence margin | -0.1575 | 0.8543 | -0.3048 | -0.0101 | 0.0362 | 1.0000 | False |
| adience | ce | qat_a0 | logit_B_controlled | confidence_z | adjacent-class confidence margin | -1.4704 | 0.2298 | -1.6633 | -1.2775 | 0.0000 | 0.0000 | True |
| adience | ce | qat_a0 | logit_B_controlled | is_edge_grade | adjacent-class confidence margin | -0.1141 | 0.8922 | -0.5352 | 0.3070 | 0.5955 | 1.0000 | False |
| adience | ce | qat_a0 | logit_B_controlled | fp32_error_z | adjacent-class confidence margin | -1.3063 | 0.2708 | -1.5578 | -1.0547 | 0.0000 | 0.0000 | True |
| adience | coral | ptq | logit_B_controlled | margin_z | ordinal decision margin | -1.2698 | 0.2809 | -1.3616 | -1.1780 | 0.0000 | 0.0000 | True |
| adience | coral | ptq | logit_B_controlled | log_freq_z | ordinal decision margin | -0.0395 | 0.9613 | -0.1768 | 0.0979 | 0.5733 | 1.0000 | False |
| adience | coral | ptq | logit_B_controlled | confidence_z | ordinal decision margin | -0.0995 | 0.9053 | -0.4444 | 0.2455 | 0.5720 | 1.0000 | False |
| adience | coral | ptq | logit_B_controlled | is_edge_grade | ordinal decision margin | -0.3731 | 0.6886 | -1.0345 | 0.2882 | 0.2688 | 1.0000 | False |
| adience | coral | ptq | logit_B_controlled | fp32_error_z | ordinal decision margin | -0.7610 | 0.4672 | -1.0278 | -0.4942 | 0.0000 | 0.0000 | True |
| adience | coral | qat_a0 | logit_B_controlled | margin_z | ordinal decision margin | -0.7713 | 0.4624 | -0.8740 | -0.6686 | 0.0000 | 0.0000 | True |
| adience | coral | qat_a0 | logit_B_controlled | log_freq_z | ordinal decision margin | -0.2951 | 0.7444 | -0.4671 | -0.1232 | 0.0008 | 0.1105 | False |
| adience | coral | qat_a0 | logit_B_controlled | confidence_z | ordinal decision margin | -0.4302 | 0.6503 | -0.8931 | 0.0326 | 0.0685 | 1.0000 | False |
| adience | coral | qat_a0 | logit_B_controlled | is_edge_grade | ordinal decision margin | -0.3449 | 0.7083 | -1.1007 | 0.4109 | 0.3711 | 1.0000 | False |
| adience | coral | qat_a0 | logit_B_controlled | fp32_error_z | ordinal decision margin | -1.0019 | 0.3672 | -1.1290 | -0.8747 | 0.0000 | 0.0000 | True |
| adience | coral | odg_qat | logit_B_controlled | margin_z | ordinal decision margin | -0.7349 | 0.4796 | -0.8289 | -0.6408 | 0.0000 | 0.0000 | True |
| adience | coral | odg_qat | logit_B_controlled | log_freq_z | ordinal decision margin | -0.3568 | 0.6999 | -0.5336 | -0.1800 | 0.0001 | 0.0121 | True |
| adience | coral | odg_qat | logit_B_controlled | confidence_z | ordinal decision margin | -0.0657 | 0.9364 | -0.5306 | 0.3993 | 0.7819 | 1.0000 | False |
| adience | coral | odg_qat | logit_B_controlled | is_edge_grade | ordinal decision margin | -1.4078 | 0.2447 | -2.5512 | -0.2643 | 0.0158 | 1.0000 | False |
| adience | coral | odg_qat | logit_B_controlled | fp32_error_z | ordinal decision margin | -0.8271 | 0.4373 | -0.9877 | -0.6666 | 0.0000 | 0.0000 | True |
| adience | corn | ptq | logit_B_controlled | margin_z | ordinal decision margin | -0.2354 | 0.7903 | -0.3477 | -0.1231 | 0.0000 | 0.0066 | True |
| adience | corn | ptq | logit_B_controlled | log_freq_z | ordinal decision margin | -0.1071 | 0.8985 | -0.2375 | 0.0234 | 0.1076 | 1.0000 | False |
| adience | corn | ptq | logit_B_controlled | confidence_z | ordinal decision margin | -1.8796 | 0.1527 | -2.0146 | -1.7446 | 0.0000 | 0.0000 | True |
| adience | corn | ptq | logit_B_controlled | is_edge_grade | ordinal decision margin | -0.4006 | 0.6699 | -0.8516 | 0.0505 | 0.0818 | 1.0000 | False |
| adience | corn | ptq | logit_B_controlled | fp32_error_z | ordinal decision margin | -0.7629 | 0.4663 | -0.9976 | -0.5282 | 0.0000 | 0.0000 | True |
| adience | corn | qat_a0 | logit_B_controlled | margin_z | ordinal decision margin | 0.0457 | 1.0468 | -0.0628 | 0.1543 | 0.4087 | 1.0000 | False |
| adience | corn | qat_a0 | logit_B_controlled | log_freq_z | ordinal decision margin | -0.0766 | 0.9262 | -0.1708 | 0.0175 | 0.1107 | 1.0000 | False |
| adience | corn | qat_a0 | logit_B_controlled | confidence_z | ordinal decision margin | -1.3627 | 0.2560 | -1.4738 | -1.2516 | 0.0000 | 0.0000 | True |
| adience | corn | qat_a0 | logit_B_controlled | is_edge_grade | ordinal decision margin | -0.3930 | 0.6750 | -0.8167 | 0.0307 | 0.0691 | 1.0000 | False |
| adience | corn | qat_a0 | logit_B_controlled | fp32_error_z | ordinal decision margin | -0.8989 | 0.4070 | -1.1765 | -0.6212 | 0.0000 | 0.0000 | True |
| aesthetics | ce | ptq | logit_B_controlled | margin_z | adjacent-class confidence margin | -0.3766 | 0.6862 | -0.5753 | -0.1779 | 0.0002 | 0.0317 | True |
| aesthetics | ce | ptq | logit_B_controlled | log_freq_z | adjacent-class confidence margin | -0.7664 | 0.4647 | -1.0386 | -0.4941 | 0.0000 | 0.0000 | True |
| aesthetics | ce | ptq | logit_B_controlled | confidence_z | adjacent-class confidence margin | -1.9712 | 0.1393 | -2.4165 | -1.5258 | 0.0000 | 0.0000 | True |
| aesthetics | ce | ptq | logit_B_controlled | is_edge_grade | adjacent-class confidence margin | -0.0807 | 0.9225 | -1.7246 | 1.5632 | 0.9234 | 1.0000 | False |
| aesthetics | ce | ptq | logit_B_controlled | fp32_error_z | adjacent-class confidence margin | -2.1142 | 0.1207 | -2.6456 | -1.5827 | 0.0000 | 0.0000 | True |
| aesthetics | ce | qat_a0 | logit_B_controlled | margin_z | adjacent-class confidence margin | 0.0139 | 1.0140 | -0.1453 | 0.1730 | 0.8645 | 1.0000 | False |
| aesthetics | ce | qat_a0 | logit_B_controlled | log_freq_z | adjacent-class confidence margin | -0.3574 | 0.6995 | -0.5596 | -0.1552 | 0.0005 | 0.0787 | False |
| aesthetics | ce | qat_a0 | logit_B_controlled | confidence_z | adjacent-class confidence margin | -1.3515 | 0.2589 | -1.5654 | -1.1375 | 0.0000 | 0.0000 | True |
| aesthetics | ce | qat_a0 | logit_B_controlled | is_edge_grade | adjacent-class confidence margin | -0.2079 | 0.8123 | -1.2817 | 0.8659 | 0.7043 | 1.0000 | False |
| aesthetics | ce | qat_a0 | logit_B_controlled | fp32_error_z | adjacent-class confidence margin | -1.4198 | 0.2418 | -1.6484 | -1.1912 | 0.0000 | 0.0000 | True |
| aesthetics | coral | ptq | logit_B_controlled | margin_z | ordinal decision margin | -1.3295 | 0.2646 | -1.4653 | -1.1936 | 0.0000 | 0.0000 | True |
| aesthetics | coral | ptq | logit_B_controlled | log_freq_z | ordinal decision margin | 0.0029 | 1.0029 | -0.3294 | 0.3351 | 0.9866 | 1.0000 | False |
| aesthetics | coral | ptq | logit_B_controlled | confidence_z | ordinal decision margin | 0.0751 | 1.0780 | -0.2490 | 0.3993 | 0.6496 | 1.0000 | False |
| aesthetics | coral | ptq | logit_B_controlled | is_edge_grade | ordinal decision margin | 1.0229 | 2.7813 | -0.2366 | 2.2824 | 0.1114 | 1.0000 | False |
| aesthetics | coral | ptq | logit_B_controlled | fp32_error_z | ordinal decision margin | -2.0626 | 0.1271 | -2.4830 | -1.6422 | 0.0000 | 0.0000 | True |
| aesthetics | coral | qat_a0 | logit_B_controlled | margin_z | ordinal decision margin | -0.6197 | 0.5381 | -0.6842 | -0.5553 | 0.0000 | 0.0000 | True |
| aesthetics | coral | qat_a0 | logit_B_controlled | log_freq_z | ordinal decision margin | -0.0323 | 0.9682 | -0.2150 | 0.1503 | 0.7286 | 1.0000 | False |
| aesthetics | coral | qat_a0 | logit_B_controlled | confidence_z | ordinal decision margin | 0.4019 | 1.4947 | 0.2730 | 0.5307 | 0.0000 | 0.0000 | True |
| aesthetics | coral | qat_a0 | logit_B_controlled | is_edge_grade | ordinal decision margin | -1.0906 | 0.3360 | -1.9474 | -0.2339 | 0.0126 | 1.0000 | False |
| aesthetics | coral | qat_a0 | logit_B_controlled | fp32_error_z | ordinal decision margin | -1.2962 | 0.2736 | -1.4565 | -1.1359 | 0.0000 | 0.0000 | True |
| aesthetics | coral | odg_qat | logit_B_controlled | margin_z | ordinal decision margin | -0.5684 | 0.5664 | -0.6299 | -0.5068 | 0.0000 | 0.0000 | True |
| aesthetics | coral | odg_qat | logit_B_controlled | log_freq_z | ordinal decision margin | 0.2112 | 1.2351 | -0.0040 | 0.4264 | 0.0544 | 1.0000 | False |
| aesthetics | coral | odg_qat | logit_B_controlled | confidence_z | ordinal decision margin | 0.7072 | 2.0284 | 0.5797 | 0.8347 | 0.0000 | 0.0000 | True |
| aesthetics | coral | odg_qat | logit_B_controlled | is_edge_grade | ordinal decision margin | -2.5443 | 0.0785 | -3.6117 | -1.4769 | 0.0000 | 0.0005 | True |
| aesthetics | coral | odg_qat | logit_B_controlled | fp32_error_z | ordinal decision margin | -1.1465 | 0.3177 | -1.2888 | -1.0043 | 0.0000 | 0.0000 | True |
| aesthetics | corn | ptq | logit_B_controlled | margin_z | ordinal decision margin | -0.3997 | 0.6705 | -0.6191 | -0.1803 | 0.0004 | 0.0529 | False |
| aesthetics | corn | ptq | logit_B_controlled | log_freq_z | ordinal decision margin | -0.5741 | 0.5632 | -0.8081 | -0.3401 | 0.0000 | 0.0003 | True |
| aesthetics | corn | ptq | logit_B_controlled | confidence_z | ordinal decision margin | -2.0381 | 0.1303 | -2.4499 | -1.6264 | 0.0000 | 0.0000 | True |
| aesthetics | corn | ptq | logit_B_controlled | is_edge_grade | ordinal decision margin | 0.3014 | 1.3517 | -1.0764 | 1.6791 | 0.6681 | 1.0000 | False |
| aesthetics | corn | ptq | logit_B_controlled | fp32_error_z | ordinal decision margin | -1.4843 | 0.2267 | -1.8230 | -1.1457 | 0.0000 | 0.0000 | True |
| aesthetics | corn | qat_a0 | logit_B_controlled | margin_z | ordinal decision margin | 0.1243 | 1.1323 | -0.0898 | 0.3384 | 0.2551 | 1.0000 | False |
| aesthetics | corn | qat_a0 | logit_B_controlled | log_freq_z | ordinal decision margin | -0.4410 | 0.6434 | -0.6154 | -0.2666 | 0.0000 | 0.0001 | True |
| aesthetics | corn | qat_a0 | logit_B_controlled | confidence_z | ordinal decision margin | -1.7101 | 0.1808 | -1.9949 | -1.4253 | 0.0000 | 0.0000 | True |
| aesthetics | corn | qat_a0 | logit_B_controlled | is_edge_grade | ordinal decision margin | 0.6451 | 1.9062 | -0.4282 | 1.7185 | 0.2388 | 1.0000 | False |
| aesthetics | corn | qat_a0 | logit_B_controlled | fp32_error_z | ordinal decision margin | -1.5253 | 0.2176 | -1.7832 | -1.2674 | 0.0000 | 0.0000 | True |
| aptos | ce | ptq | logit_B_controlled | margin_z | adjacent-class confidence margin | -0.0639 | 0.9381 | -0.2867 | 0.1589 | 0.5740 | 1.0000 | False |
| aptos | ce | ptq | logit_B_controlled | log_freq_z | adjacent-class confidence margin | 0.1453 | 1.1564 | -0.2515 | 0.5422 | 0.4729 | 1.0000 | False |
| aptos | ce | ptq | logit_B_controlled | confidence_z | adjacent-class confidence margin | -1.6893 | 0.1846 | -2.1208 | -1.2578 | 0.0000 | 0.0000 | True |
| aptos | ce | ptq | logit_B_controlled | is_edge_grade | adjacent-class confidence margin | -0.4909 | 0.6121 | -1.4046 | 0.4229 | 0.2924 | 1.0000 | False |
| aptos | ce | ptq | logit_B_controlled | fp32_error_z | adjacent-class confidence margin | -1.1169 | 0.3273 | -1.7235 | -0.5102 | 0.0003 | 0.0465 | True |
| aptos | ce | qat_a0 | logit_B_controlled | margin_z | adjacent-class confidence margin | -0.0735 | 0.9292 | -0.2618 | 0.1149 | 0.4447 | 1.0000 | False |
| aptos | ce | qat_a0 | logit_B_controlled | log_freq_z | adjacent-class confidence margin | 0.1107 | 1.1170 | -0.1822 | 0.4035 | 0.4590 | 1.0000 | False |
| aptos | ce | qat_a0 | logit_B_controlled | confidence_z | adjacent-class confidence margin | -1.8098 | 0.1637 | -2.1965 | -1.4231 | 0.0000 | 0.0000 | True |
| aptos | ce | qat_a0 | logit_B_controlled | is_edge_grade | adjacent-class confidence margin | 0.2315 | 1.2605 | -0.4879 | 0.9509 | 0.5282 | 1.0000 | False |
| aptos | ce | qat_a0 | logit_B_controlled | fp32_error_z | adjacent-class confidence margin | -0.9570 | 0.3840 | -1.4685 | -0.4456 | 0.0002 | 0.0372 | True |
| aptos | coral | ptq | logit_B_controlled | margin_z | ordinal decision margin | -0.7877 | 0.4549 | -1.0836 | -0.4918 | 0.0000 | 0.0000 | True |
| aptos | coral | ptq | logit_B_controlled | log_freq_z | ordinal decision margin | -0.2082 | 0.8120 | -0.4598 | 0.0433 | 0.1047 | 1.0000 | False |
| aptos | coral | ptq | logit_B_controlled | confidence_z | ordinal decision margin | -1.5209 | 0.2185 | -2.1227 | -0.9192 | 0.0000 | 0.0001 | True |
| aptos | coral | ptq | logit_B_controlled | is_edge_grade | ordinal decision margin | 0.4882 | 1.6294 | -0.4354 | 1.4119 | 0.3002 | 1.0000 | False |
| aptos | coral | ptq | logit_B_controlled | fp32_error_z | ordinal decision margin | -0.5253 | 0.5914 | -0.7770 | -0.2735 | 0.0000 | 0.0070 | True |
| aptos | coral | qat_a0 | logit_B_controlled | margin_z | ordinal decision margin | -0.5912 | 0.5537 | -0.9050 | -0.2774 | 0.0002 | 0.0342 | True |
| aptos | coral | qat_a0 | logit_B_controlled | log_freq_z | ordinal decision margin | -0.3929 | 0.6751 | -0.6262 | -0.1595 | 0.0010 | 0.1383 | False |
| aptos | coral | qat_a0 | logit_B_controlled | confidence_z | ordinal decision margin | -1.8858 | 0.1517 | -2.3838 | -1.3877 | 0.0000 | 0.0000 | True |
| aptos | coral | qat_a0 | logit_B_controlled | is_edge_grade | ordinal decision margin | 0.9722 | 2.6437 | 0.1947 | 1.7497 | 0.0143 | 1.0000 | False |
| aptos | coral | qat_a0 | logit_B_controlled | fp32_error_z | ordinal decision margin | -0.7766 | 0.4600 | -1.0193 | -0.5339 | 0.0000 | 0.0000 | True |
| aptos | coral | odg_qat | logit_B_controlled | margin_z | ordinal decision margin | -0.6723 | 0.5105 | -0.9479 | -0.3967 | 0.0000 | 0.0003 | True |
| aptos | coral | odg_qat | logit_B_controlled | log_freq_z | ordinal decision margin | -0.1261 | 0.8815 | -0.3294 | 0.0772 | 0.2241 | 1.0000 | False |
| aptos | coral | odg_qat | logit_B_controlled | confidence_z | ordinal decision margin | -1.3262 | 0.2655 | -1.8144 | -0.8380 | 0.0000 | 0.0000 | True |
| aptos | coral | odg_qat | logit_B_controlled | is_edge_grade | ordinal decision margin | -0.1560 | 0.8555 | -1.0267 | 0.7146 | 0.7254 | 1.0000 | False |
| aptos | coral | odg_qat | logit_B_controlled | fp32_error_z | ordinal decision margin | -0.7053 | 0.4940 | -0.9418 | -0.4688 | 0.0000 | 0.0000 | True |
| aptos | corn | ptq | logit_B_controlled | margin_z | ordinal decision margin | -0.0109 | 0.9891 | -0.3195 | 0.2977 | 0.9447 | 1.0000 | False |
| aptos | corn | ptq | logit_B_controlled | log_freq_z | ordinal decision margin | -0.0888 | 0.9150 | -0.4468 | 0.2691 | 0.6267 | 1.0000 | False |
| aptos | corn | ptq | logit_B_controlled | confidence_z | ordinal decision margin | -2.1237 | 0.1196 | -2.6358 | -1.6115 | 0.0000 | 0.0000 | True |
| aptos | corn | ptq | logit_B_controlled | is_edge_grade | ordinal decision margin | 0.0936 | 1.0981 | -0.5369 | 0.7241 | 0.7712 | 1.0000 | False |
| aptos | corn | ptq | logit_B_controlled | fp32_error_z | ordinal decision margin | -0.7616 | 0.4669 | -1.2517 | -0.2715 | 0.0023 | 0.3134 | False |
| aptos | corn | qat_a0 | logit_B_controlled | margin_z | ordinal decision margin | 0.3732 | 1.4524 | 0.0418 | 0.7046 | 0.0273 | 1.0000 | False |
| aptos | corn | qat_a0 | logit_B_controlled | log_freq_z | ordinal decision margin | -0.1293 | 0.8787 | -0.4367 | 0.1781 | 0.4098 | 1.0000 | False |
| aptos | corn | qat_a0 | logit_B_controlled | confidence_z | ordinal decision margin | -2.0978 | 0.1227 | -2.5101 | -1.6855 | 0.0000 | 0.0000 | True |
| aptos | corn | qat_a0 | logit_B_controlled | is_edge_grade | ordinal decision margin | 0.5150 | 1.6736 | -0.0598 | 1.0898 | 0.0791 | 1.0000 | False |
| aptos | corn | qat_a0 | logit_B_controlled | fp32_error_z | ordinal decision margin | -0.9421 | 0.3898 | -1.3511 | -0.5331 | 0.0000 | 0.0011 | True |

Coefficients are adjusted **associations** on standardised predictors with cluster-robust standard errors, not causal effects. The specification shown adds FP32 baseline error, confidence and edge position as controls.

**Margin stability across specifications.** The margin association was refitted without controls (Model A), with controls (Model B) and on the subset the FP32 model already classified correctly:

| dataset | head | condition | A_hypothesis_margin_coef | B_controlled_margin_coef | A_fp32_correct_margin_coef | margin_stability |
| --- | --- | --- | --- | --- | --- | --- |
| adience | ce | ptq | -0.8217 | -0.2716 | -1.1487 | STABLE |
| adience | ce | qat_a0 | -0.6695 | -0.0259 | -1.1467 | SIGN-STABLE |
| adience | coral | ptq | -1.2126 | -1.2698 | -1.6464 | STABLE |
| adience | coral | qat_a0 | -0.8143 | -0.7713 | -1.2395 | STABLE |
| adience | coral | odg_qat | -0.8147 | -0.7349 | -1.3090 | STABLE |
| adience | corn | ptq | -0.7213 | -0.2354 | -0.8647 | STABLE |
| adience | corn | qat_a0 | -0.4746 | 0.0457 | -0.5683 | SIGN FLIPS UNDER CONTROLS |
| aesthetics | ce | ptq | -0.8941 | -0.3766 | -1.2322 | STABLE |
| aesthetics | ce | qat_a0 | -0.6577 | 0.0139 | -0.9444 | SIGN FLIPS UNDER CONTROLS |
| aesthetics | coral | ptq | -0.9934 | -1.3295 | -1.5033 | STABLE |
| aesthetics | coral | qat_a0 | -0.4815 | -0.6197 | -0.7720 | STABLE |
| aesthetics | coral | odg_qat | -0.4348 | -0.5684 | -0.7716 | STABLE |
| aesthetics | corn | ptq | -1.0867 | -0.3997 | -1.3256 | STABLE |
| aesthetics | corn | qat_a0 | -0.8314 | 0.1243 | -1.1252 | SIGN FLIPS UNDER CONTROLS |
| aptos | ce | ptq | -0.7143 | -0.0639 | -0.7738 | SIGN-STABLE |
| aptos | ce | qat_a0 | -0.7324 | -0.0735 | -0.7786 | SIGN-STABLE |
| aptos | coral | ptq | -1.1669 | -0.7877 | -1.9194 | STABLE |
| aptos | coral | qat_a0 | -1.0337 | -0.5912 | -1.7880 | STABLE |
| aptos | coral | odg_qat | -1.1918 | -0.6723 | -1.9543 | STABLE |
| aptos | corn | ptq | -0.6782 | -0.0109 | -0.7154 | SIGN-STABLE |
| aptos | corn | qat_a0 | -0.4469 | 0.3732 | -0.4746 | SIGN FLIPS UNDER CONTROLS |

For the CE control head the predictor is an **adjacent-class confidence margin**, not an ordinal decision margin; the two are reported separately and never pooled.

## 9. ODG-QAT ablation

| dataset | head | Arm | comp_qwk | comp_qwk_sd | qwk_retention | comp_mae | ocie_mean | ocie_mean_sd | sdi | harmful_drift_rate | harmful_drift_rate_sd | beneficial_drift_rate | mai |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| adience | coral | A3 full ODG-QAT (distance + guard) | 0.8968 | 0.0030 | 0.9967 | 0.6488 | 0.0325 | 0.0014 | -0.0079 | 0.1241 | 0.0140 | 0.0969 | -0.0088 |
| adience | coral | A0 standard QAT | 0.9022 | 0.0003 | 1.0027 | 0.6217 | 0.0285 | 0.0013 | -0.0049 | 0.0987 | 0.0078 | 0.0979 | -0.0031 |
| adience | coral | A1 QAT + distance-aware loss | 0.8998 | 0.0016 | 1.0000 | 0.6355 | 0.0288 | 0.0012 | -0.0028 | 0.1060 | 0.0050 | 0.0919 | -0.0086 |
| adience | coral | A2 QAT + margin guard | 0.8988 | 0.0015 | 0.9988 | 0.6351 | 0.0319 | 0.0007 | -0.0109 | 0.1155 | 0.0029 | 0.1019 | -0.0040 |
| aesthetics | coral | A3 full ODG-QAT (distance + guard) | 0.4399 | 0.0352 | 0.9598 | 0.5568 | 0.0522 | 0.0105 | 0.0201 | 0.1418 | 0.0428 | 0.0671 | -0.0286 |
| aesthetics | coral | A0 standard QAT | 0.4565 | 0.0051 | 0.9975 | 0.4936 | 0.0442 | 0.0075 | 0.0141 | 0.0941 | 0.0314 | 0.0826 | -0.0094 |
| aesthetics | coral | A1 QAT + distance-aware loss | 0.4481 | 0.0050 | 0.9793 | 0.5252 | 0.0491 | 0.0106 | 0.0219 | 0.1197 | 0.0375 | 0.0766 | -0.0207 |
| aesthetics | coral | A2 QAT + margin guard | 0.4487 | 0.0292 | 0.9794 | 0.5372 | 0.0520 | 0.0070 | 0.0173 | 0.1316 | 0.0240 | 0.0765 | -0.0219 |
| aptos | coral | A3 full ODG-QAT (distance + guard) | 0.8476 | 0.0057 | 0.9883 | 0.4006 | 0.0416 | 0.0063 | -0.0061 | 0.0919 | 0.0152 | 0.0678 | 0.0061 |
| aptos | coral | A0 standard QAT | 0.8513 | 0.0048 | 0.9926 | 0.3706 | 0.0405 | 0.0043 | -0.0118 | 0.0741 | 0.0102 | 0.0809 | 0.0118 |
| aptos | coral | A1 QAT + distance-aware loss | 0.8395 | 0.0041 | 0.9789 | 0.4075 | 0.0431 | 0.0043 | -0.0122 | 0.0960 | 0.0139 | 0.0673 | 0.0122 |
| aptos | coral | A2 QAT + margin guard | 0.8468 | 0.0035 | 0.9873 | 0.4029 | 0.0394 | 0.0017 | -0.0017 | 0.0882 | 0.0055 | 0.0637 | 0.0017 |

* adience / coral / A1 QAT + distance-aware loss vs A0: harmful drift 0.0987 -> 0.1060 (reduction -0.0073, [-0.000, 0.016]); QWK diff -0.0024 -> NON_INFERIOR; verdict **NOT SUPPORTED**
* adience / coral / A2 QAT + margin guard vs A0: harmful drift 0.0987 -> 0.1155 (reduction -0.0169, [0.007, 0.028]); QWK diff -0.0035 -> NON_INFERIOR; verdict **NOT SUPPORTED**
* adience / coral / A3 full ODG-QAT (distance + guard) vs A0: harmful drift 0.0987 -> 0.1241 (reduction -0.0254, [0.012, 0.042]); QWK diff -0.0054 -> NON_INFERIOR; verdict **NOT SUPPORTED**
* aesthetics / coral / A1 QAT + distance-aware loss vs A0: harmful drift 0.0941 -> 0.1197 (reduction -0.0255, [0.020, 0.031]); QWK diff -0.0084 -> INCONCLUSIVE; verdict **NOT SUPPORTED**
* aesthetics / coral / A2 QAT + margin guard vs A0: harmful drift 0.0941 -> 0.1316 (reduction -0.0375, [0.028, 0.046]); QWK diff -0.0078 -> INCONCLUSIVE; verdict **NOT SUPPORTED**
* aesthetics / coral / A3 full ODG-QAT (distance + guard) vs A0: harmful drift 0.0941 -> 0.1418 (reduction -0.0477, [0.040, 0.056]); QWK diff -0.0166 -> INCONCLUSIVE; verdict **NOT SUPPORTED**
* aptos / coral / A1 QAT + distance-aware loss vs A0: harmful drift 0.0741 -> 0.0960 (reduction -0.0218, [0.010, 0.034]); QWK diff -0.0118 -> INCONCLUSIVE; verdict **NOT SUPPORTED**
* aptos / coral / A2 QAT + margin guard vs A0: harmful drift 0.0741 -> 0.0882 (reduction -0.0141, [-0.001, 0.030]); QWK diff -0.0045 -> INCONCLUSIVE; verdict **NOT SUPPORTED**
* aptos / coral / A3 full ODG-QAT (distance + guard) vs A0: harmful drift 0.0741 -> 0.0919 (reduction -0.0177, [0.003, 0.032]); QWK diff -0.0037 -> INCONCLUSIVE; verdict **NOT SUPPORTED**

## 10. Efficiency

| Dataset | Head | Condition | Size (MB) | Size vs FP32 | Latency b1 median (ms) | Latency b1 p90 (ms) | Latency b1 p95 (ms) | Speedup vs FP32 | Throughput b1 (img/s) | Throughput b8 (img/s) | Params (M) | INT8 verified |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| adience | ce | FP32 | 42.727 | 1.000 | 57.524 | 59.684 | 60.666 | 1.000 | 17.384 | 21.691 | 11.181 | False |
| adience | ce | PTQ INT8 | 10.793 | 3.959 | 31.692 | 33.393 | 33.617 | 1.815 | 31.554 | 34.018 | n/a | True |
| adience | ce | QAT INT8 (A0 standard) | 10.793 | 3.959 | 31.938 | 33.520 | 34.245 | 1.801 | 31.311 | 33.871 | n/a | True |
| adience | coral | FP32 | 42.714 | 1.000 | 58.097 | 62.262 | 63.123 | 1.000 | 17.212 | 21.605 | 11.177 | False |
| adience | coral | ODG-QAT (A3 full) | 10.790 | 3.959 | 32.542 | 36.081 | 36.678 | 1.785 | 30.729 | 33.217 | n/a | True |
| adience | coral | PTQ INT8 | 10.790 | 3.959 | 30.667 | 32.951 | 33.571 | 1.894 | 32.609 | 34.078 | n/a | True |
| adience | coral | QAT INT8 (A0 standard) | 10.790 | 3.959 | 32.047 | 33.647 | 33.942 | 1.813 | 31.204 | 33.759 | n/a | True |
| adience | coral | QAT + distance (A1) | 10.790 | 3.959 | 31.758 | 33.236 | 33.894 | 1.829 | 31.488 | 33.459 | n/a | True |
| adience | coral | QAT + guard (A2) | 10.790 | 3.959 | 32.179 | 34.403 | 34.940 | 1.805 | 31.076 | 33.062 | n/a | True |
| adience | corn | FP32 | 42.725 | 1.000 | 58.727 | 61.618 | 62.472 | 1.000 | 17.028 | 21.508 | 11.180 | False |
| adience | corn | PTQ INT8 | 10.792 | 3.959 | 32.260 | 34.464 | 34.759 | 1.820 | 30.998 | 33.507 | n/a | True |
| adience | corn | QAT INT8 (A0 standard) | 10.792 | 3.959 | 32.114 | 33.524 | 34.786 | 1.829 | 31.139 | 33.092 | n/a | True |
| aesthetics | ce | FP32 | 42.721 | 1.000 | 59.075 | 61.196 | 61.848 | 1.000 | 16.928 | 21.557 | 11.179 | False |
| aesthetics | ce | PTQ INT8 | 10.791 | 3.959 | 31.700 | 33.966 | 34.258 | 1.864 | 31.546 | 33.751 | n/a | True |
| aesthetics | ce | QAT INT8 (A0 standard) | 10.791 | 3.959 | 31.444 | 33.339 | 33.756 | 1.879 | 31.802 | 33.900 | n/a | True |
| aesthetics | coral | FP32 | 42.714 | 1.000 | 58.004 | 59.525 | 59.709 | 1.000 | 17.240 | 21.479 | 11.177 | False |
| aesthetics | coral | ODG-QAT (A3 full) | 10.790 | 3.959 | 32.104 | 33.760 | 33.967 | 1.807 | 31.149 | 33.778 | n/a | True |
| aesthetics | coral | PTQ INT8 | 10.790 | 3.959 | 32.234 | 33.610 | 34.391 | 1.799 | 31.023 | 33.378 | n/a | True |
| aesthetics | coral | QAT INT8 (A0 standard) | 10.790 | 3.959 | 32.100 | 33.180 | 33.467 | 1.807 | 31.153 | 34.142 | n/a | True |
| aesthetics | coral | QAT + distance (A1) | 10.790 | 3.959 | 31.571 | 33.507 | 33.729 | 1.837 | 31.674 | 33.948 | n/a | True |
| aesthetics | coral | QAT + guard (A2) | 10.790 | 3.959 | 31.987 | 33.500 | 34.037 | 1.813 | 31.262 | 33.529 | n/a | True |
| aesthetics | corn | FP32 | 42.719 | 1.000 | 60.103 | 63.105 | 64.253 | 1.000 | 16.638 | 21.872 | 11.179 | False |
| aesthetics | corn | PTQ INT8 | 10.791 | 3.959 | 31.408 | 32.848 | 33.302 | 1.914 | 31.839 | 33.595 | n/a | True |
| aesthetics | corn | QAT INT8 (A0 standard) | 10.791 | 3.959 | 32.301 | 33.460 | 33.738 | 1.861 | 30.959 | 33.356 | n/a | True |
| aptos | ce | FP32 | 42.721 | 1.000 | 59.883 | 63.338 | 64.095 | 1.000 | 16.699 | 21.810 | 11.179 | False |
| aptos | ce | PTQ INT8 | 10.791 | 3.959 | 32.101 | 33.107 | 33.353 | 1.865 | 31.151 | 33.417 | n/a | True |
| aptos | ce | QAT INT8 (A0 standard) | 10.791 | 3.959 | 31.742 | 33.128 | 33.314 | 1.887 | 31.504 | 33.852 | n/a | True |
| aptos | coral | FP32 | 42.714 | 1.000 | 59.454 | 63.626 | 64.800 | 1.000 | 16.820 | 21.826 | 11.177 | False |
| aptos | coral | ODG-QAT (A3 full) | 10.790 | 3.959 | 32.533 | 35.471 | 36.650 | 1.828 | 30.738 | 33.314 | n/a | True |
| aptos | coral | PTQ INT8 | 10.790 | 3.959 | 32.074 | 34.188 | 34.350 | 1.854 | 31.178 | 33.758 | n/a | True |
| aptos | coral | QAT INT8 (A0 standard) | 10.790 | 3.959 | 32.472 | 33.833 | 34.688 | 1.831 | 30.796 | 33.429 | n/a | True |
| aptos | coral | QAT + distance (A1) | 10.790 | 3.959 | 32.231 | 33.314 | 33.945 | 1.845 | 31.026 | 33.221 | n/a | True |
| aptos | coral | QAT + guard (A2) | 10.790 | 3.959 | 32.977 | 33.990 | 34.008 | 1.803 | 30.324 | 33.666 | n/a | True |
| aptos | corn | FP32 | 42.719 | 1.000 | 57.672 | 60.585 | 61.724 | 1.000 | 17.339 | 21.930 | 11.179 | False |
| aptos | corn | PTQ INT8 | 10.791 | 3.959 | 31.758 | 33.713 | 34.579 | 1.816 | 31.489 | 33.584 | n/a | True |
| aptos | corn | QAT INT8 (A0 standard) | 10.791 | 3.959 | 32.288 | 34.296 | 35.355 | 1.786 | 30.971 | 33.642 | n/a | True |

Deployment parity (ODG-QAT vs standard QAT): identical serialized size in 3/3 cells.

## 11. Statistical procedure

* **Effect and interval**: cluster bootstrap, 10000 replicates, 95% percentile CI.
* **p-value**: cluster sign-flip permutation, 10000 replicates. The bootstrap is not used for inference.
* **O-CIE**: estimate + CI + practical threshold, deliberately with no p-value - it is non-negative, so its null is rejected by any prediction change at all.
* **Correction**: Holm-Bonferroni within each RQ family separately (alpha = 0.05); the families are never pooled.
* **Clusters**: adience = user_id (163 clusters); aesthetics = owner (5331 clusters); aptos = duplicate_group (3523 clusters).
* **Multi-seed**: per-sample seed averaging with the between-seed SD reported separately; seeds are never treated as independent samples.
* **Non-inferiority margin for QWK**: 0.01, fixed and hashed in `configs/final_protocol.json` (sha256 `d46fbb5cd8c3534a`) before the test split was unlocked at 2026-12-24T05:41:15Z.

## 12. RQ status

* **RQ1**: SUPPORTED x62, NOT SUPPORTED x32, INCONCLUSIVE x26, PARTIALLY SUPPORTED x16
* **RQ2**: INCONCLUSIVE x26, SUPPORTED x16
* **RQ3**: NOT SUPPORTED x3, INCONCLUSIVE x2, NON_INFERIOR x1, SUPPORTED x1

| RQ | scope | claim | effect | ci | adjusted_p | status |
| --- | --- | --- | --- | --- | --- | --- |
| RQ1 | adience / ce / PTQ INT8 | Compression drift is directional (downward) | -0.0020 | [-0.003, -0.001] | 0.6767 | NOT SUPPORTED |
| RQ1 | adience / ce / PTQ INT8 | Compression pulls predictions toward the majority grade | +0.0017 | [0.000, 0.003] | 0.7314 | NOT SUPPORTED |
| RQ1 | adience / ce / PTQ INT8 | Compression displaces ordinal predictions (magnitude) | 0.0110 | [0.009, 0.013] | n/a | SUPPORTED |
| RQ1 | adience / ce / PTQ INT8 | Compression-induced change is asymmetric w.r.t. ground truth | -0.0009 | [-0.008, 0.007] | 1 | NOT SUPPORTED |
| RQ1 | adience / ce / QAT INT8 (A0 standard) | Compression drift is directional (downward) | -0.0019 | [-0.004, 0.001] | 1 | NOT SUPPORTED |
| RQ1 | adience / ce / QAT INT8 (A0 standard) | Compression pulls predictions toward the majority grade | +0.0003 | [-0.002, 0.002] | 1 | NOT SUPPORTED |
| RQ1 | adience / ce / QAT INT8 (A0 standard) | Compression displaces ordinal predictions (magnitude) | 0.0286 | [0.025, 0.033] | n/a | SUPPORTED |
| RQ1 | adience / ce / QAT INT8 (A0 standard) | Compression-induced change is asymmetric w.r.t. ground truth | +0.0016 | [-0.008, 0.011] | 1 | NOT SUPPORTED |
| RQ1 | adience / coral / ODG-QAT (A3 full) | Compression drift is directional (downward) | -0.0079 | [-0.013, -0.003] | 0.1222 | PARTIALLY SUPPORTED |
| RQ1 | adience / coral / ODG-QAT (A3 full) | Compression pulls predictions toward the majority grade | -0.0088 | [-0.014, -0.005] | 0.008099 | SUPPORTED |
| RQ1 | adience / coral / ODG-QAT (A3 full) | Compression displaces ordinal predictions (magnitude) | 0.0325 | [0.027, 0.039] | n/a | SUPPORTED |
| RQ1 | adience / coral / ODG-QAT (A3 full) | Compression-induced change is asymmetric w.r.t. ground truth | +0.0271 | [0.010, 0.048] | 0.3256 | PARTIALLY SUPPORTED |
| RQ1 | adience / coral / PTQ INT8 | Compression drift is directional (upward) | +0.0051 | [0.004, 0.007] | 0.008099 | SUPPORTED |
| RQ1 | adience / coral / PTQ INT8 | Compression pulls predictions toward the majority grade | -0.0024 | [-0.004, -0.001] | 0.2205 | NOT SUPPORTED |
| RQ1 | adience / coral / PTQ INT8 | Compression displaces ordinal predictions (magnitude) | 0.0150 | [0.012, 0.018] | n/a | SUPPORTED |
| RQ1 | adience / coral / PTQ INT8 | Compression-induced change is asymmetric w.r.t. ground truth | +0.0096 | [-0.003, 0.020] | 1 | NOT SUPPORTED |
| RQ1 | adience / coral / QAT INT8 (A0 standard) | Compression drift is directional (downward) | -0.0049 | [-0.007, -0.003] | 0.07999 | NOT SUPPORTED |
| RQ1 | adience / coral / QAT INT8 (A0 standard) | Compression pulls predictions toward the majority grade | -0.0031 | [-0.006, -0.001] | 0.5205 | NOT SUPPORTED |
| RQ1 | adience / coral / QAT INT8 (A0 standard) | Compression displaces ordinal predictions (magnitude) | 0.0285 | [0.024, 0.033] | n/a | SUPPORTED |
| RQ1 | adience / coral / QAT INT8 (A0 standard) | Compression-induced change is asymmetric w.r.t. ground truth | +0.0008 | [-0.010, 0.012] | 1 | NOT SUPPORTED |
| RQ1 | adience / coral / QAT + distance (A1) | Compression drift is directional (downward) | -0.0028 | [-0.006, 0.001] | 1 | NOT SUPPORTED |
| RQ1 | adience / coral / QAT + distance (A1) | Compression pulls predictions toward the majority grade | -0.0086 | [-0.012, -0.006] | 0.008099 | SUPPORTED |
| RQ1 | adience / coral / QAT + distance (A1) | Compression displaces ordinal predictions (magnitude) | 0.0288 | [0.024, 0.035] | n/a | SUPPORTED |
| RQ1 | adience / coral / QAT + distance (A1) | Compression-induced change is asymmetric w.r.t. ground truth | +0.0140 | [0.001, 0.030] | 1 | PARTIALLY SUPPORTED |
| RQ1 | adience / coral / QAT + guard (A2) | Compression drift is directional (downward) | -0.0109 | [-0.015, -0.007] | 0.0153 | SUPPORTED |
| RQ1 | adience / coral / QAT + guard (A2) | Compression pulls predictions toward the majority grade | -0.0040 | [-0.009, -0.001] | 1 | NOT SUPPORTED |
| RQ1 | adience / coral / QAT + guard (A2) | Compression displaces ordinal predictions (magnitude) | 0.0319 | [0.026, 0.038] | n/a | SUPPORTED |
| RQ1 | adience / coral / QAT + guard (A2) | Compression-induced change is asymmetric w.r.t. ground truth | +0.0137 | [-0.000, 0.031] | 1 | PARTIALLY SUPPORTED |
| RQ1 | adience / corn / PTQ INT8 | Compression drift is directional (upward) | +0.0011 | [-0.000, 0.003] | 1 | NOT SUPPORTED |
| RQ1 | adience / corn / PTQ INT8 | Compression pulls predictions toward the majority grade | -0.0006 | [-0.002, 0.001] | 1 | NOT SUPPORTED |
| RQ1 | adience / corn / PTQ INT8 | Compression displaces ordinal predictions (magnitude) | 0.0094 | [0.008, 0.011] | n/a | SUPPORTED |
| RQ1 | adience / corn / PTQ INT8 | Compression-induced change is asymmetric w.r.t. ground truth | -0.0043 | [-0.014, 0.006] | 1 | NOT SUPPORTED |
| RQ1 | adience / corn / QAT INT8 (A0 standard) | Compression drift is directional (upward) | +0.0068 | [0.004, 0.010] | 0.008099 | SUPPORTED |
| RQ1 | adience / corn / QAT INT8 (A0 standard) | Compression pulls predictions toward the majority grade | -0.0036 | [-0.006, -0.001] | 0.5083 | NOT SUPPORTED |
| RQ1 | adience / corn / QAT INT8 (A0 standard) | Compression displaces ordinal predictions (magnitude) | 0.0283 | [0.025, 0.032] | n/a | SUPPORTED |
| RQ1 | adience / corn / QAT INT8 (A0 standard) | Compression-induced change is asymmetric w.r.t. ground truth | -0.0106 | [-0.027, 0.006] | 1 | NOT SUPPORTED |
| RQ1 | aesthetics / ce / PTQ INT8 | Compression drift is directional (downward) | -0.0057 | [-0.007, -0.005] | 0.008099 | SUPPORTED |
| RQ1 | aesthetics / ce / PTQ INT8 | Compression pulls predictions toward the majority grade | +0.0046 | [0.004, 0.006] | 0.008099 | PARTIALLY SUPPORTED |
| RQ1 | aesthetics / ce / PTQ INT8 | Compression displaces ordinal predictions (magnitude) | 0.0073 | [0.006, 0.008] | n/a | SUPPORTED |
| RQ1 | aesthetics / ce / PTQ INT8 | Compression-induced change is asymmetric w.r.t. ground truth | +0.0023 | [-0.002, 0.006] | 1 | NOT SUPPORTED |
| RQ1 | aesthetics / ce / QAT INT8 (A0 standard) | Compression drift is directional (downward) | -0.0020 | [-0.004, -0.000] | 1 | NOT SUPPORTED |
| RQ1 | aesthetics / ce / QAT INT8 (A0 standard) | Compression pulls predictions toward the majority grade | +0.0001 | [-0.002, 0.002] | 1 | NOT SUPPORTED |
| RQ1 | aesthetics / ce / QAT INT8 (A0 standard) | Compression displaces ordinal predictions (magnitude) | 0.0232 | [0.021, 0.025] | n/a | SUPPORTED |
| RQ1 | aesthetics / ce / QAT INT8 (A0 standard) | Compression-induced change is asymmetric w.r.t. ground truth | +0.0079 | [0.001, 0.014] | 0.7921 | NOT SUPPORTED |
| RQ1 | aesthetics / coral / ODG-QAT (A3 full) | Compression drift is directional (upward) | +0.0201 | [0.017, 0.023] | 0.008099 | SUPPORTED |
| RQ1 | aesthetics / coral / ODG-QAT (A3 full) | Compression pulls predictions toward the majority grade | -0.0286 | [-0.031, -0.026] | 0.008099 | SUPPORTED |
| RQ1 | aesthetics / coral / ODG-QAT (A3 full) | Compression displaces ordinal predictions (magnitude) | 0.0522 | [0.050, 0.055] | n/a | SUPPORTED |
| RQ1 | aesthetics / coral / ODG-QAT (A3 full) | Compression-induced change is asymmetric w.r.t. ground truth | +0.0747 | [0.063, 0.086] | 0.008099 | SUPPORTED |
| RQ1 | aesthetics / coral / PTQ INT8 | Compression drift is directional (downward) | -0.0038 | [-0.005, -0.002] | 0.008099 | PARTIALLY SUPPORTED |
| RQ1 | aesthetics / coral / PTQ INT8 | Compression pulls predictions toward the majority grade | +0.0009 | [-0.001, 0.002] | 1 | NOT SUPPORTED |
| RQ1 | aesthetics / coral / PTQ INT8 | Compression displaces ordinal predictions (magnitude) | 0.0160 | [0.015, 0.017] | n/a | SUPPORTED |
| RQ1 | aesthetics / coral / PTQ INT8 | Compression-induced change is asymmetric w.r.t. ground truth | +0.0000 | [-0.006, 0.006] | 1 | NOT SUPPORTED |
| RQ1 | aesthetics / coral / QAT INT8 (A0 standard) | Compression drift is directional (upward) | +0.0141 | [0.012, 0.016] | 0.008099 | SUPPORTED |
| RQ1 | aesthetics / coral / QAT INT8 (A0 standard) | Compression pulls predictions toward the majority grade | -0.0094 | [-0.012, -0.006] | 0.008099 | SUPPORTED |
| RQ1 | aesthetics / coral / QAT INT8 (A0 standard) | Compression displaces ordinal predictions (magnitude) | 0.0442 | [0.042, 0.046] | n/a | SUPPORTED |
| RQ1 | aesthetics / coral / QAT INT8 (A0 standard) | Compression-induced change is asymmetric w.r.t. ground truth | +0.0115 | [0.000, 0.022] | 1 | PARTIALLY SUPPORTED |
| RQ1 | aesthetics / coral / QAT + distance (A1) | Compression drift is directional (upward) | +0.0219 | [0.019, 0.025] | 0.008099 | SUPPORTED |
| RQ1 | aesthetics / coral / QAT + distance (A1) | Compression pulls predictions toward the majority grade | -0.0207 | [-0.023, -0.018] | 0.008099 | SUPPORTED |
| RQ1 | aesthetics / coral / QAT + distance (A1) | Compression displaces ordinal predictions (magnitude) | 0.0491 | [0.047, 0.051] | n/a | SUPPORTED |
| RQ1 | aesthetics / coral / QAT + distance (A1) | Compression-induced change is asymmetric w.r.t. ground truth | +0.0430 | [0.031, 0.054] | 0.008099 | SUPPORTED |
| RQ1 | aesthetics / coral / QAT + guard (A2) | Compression drift is directional (upward) | +0.0173 | [0.013, 0.022] | 0.008099 | SUPPORTED |
| RQ1 | aesthetics / coral / QAT + guard (A2) | Compression pulls predictions toward the majority grade | -0.0219 | [-0.026, -0.018] | 0.008099 | SUPPORTED |
| RQ1 | aesthetics / coral / QAT + guard (A2) | Compression displaces ordinal predictions (magnitude) | 0.0520 | [0.049, 0.055] | n/a | SUPPORTED |
| RQ1 | aesthetics / coral / QAT + guard (A2) | Compression-induced change is asymmetric w.r.t. ground truth | +0.0551 | [0.040, 0.071] | 0.008099 | SUPPORTED |
| RQ1 | aesthetics / corn / PTQ INT8 | Compression drift is directional (downward) | -0.0059 | [-0.007, -0.005] | 0.008099 | SUPPORTED |
| RQ1 | aesthetics / corn / PTQ INT8 | Compression pulls predictions toward the majority grade | +0.0046 | [0.004, 0.006] | 0.008099 | PARTIALLY SUPPORTED |
| RQ1 | aesthetics / corn / PTQ INT8 | Compression displaces ordinal predictions (magnitude) | 0.0076 | [0.007, 0.009] | n/a | SUPPORTED |
| RQ1 | aesthetics / corn / PTQ INT8 | Compression-induced change is asymmetric w.r.t. ground truth | -0.0004 | [-0.005, 0.004] | 1 | NOT SUPPORTED |
| RQ1 | aesthetics / corn / QAT INT8 (A0 standard) | Compression drift is directional (downward) | -0.0069 | [-0.009, -0.005] | 0.008099 | SUPPORTED |
| RQ1 | aesthetics / corn / QAT INT8 (A0 standard) | Compression pulls predictions toward the majority grade | +0.0050 | [0.003, 0.007] | 0.008099 | SUPPORTED |
| RQ1 | aesthetics / corn / QAT INT8 (A0 standard) | Compression displaces ordinal predictions (magnitude) | 0.0205 | [0.018, 0.023] | n/a | SUPPORTED |
| RQ1 | aesthetics / corn / QAT INT8 (A0 standard) | Compression-induced change is asymmetric w.r.t. ground truth | +0.0034 | [-0.003, 0.010] | 1 | NOT SUPPORTED |
| RQ1 | aptos / ce / PTQ INT8 | Compression drift is directional (downward) | -0.0038 | [-0.007, -0.000] | 1 | NOT SUPPORTED |
| RQ1 | aptos / ce / PTQ INT8 | Compression pulls predictions toward the majority grade | +0.0038 | [0.000, 0.007] | 1 | INCONCLUSIVE |
| RQ1 | aptos / ce / PTQ INT8 | Compression displaces ordinal predictions (magnitude) | 0.0160 | [0.012, 0.020] | n/a | SUPPORTED |
| RQ1 | aptos / ce / PTQ INT8 | Compression-induced change is asymmetric w.r.t. ground truth | +0.0118 | [0.003, 0.021] | 0.4816 | PARTIALLY SUPPORTED |
| RQ1 | aptos / ce / QAT INT8 (A0 standard) | Compression drift is directional (downward) | -0.0064 | [-0.010, -0.003] | 0.1078 | PARTIALLY SUPPORTED |
| RQ1 | aptos / ce / QAT INT8 (A0 standard) | Compression pulls predictions toward the majority grade | +0.0064 | [0.003, 0.010] | 0.1078 | INCONCLUSIVE |
| RQ1 | aptos / ce / QAT INT8 (A0 standard) | Compression displaces ordinal predictions (magnitude) | 0.0225 | [0.018, 0.027] | n/a | SUPPORTED |
| RQ1 | aptos / ce / QAT INT8 (A0 standard) | Compression-induced change is asymmetric w.r.t. ground truth | +0.0045 | [-0.006, 0.015] | 1 | NOT SUPPORTED |
| RQ1 | aptos / coral / ODG-QAT (A3 full) | Compression drift is directional (downward) | -0.0061 | [-0.012, -0.001] | 0.9569 | PARTIALLY SUPPORTED |
| RQ1 | aptos / coral / ODG-QAT (A3 full) | Compression pulls predictions toward the majority grade | +0.0061 | [0.001, 0.012] | 0.9569 | INCONCLUSIVE |
| RQ1 | aptos / coral / ODG-QAT (A3 full) | Compression displaces ordinal predictions (magnitude) | 0.0416 | [0.037, 0.047] | n/a | SUPPORTED |
| RQ1 | aptos / coral / ODG-QAT (A3 full) | Compression-induced change is asymmetric w.r.t. ground truth | +0.0241 | [0.005, 0.043] | 0.5205 | PARTIALLY SUPPORTED |
| RQ1 | aptos / coral / PTQ INT8 | Compression drift is directional (downward) | -0.0060 | [-0.011, -0.001] | 0.5159 | PARTIALLY SUPPORTED |
| RQ1 | aptos / coral / PTQ INT8 | Compression pulls predictions toward the majority grade | +0.0060 | [0.001, 0.011] | 0.5159 | INCONCLUSIVE |
| RQ1 | aptos / coral / PTQ INT8 | Compression displaces ordinal predictions (magnitude) | 0.0281 | [0.024, 0.033] | n/a | SUPPORTED |
| RQ1 | aptos / coral / PTQ INT8 | Compression-induced change is asymmetric w.r.t. ground truth | +0.0186 | [0.002, 0.035] | 0.9569 | PARTIALLY SUPPORTED |
| RQ1 | aptos / coral / QAT INT8 (A0 standard) | Compression drift is directional (downward) | -0.0118 | [-0.017, -0.007] | 0.008099 | SUPPORTED |
| RQ1 | aptos / coral / QAT INT8 (A0 standard) | Compression pulls predictions toward the majority grade | +0.0118 | [0.007, 0.017] | 0.008099 | INCONCLUSIVE |
| RQ1 | aptos / coral / QAT INT8 (A0 standard) | Compression displaces ordinal predictions (magnitude) | 0.0405 | [0.035, 0.046] | n/a | SUPPORTED |
| RQ1 | aptos / coral / QAT INT8 (A0 standard) | Compression-induced change is asymmetric w.r.t. ground truth | -0.0068 | [-0.024, 0.011] | 1 | NOT SUPPORTED |
| RQ1 | aptos / coral / QAT + distance (A1) | Compression drift is directional (downward) | -0.0122 | [-0.018, -0.007] | 0.008099 | SUPPORTED |
| RQ1 | aptos / coral / QAT + distance (A1) | Compression pulls predictions toward the majority grade | +0.0122 | [0.007, 0.018] | 0.008099 | INCONCLUSIVE |
| RQ1 | aptos / coral / QAT + distance (A1) | Compression displaces ordinal predictions (magnitude) | 0.0431 | [0.038, 0.049] | n/a | SUPPORTED |
| RQ1 | aptos / coral / QAT + distance (A1) | Compression-induced change is asymmetric w.r.t. ground truth | +0.0286 | [0.011, 0.047] | 0.161 | PARTIALLY SUPPORTED |
| RQ1 | aptos / coral / QAT + guard (A2) | Compression drift is directional (downward) | -0.0017 | [-0.007, 0.004] | 1 | NOT SUPPORTED |
| RQ1 | aptos / coral / QAT + guard (A2) | Compression pulls predictions toward the majority grade | +0.0017 | [-0.004, 0.007] | 1 | INCONCLUSIVE |
| RQ1 | aptos / coral / QAT + guard (A2) | Compression displaces ordinal predictions (magnitude) | 0.0394 | [0.034, 0.045] | n/a | SUPPORTED |
| RQ1 | aptos / coral / QAT + guard (A2) | Compression-induced change is asymmetric w.r.t. ground truth | +0.0246 | [0.006, 0.044] | 0.4998 | PARTIALLY SUPPORTED |
| RQ1 | aptos / corn / PTQ INT8 | Compression drift is directional (downward) | -0.0093 | [-0.012, -0.006] | 0.008099 | SUPPORTED |
| RQ1 | aptos / corn / PTQ INT8 | Compression pulls predictions toward the majority grade | +0.0093 | [0.006, 0.012] | 0.008099 | INCONCLUSIVE |
| RQ1 | aptos / corn / PTQ INT8 | Compression displaces ordinal predictions (magnitude) | 0.0150 | [0.012, 0.018] | n/a | SUPPORTED |
| RQ1 | aptos / corn / PTQ INT8 | Compression-induced change is asymmetric w.r.t. ground truth | +0.0036 | [-0.007, 0.015] | 1 | NOT SUPPORTED |
| RQ1 | aptos / corn / QAT INT8 (A0 standard) | Compression drift is directional (downward) | -0.0102 | [-0.014, -0.007] | 0.008099 | SUPPORTED |
| RQ1 | aptos / corn / QAT INT8 (A0 standard) | Compression pulls predictions toward the majority grade | +0.0102 | [0.007, 0.014] | 0.008099 | INCONCLUSIVE |
| RQ1 | aptos / corn / QAT INT8 (A0 standard) | Compression displaces ordinal predictions (magnitude) | 0.0207 | [0.017, 0.025] | n/a | SUPPORTED |
| RQ1 | aptos / corn / QAT INT8 (A0 standard) | Compression-induced change is asymmetric w.r.t. ground truth | +0.0082 | [-0.005, 0.021] | 1 | NOT SUPPORTED |
| RQ1 | adience / ce / PTQ INT8 | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0008 (retention 0.9991) | [-0.003, 0.001] | n/a | SUPPORTED |
| RQ1 | adience / ce / QAT INT8 (A0 standard) | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0007 (retention 0.9992) | [-0.006, 0.008] | n/a | SUPPORTED |
| RQ1 | adience / coral / PTQ INT8 | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0001 (retention 0.9999) | [-0.003, 0.004] | n/a | SUPPORTED |
| RQ1 | adience / coral / QAT INT8 (A0 standard) | Aggregate ordinal performance is preserved under compression | Delta QWK +0.0024 (retention 1.0027) | [-0.000, 0.007] | n/a | SUPPORTED |
| RQ1 | adience / coral / QAT + distance (A1) | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0000 (retention 1.0000) | [-0.004, 0.005] | n/a | SUPPORTED |
| RQ1 | adience / coral / QAT + guard (A2) | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0011 (retention 0.9988) | [-0.004, 0.001] | n/a | SUPPORTED |
| RQ1 | adience / coral / ODG-QAT (A3 full) | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0030 (retention 0.9967) | [-0.006, -0.000] | n/a | SUPPORTED |
| RQ1 | adience / corn / PTQ INT8 | Aggregate ordinal performance is preserved under compression | Delta QWK +0.0006 (retention 1.0007) | [-0.003, 0.003] | n/a | SUPPORTED |
| RQ1 | adience / corn / QAT INT8 (A0 standard) | Aggregate ordinal performance is preserved under compression | Delta QWK +0.0038 (retention 1.0043) | [-0.002, 0.011] | n/a | SUPPORTED |
| RQ1 | aesthetics / ce / PTQ INT8 | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0059 (retention 0.9880) | [-0.013, 0.001] | n/a | INCONCLUSIVE |
| RQ1 | aesthetics / ce / QAT INT8 (A0 standard) | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0076 (retention 0.9848) | [-0.021, 0.005] | n/a | INCONCLUSIVE |
| RQ1 | aesthetics / coral / PTQ INT8 | Aggregate ordinal performance is preserved under compression | Delta QWK +0.0036 (retention 1.0084) | [-0.002, 0.010] | n/a | SUPPORTED |
| RQ1 | aesthetics / coral / QAT INT8 (A0 standard) | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0014 (retention 0.9975) | [-0.010, 0.008] | n/a | INCONCLUSIVE |
| RQ1 | aesthetics / coral / QAT + distance (A1) | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0097 (retention 0.9793) | [-0.019, 0.001] | n/a | INCONCLUSIVE |
| RQ1 | aesthetics / coral / QAT + guard (A2) | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0092 (retention 0.9794) | [-0.020, 0.003] | n/a | INCONCLUSIVE |
| RQ1 | aesthetics / coral / ODG-QAT (A3 full) | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0180 (retention 0.9598) | [-0.028, -0.007] | n/a | INCONCLUSIVE |
| RQ1 | aesthetics / corn / PTQ INT8 | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0049 (retention 0.9902) | [-0.012, 0.002] | n/a | INCONCLUSIVE |
| RQ1 | aesthetics / corn / QAT INT8 (A0 standard) | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0121 (retention 0.9757) | [-0.024, -0.000] | n/a | INCONCLUSIVE |
| RQ1 | aptos / ce / PTQ INT8 | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0106 (retention 0.9879) | [-0.019, -0.002] | n/a | INCONCLUSIVE |
| RQ1 | aptos / ce / QAT INT8 (A0 standard) | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0108 (retention 0.9877) | [-0.022, -0.000] | n/a | INCONCLUSIVE |
| RQ1 | aptos / coral / PTQ INT8 | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0127 (retention 0.9852) | [-0.024, -0.003] | n/a | INCONCLUSIVE |
| RQ1 | aptos / coral / QAT INT8 (A0 standard) | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0064 (retention 0.9926) | [-0.017, 0.003] | n/a | INCONCLUSIVE |
| RQ1 | aptos / coral / QAT + distance (A1) | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0181 (retention 0.9789) | [-0.029, -0.008] | n/a | INCONCLUSIVE |
| RQ1 | aptos / coral / QAT + guard (A2) | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0109 (retention 0.9873) | [-0.021, -0.001] | n/a | INCONCLUSIVE |
| RQ1 | aptos / coral / ODG-QAT (A3 full) | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0100 (retention 0.9883) | [-0.020, -0.001] | n/a | INCONCLUSIVE |
| RQ1 | aptos / corn / PTQ INT8 | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0065 (retention 0.9927) | [-0.015, 0.001] | n/a | INCONCLUSIVE |
| RQ1 | aptos / corn / QAT INT8 (A0 standard) | Aggregate ordinal performance is preserved under compression | Delta QWK -0.0110 (retention 0.9877) | [-0.020, -0.002] | n/a | INCONCLUSIVE |
| RQ1 | all datasets | High aggregate retention coexists with non-trivial ordinal drift (the dissociation) | 9 statistically supported / 22 descriptive of 27 compressed configurations | n/a | n/a | SUPPORTED |
| RQ2 | adience / ce / PTQ INT8 | Samples with a small adjacent-class confidence margin are more vulnerable to compression | logit coef -0.272 (OR 0.762) | [-0.354, -0.189] | 2.224e-08 | SUPPORTED |
| RQ2 | adience / ce / PTQ INT8 | Samples of rarer training grades are more vulnerable | logit coef -0.277 (OR 0.758) | [-0.429, -0.125] | 0.05259 | INCONCLUSIVE |
| RQ2 | adience / ce / QAT INT8 (A0 standard) | Samples with a small adjacent-class confidence margin are more vulnerable to compression | logit coef -0.026 (OR 0.974) | [-0.127, 0.075] | 1 | INCONCLUSIVE |
| RQ2 | adience / ce / QAT INT8 (A0 standard) | Samples of rarer training grades are more vulnerable | logit coef -0.157 (OR 0.854) | [-0.305, -0.010] | 1 | INCONCLUSIVE |
| RQ2 | adience / coral / ODG-QAT (A3 full) | Samples with a small ordinal decision margin are more vulnerable to compression | logit coef -0.735 (OR 0.480) | [-0.829, -0.641] | 1.604e-50 | SUPPORTED |
| RQ2 | adience / coral / ODG-QAT (A3 full) | Samples of rarer training grades are more vulnerable | logit coef -0.357 (OR 0.700) | [-0.534, -0.180] | 0.01211 | SUPPORTED |
| RQ2 | adience / coral / PTQ INT8 | Samples with a small ordinal decision margin are more vulnerable to compression | logit coef -1.270 (OR 0.281) | [-1.362, -1.178] | 1.583e-159 | SUPPORTED |
| RQ2 | adience / coral / PTQ INT8 | Samples of rarer training grades are more vulnerable | logit coef -0.039 (OR 0.961) | [-0.177, 0.098] | 1 | INCONCLUSIVE |
| RQ2 | adience / coral / QAT INT8 (A0 standard) | Samples with a small ordinal decision margin are more vulnerable to compression | logit coef -0.771 (OR 0.462) | [-0.874, -0.669] | 1.284e-46 | SUPPORTED |
| RQ2 | adience / coral / QAT INT8 (A0 standard) | Samples of rarer training grades are more vulnerable | logit coef -0.295 (OR 0.744) | [-0.467, -0.123] | 0.1105 | INCONCLUSIVE |
| RQ2 | adience / corn / PTQ INT8 | Samples with a small ordinal decision margin are more vulnerable to compression | logit coef -0.235 (OR 0.790) | [-0.348, -0.123] | 0.006615 | SUPPORTED |
| RQ2 | adience / corn / PTQ INT8 | Samples of rarer training grades are more vulnerable | logit coef -0.107 (OR 0.898) | [-0.237, 0.023] | 1 | INCONCLUSIVE |
| RQ2 | adience / corn / QAT INT8 (A0 standard) | Samples with a small ordinal decision margin are more vulnerable to compression | logit coef +0.046 (OR 1.047) | [-0.063, 0.154] | 1 | INCONCLUSIVE |
| RQ2 | adience / corn / QAT INT8 (A0 standard) | Samples of rarer training grades are more vulnerable | logit coef -0.077 (OR 0.926) | [-0.171, 0.018] | 1 | INCONCLUSIVE |
| RQ2 | aesthetics / ce / PTQ INT8 | Samples with a small adjacent-class confidence margin are more vulnerable to compression | logit coef -0.377 (OR 0.686) | [-0.575, -0.178] | 0.03166 | SUPPORTED |
| RQ2 | aesthetics / ce / PTQ INT8 | Samples of rarer training grades are more vulnerable | logit coef -0.766 (OR 0.465) | [-1.039, -0.494] | 6.497e-06 | SUPPORTED |
| RQ2 | aesthetics / ce / QAT INT8 (A0 standard) | Samples with a small adjacent-class confidence margin are more vulnerable to compression | logit coef +0.014 (OR 1.014) | [-0.145, 0.173] | 1 | INCONCLUSIVE |
| RQ2 | aesthetics / ce / QAT INT8 (A0 standard) | Samples of rarer training grades are more vulnerable | logit coef -0.357 (OR 0.699) | [-0.560, -0.155] | 0.07866 | INCONCLUSIVE |
| RQ2 | aesthetics / coral / ODG-QAT (A3 full) | Samples with a small ordinal decision margin are more vulnerable to compression | logit coef -0.568 (OR 0.566) | [-0.630, -0.507] | 8.582e-71 | SUPPORTED |
| RQ2 | aesthetics / coral / ODG-QAT (A3 full) | Samples of rarer training grades are more vulnerable | logit coef +0.211 (OR 1.235) | [-0.004, 0.426] | 1 | INCONCLUSIVE |
| RQ2 | aesthetics / coral / PTQ INT8 | Samples with a small ordinal decision margin are more vulnerable to compression | logit coef -1.329 (OR 0.265) | [-1.465, -1.194] | 1.499e-79 | SUPPORTED |
| RQ2 | aesthetics / coral / PTQ INT8 | Samples of rarer training grades are more vulnerable | logit coef +0.003 (OR 1.003) | [-0.329, 0.335] | 1 | INCONCLUSIVE |
| RQ2 | aesthetics / coral / QAT INT8 (A0 standard) | Samples with a small ordinal decision margin are more vulnerable to compression | logit coef -0.620 (OR 0.538) | [-0.684, -0.555] | 7.495e-77 | SUPPORTED |
| RQ2 | aesthetics / coral / QAT INT8 (A0 standard) | Samples of rarer training grades are more vulnerable | logit coef -0.032 (OR 0.968) | [-0.215, 0.150] | 1 | INCONCLUSIVE |
| RQ2 | aesthetics / corn / PTQ INT8 | Samples with a small ordinal decision margin are more vulnerable to compression | logit coef -0.400 (OR 0.671) | [-0.619, -0.180] | 0.05294 | INCONCLUSIVE |
| RQ2 | aesthetics / corn / PTQ INT8 | Samples of rarer training grades are more vulnerable | logit coef -0.574 (OR 0.563) | [-0.808, -0.340] | 0.0002686 | SUPPORTED |
| RQ2 | aesthetics / corn / QAT INT8 (A0 standard) | Samples with a small ordinal decision margin are more vulnerable to compression | logit coef +0.124 (OR 1.132) | [-0.090, 0.338] | 1 | INCONCLUSIVE |
| RQ2 | aesthetics / corn / QAT INT8 (A0 standard) | Samples of rarer training grades are more vulnerable | logit coef -0.441 (OR 0.643) | [-0.615, -0.267] | 0.0001301 | SUPPORTED |
| RQ2 | aptos / ce / PTQ INT8 | Samples with a small adjacent-class confidence margin are more vulnerable to compression | logit coef -0.064 (OR 0.938) | [-0.287, 0.159] | 1 | INCONCLUSIVE |
| RQ2 | aptos / ce / PTQ INT8 | Samples of rarer training grades are more vulnerable | logit coef +0.145 (OR 1.156) | [-0.252, 0.542] | 1 | INCONCLUSIVE |
| RQ2 | aptos / ce / QAT INT8 (A0 standard) | Samples with a small adjacent-class confidence margin are more vulnerable to compression | logit coef -0.073 (OR 0.929) | [-0.262, 0.115] | 1 | INCONCLUSIVE |
| RQ2 | aptos / ce / QAT INT8 (A0 standard) | Samples of rarer training grades are more vulnerable | logit coef +0.111 (OR 1.117) | [-0.182, 0.404] | 1 | INCONCLUSIVE |
| RQ2 | aptos / coral / ODG-QAT (A3 full) | Samples with a small ordinal decision margin are more vulnerable to compression | logit coef -0.672 (OR 0.511) | [-0.948, -0.397] | 0.0003049 | SUPPORTED |
| RQ2 | aptos / coral / ODG-QAT (A3 full) | Samples of rarer training grades are more vulnerable | logit coef -0.126 (OR 0.882) | [-0.329, 0.077] | 1 | INCONCLUSIVE |
| RQ2 | aptos / coral / PTQ INT8 | Samples with a small ordinal decision margin are more vulnerable to compression | logit coef -0.788 (OR 0.455) | [-1.084, -0.492] | 3.336e-05 | SUPPORTED |
| RQ2 | aptos / coral / PTQ INT8 | Samples of rarer training grades are more vulnerable | logit coef -0.208 (OR 0.812) | [-0.460, 0.043] | 1 | INCONCLUSIVE |
| RQ2 | aptos / coral / QAT INT8 (A0 standard) | Samples with a small ordinal decision margin are more vulnerable to compression | logit coef -0.591 (OR 0.554) | [-0.905, -0.277] | 0.03417 | SUPPORTED |
| RQ2 | aptos / coral / QAT INT8 (A0 standard) | Samples of rarer training grades are more vulnerable | logit coef -0.393 (OR 0.675) | [-0.626, -0.160] | 0.1383 | INCONCLUSIVE |
| RQ2 | aptos / corn / PTQ INT8 | Samples with a small ordinal decision margin are more vulnerable to compression | logit coef -0.011 (OR 0.989) | [-0.320, 0.298] | 1 | INCONCLUSIVE |
| RQ2 | aptos / corn / PTQ INT8 | Samples of rarer training grades are more vulnerable | logit coef -0.089 (OR 0.915) | [-0.447, 0.269] | 1 | INCONCLUSIVE |
| RQ2 | aptos / corn / QAT INT8 (A0 standard) | Samples with a small ordinal decision margin are more vulnerable to compression | logit coef +0.373 (OR 1.452) | [0.042, 0.705] | 1 | INCONCLUSIVE |
| RQ2 | aptos / corn / QAT INT8 (A0 standard) | Samples of rarer training grades are more vulnerable | logit coef -0.129 (OR 0.879) | [-0.437, 0.178] | 1 | INCONCLUSIVE |
| RQ3 | adience / coral | ODG-QAT reduces harmful ordinal drift versus standard QAT | -0.0254 absolute reduction | [0.012, 0.042] | 0 | NOT SUPPORTED |
| RQ3 | adience / coral | ODG-QAT preserves predictive performance (non-inferiority) | QWK diff -0.0054 | [-0.010, -0.002] | n/a | NON_INFERIOR |
| RQ3 | aesthetics / coral | ODG-QAT reduces harmful ordinal drift versus standard QAT | -0.0477 absolute reduction | [0.040, 0.056] | 0 | NOT SUPPORTED |
| RQ3 | aesthetics / coral | ODG-QAT preserves predictive performance (non-inferiority) | QWK diff -0.0166 | [-0.027, -0.007] | n/a | INCONCLUSIVE |
| RQ3 | aptos / coral | ODG-QAT reduces harmful ordinal drift versus standard QAT | -0.0177 absolute reduction | [0.003, 0.032] | 0.0558 | NOT SUPPORTED |
| RQ3 | aptos / coral | ODG-QAT preserves predictive performance (non-inferiority) | QWK diff -0.0037 | [-0.015, 0.008] | n/a | INCONCLUSIVE |
| RQ3 | all datasets | ODG-QAT retains the deployment benefit of INT8 | size parity in 3/3 cells | n/a | n/a | SUPPORTED |

### 12b. Cross-domain synthesis

How far each finding may be generalised. A result supported on some but not all domains is domain-dependent, and the paper must say so.

| RQ | quantity | n_supported | n_domains | same_direction | synthesis | allowed_wording |
| --- | --- | --- | --- | --- | --- | --- |
| RQ1 | SDI | 1 | 3 | False | DOMAIN-DEPENDENT DIRECTION | 'the direction of this effect differed across domains, so it is domain-dependent rather than universal' |
| RQ1 | O-CIE | 3 | 3 | True | CONSISTENT CROSS-DOMAIN | 'compression displaced ordinal predictions measurably on all 3 ordinal domains studied' |
| RQ1 | harmful-beneficial | 0 | 3 | True | NOT SUPPORTED | 'no domain provided support for: compression harmed more samples than it helped' |
| RQ1 | Delta QWK | 2 | 3 | False | DOMAIN-DEPENDENT DIRECTION | 'the direction of this effect differed across domains, so it is domain-dependent rather than universal' |
| RQ2 | margin_z | 3 | 3 | True | CONSISTENT CROSS-DOMAIN | 'a smaller decision margin was associated with more harmful drift on all 3 ordinal domains studied' |
| RQ3 | harmful drift reduction | 0 | 3 | True | NOT SUPPORTED | 'no domain provided support for: ODG-QAT reduced harmful ordinal drift' |

## 13. Limitations revealed by these results

* RQ1 / SDI: supported on 1 of 3 domains (DOMAIN-DEPENDENT DIRECTION), so it must be reported as domain-dependent rather than as a general property.
* RQ1 / Delta QWK: supported on 2 of 3 domains (DOMAIN-DEPENDENT DIRECTION), so it must be reported as domain-dependent rather than as a general property.
* The decision-margin association did not survive its controls in 4 of 21 fitted cells; there it is reported as a partially confounded association.
* On at least one dataset the training-majority grade lies at an end of the ordinal scale, where MAI is algebraically equal to -SDI; majority attraction cannot be claimed as independent evidence there.
* The mitigation did not meet the pre-specified success criteria on any domain in this run; RQ3 is reported accordingly.
* Compression severity was not varied (pruning stress test disabled), so the results speak to INT8 quantization only.
* A single backbone (resnet18) was used; architecture sensitivity is untested.
* APTOS has no patient identifiers. Duplicate images are kept in one split, but the two eyes of a patient may still fall in different splits.
* The vulnerability analysis is observational: margin and class frequency are correlated, so the coefficients are adjusted associations, not causal effects.

---

_All values in this report were computed by the notebook that produced it. The machine-readable versions are in `reports/final_summary.json` and `reports/claim_map.csv`._