"""
Dataset loaders and preprocessing utilities.

This module provides functions to load processed datasets in the common schema
and perform basic preprocessing tasks such as feature scaling and label
encoding.  Datasets are assumed to be stored in Parquet format under
`data/processed/`.
"""
from pathlib import Path
from typing import Dict, Tuple

import pandas as pd
from sklearn.preprocessing import StandardScaler, LabelEncoder


def load_dataset(name: str, version: str = "latest", data_dir: Path = Path("data/processed")) -> pd.DataFrame:
    """Load a processed dataset by name and version.

    Args:
        name: Dataset identifier (e.g. "cicids2017").
        version: Version string; if "latest", the most recent file matching
            the dataset name is used.
        data_dir: Directory containing processed Parquet files.
    Returns:
        Dataframe with the dataset loaded.
    """
    pattern = f"{name}_{version}.parquet" if version != "latest" else f"{name}_*.parquet"
    files = list(data_dir.glob(pattern))
    if not files:
        raise FileNotFoundError(f"No processed dataset files found for pattern {pattern}")
    # Pick the first match for now
    path = files[0]
    return pd.read_parquet(path)


def preprocess_features(df: pd.DataFrame, label_col: str = "label") -> Tuple[pd.DataFrame, pd.Series, Dict[str, any]]:
    """Preprocess features and labels for model training.

    Numeric features are standardised; categorical features are one‑hot
    encoded.  The label column is encoded as integers.

    Returns:
        X: dataframe of numeric features
        y: series of integer labels
        meta: dictionary containing encoders used (for inference)
    """
    df = df.copy()
    y = df.pop(label_col)
    # Identify numeric and categorical columns
    numeric_cols = df.select_dtypes(include=["number"]).columns
    cat_cols = df.select_dtypes(include=["object", "category"]).columns
    X_numeric = df[numeric_cols].fillna(0.0)
    scaler = StandardScaler()
    X_numeric_scaled = pd.DataFrame(scaler.fit_transform(X_numeric), columns=numeric_cols)
    # One‑hot encode categorical features
    X_cat = pd.get_dummies(df[cat_cols].fillna("missing"), drop_first=False)
    X = pd.concat([X_numeric_scaled, X_cat], axis=1)
    label_enc = LabelEncoder()
    y_encoded = pd.Series(label_enc.fit_transform(y), name=label_col)
    meta = {"scaler": scaler, "label_encoder": label_enc, "categorical_columns": list(X_cat.columns)}
    return X, y_encoded, meta