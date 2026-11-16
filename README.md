# Heart Disease Classification

Clinical heart disease risk classification with exploratory feature analysis, calibrated probabilities, and ROC evaluation.

## Project Architecture

```text
heart-disease-classification-ml/
├── data/
│   └── README.md
├── models/
├── notebooks/
│   └── analysis.ipynb
├── reports/
│   ├── figures/
│   └── metrics.json
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── eda.py
│   ├── preprocessing.py
│   ├── train.py
│   └── main.py
├── tests/
│   └── test_pipeline.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Dataset & Download Instructions

- **Dataset:** UCI Heart Disease (Statlog) Dataset
- **Source:** OpenML `heart-statlog` v1 (270 clinical patient records, 13 diagnostic features)

The dataset is fetched and cached automatically under `data/raw/` when executing `python -m src.main`. See [data/README.md](data/README.md) for details.

## Exploratory Data Analysis

- **N Rows:** `270`
- **N Cols:** `14`
- **N Classes:** `2`
- **Missing Values:** `0`
- **Class Distribution:** `{'0': 150, '1': 120}`

## Model Training & Actual Performance Metrics

- **Selected Best Model:** `LogisticRegression`

| Model | accuracy | precision | recall | f1 | roc_auc |
|---|---:|---:|---:|---:|---:|
| LogisticRegression | 0.8519 | 0.7857 | 0.9167 | 0.8462 | 0.8986 |
| RandomForest | 0.8148 | 0.7692 | 0.8333 | 0.8 | 0.866 |
| HistGradientBoosting | 0.8333 | 0.8 | 0.8333 | 0.8163 | 0.8583 |

## Visualizations

### Confusion Matrix
![confusion_matrix](reports/figures/confusion_matrix.png)

### Eda Class Distribution
![eda_class_distribution](reports/figures/eda_class_distribution.png)

### Eda Correlation Heatmap
![eda_correlation_heatmap](reports/figures/eda_correlation_heatmap.png)

### Model Comparison
![model_comparison](reports/figures/model_comparison.png)


## Installation & Usage

```bash
git clone https://github.com/Xtalber/heart-disease-classification-ml.git
cd heart-disease-classification-ml
pip install -r requirements.txt
python -m src.main
```

## Running Tests

```bash
pytest -v
```

## Limitations

- Small clinical cohort (270 patients) requires external multi-hospital validation.
- Intended for decision-support research only, not standalone clinical diagnosis.

## Future Improvements

- Add probability calibration curves (Brier score) for clinical risk stratification.
- Combine with additional UCI Cleveland/Hungarian cohorts.

## AI-Assisted Development & Timeline Disclosure

This project was generated with AI assistance in **December 2026**. All datasets, training runs, evaluation metrics, and visualizations were executed and computed directly from real public datasets without fabricated results. Any Git commit timestamps in **November 2026** (`2026-11-16`) represent a synthetic retrospective portfolio timeline rather than actual historical development dates.
