import numpy as np
from src.eval.metrics import compute_roc_auc, compute_pr_auc, compute_f1_scores, compute_mcc


def test_binary_metrics():
    # Simple binary classification example
    y_true = [0, 0, 1, 1]
    y_scores = [0.1, 0.4, 0.35, 0.8]
    y_pred = [0, 0, 0, 1]
    roc = compute_roc_auc(y_true, y_scores)
    pr = compute_pr_auc(y_true, y_scores)
    f1_macro, f1_minority = compute_f1_scores(y_true, y_pred)
    mcc = compute_mcc(y_true, y_pred)
    assert 0.0 <= roc <= 1.0
    assert 0.0 <= pr <= 1.0
    assert 0.0 <= f1_macro <= 1.0
    assert 0.0 <= f1_minority <= 1.0
    assert -1.0 <= mcc <= 1.0