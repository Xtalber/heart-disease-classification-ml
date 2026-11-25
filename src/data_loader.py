"""Data loader for Heart Disease Classification (UCI Heart Statlog)."""
from pathlib import Path
import pandas as pd
from sklearn.datasets import fetch_openml


def load_data(data_dir: Path | None = None) -> tuple[pd.DataFrame, str]:
    ds = fetch_openml(name="heart-statlog", version=1, as_frame=True, parser="auto")
    df = ds.frame.copy()
    target_col = ds.target.name if ds.target is not None else df.columns[-1]
    df[target_col] = df[target_col].astype(str).str.lower().map(
        lambda v: 1 if v in {"present", "1", "true"} else 0
    )
    return df, target_col
