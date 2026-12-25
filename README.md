# ORDINAL-CIE

Code and stored predictions for the paper **"ORDINAL-CIE: Distance and Direction-Aware Measurement of
Compression Disparate Impact in Ordinal Classifiers"** (Stanley Nathanael Wijaya and Samuel Philip,
Bina Nusantara University), accepted at ICIMPACT 2027.

The study compares each INT8 ResNet-18 with its own full-precision parent, image by image. It asks
how far predictions move on an ordered scale, in which direction, and whether they get worse.

## Main results

- In 22 of 27 compressed configurations, at least 98% of the QWK was kept although predictions moved
  by more than the practical threshold (mean O-CIE above 0.005).
- 10 configurations were non-inferior to the full-precision model, 17 were inconclusive, none was inferior.
- The direction of the shift depends on the dataset and the prediction head.
- With the CORAL head, images near a decision threshold were the most vulnerable. A training objective
  built on that signal (ODG-QAT) increased harmful drift in all three domains.

## Repository

| Path | Content |
|---|---|
| `notebooks/final_notebook_v2.ipynb` | The full experiment, for Google Colab |
| `notebooks/final_notebook_v2_run.ipynb` | The same notebook with its outputs. "Run all" was pressed again after the run had finished, so its last cells show the message that the test set is locked. The results were saved before that and are not affected. |
| `ORDINAL_CIE_FINAL_results/` | Validation and test predictions, splits, configurations, metrics and statistics |
| `ORDINAL_CIE_FINAL_results/camera_ready.py` | Computes the paper statistics from the stored predictions |
| `ORDINAL_CIE_FINAL_results/camera_ready/` | Output of that script, one CSV file per table or figure |
| `analysis/make_paper_assets.py` | Draws the figures and builds the table rows from these CSV files |
| `requirements.txt` | Python packages needed to reproduce the paper numbers |
| `REFERENCES.md` | The 28 references of the paper with links to each work |

Model weights, training-set predictions and the original label files are not included. The file
`manifests/artifact_manifest.csv` lists every file of the original run, so it also names those.

## Reproduce the paper numbers

No GPU or image data is needed. This takes a few minutes on a laptop.

```bash
pip install -r requirements.txt
python ORDINAL_CIE_FINAL_results/camera_ready.py ORDINAL_CIE_FINAL_results
python analysis/make_paper_assets.py
```

The first command recomputes every statistic from the predictions and reports the largest difference
from the values stored by the notebook. The second writes the figures and the table rows to `figures/`.

Tested with Python 3.12 on Windows: all nine CSV files matched the Colab results. The SHA-256 hash of
`camera_ready.py` is stored in `ORDINAL_CIE_FINAL_results/configs/final_protocol.json`, which was
frozen before the test set was opened.

## Repeat the training

1. Accept the rules of the Kaggle competition `aptos2019-blindness-detection`.
2. Open `notebooks/final_notebook_v2.ipynb` in Google Colab and select a T4 GPU.
3. Add the Colab secret `KAGGLE_API_TOKEN` and allow notebook access. Never paste the token into a cell.
4. Keep about 10 GB free in Google Drive and choose *Run all*. If Colab disconnects, choose *Run all* again.

The full run takes about 8 to 13 hours. Seeds are 42, 1337 and 2026. Retrained weights can differ
slightly between GPUs, so small differences from the stored predictions are expected.

## Data

Images and label files are not included. The splits in `ORDINAL_CIE_FINAL_results/splits/` list image
identifiers only. Obtain the data from the original sources and follow their terms.

| Dataset | Used | Split | Note |
|---|---|---|---|
| Adience | 17,516 faces | by Flickr account | No person appears in two splits. |
| Aesthetics (Schifanella et al., 2015) | 12,779 of 15,686 photos | by photographer | Downloaded again from Flickr and checked against the photo ID. The others are deleted or no longer public. |
| APTOS 2019 | all 3,662 labeled images | by duplicate group | No patient identifiers are available, so two eyes of one patient may be in different splits. |

**Data correction.** A preliminary run used an incomplete APTOS copy (2,930 images) and 2,594 Aesthetics
files that were one identical Flickr placeholder. Both datasets were rebuilt and all their models
retrained with the same training settings and decision rules. The Adience models were not affected and
are reused. This repository contains only the corrected results.
