"""
Evaluation metrics for the IoT IDS benchmark.

This module provides functions to compute common classification metrics such as
ROC‑AUC, PR‑AUC, F1 scores and Matthews correlation coefficient (MCC).
Implementations wrap scikit‑learn functions to ensure reproducibility and
provide consistent interfaces.
"""
from typing import Iterable, Optional, Tuple

import numpy as np
from sklearn.metrics import (
    roc_auc_score,
    average_precision_score,
    f1_score,
    matthews_corrcoef,
)


def compute_roc_auc(y_true: Iterable[int], y_prob: Iterable[float]) -> float:
    """Compute the ROC‑AUC score given true labels and predicted probabilities."""
    return roc_auc_score(y_true, y_prob)


def compute_pr_auc(y_true: Iterable[int], y_prob: Iterable[float]) -> float:
    """Compute the area under the precision‑recall curve."""
    return average_precision_score(y_true, y_prob)


def compute_f1_scores(y_true: Iterable[int], y_pred: Iterable[int]) -> Tuple[float, float]:
    """Compute F1 scores (macro and for minority class).

    Returns `(f1_macro, f1_minority)`.
    """
    f1_macro = f1_score(y_true, y_pred, average="macro")
    # Minority class is assumed to be the positive class (label 1)
    f1_minority = f1_score(y_true, y_pred, pos_label=1)
    return f1_macro, f1_minority


def compute_mcc(y_true: Iterable[int], y_pred: Iterable[int]) -> float:
    """Compute the Matthews correlation coefficient (MCC)."""
    return matthews_corrcoef(y_true, y_pred)