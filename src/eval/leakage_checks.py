"""
Leakage and duplication detection utilities.

Common issues in intrusion detection datasets include duplicated flows,
overlapping records between training and test splits and label leakage via
timestamp ordering.  This module provides functions to inspect datasets and
issue warnings when potential leakage is detected.

Note: these functions are placeholders and need to be extended for
real-world datasets.
"""
from typing import Optional, Sequence

import pandas as pd


def detect_duplicates(df: pd.DataFrame, subset: Optional[Sequence[str]] = None) -> pd.DataFrame:
    """Return rows that appear more than once in the dataframe.

    Args:
        df: Dataframe to analyse.
        subset: Optional list of columns to consider for detecting duplicates.
    Returns:
        A dataframe containing duplicated rows.
    """
    if subset is None:
        dup_mask = df.duplicated(keep=False)
    else:
        dup_mask = df.duplicated(subset=subset, keep=False)
    return df[dup_mask].copy()


def detect_train_test_leakage(train: pd.DataFrame, test: pd.DataFrame, subset: Optional[Sequence[str]] = None) -> pd.DataFrame:
    """Identify records that appear in both training and testing sets.

    Args:
        train: Training dataset.
        test: Testing dataset.
        subset: Optional list of columns to consider when comparing rows.
    Returns:
        A dataframe of overlapping rows (empty if none).
    """
    if subset is None:
        common = train.merge(test, how="inner")
    else:
        common = train.merge(test, on=subset, how="inner")
    return common