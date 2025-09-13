"""
Plotting utilities for the IoT IDS benchmark.

This module will include functions to create ROC/PR curves, radar charts
illustrating latency–throughput–accuracy trade‑offs, coverage heatmaps of
the taxonomy and other visualisations.  Matplotlib and seaborn are the
preferred backends due to their wide adoption and compatibility with
headless environments.

TODO: implement plotting functions.  For now, the module contains simple
placeholders.
"""
import matplotlib.pyplot as plt
import pandas as pd
from typing import Dict, Iterable


def plot_roc_curve(y_true: Iterable[int], y_score: Iterable[float], ax: plt.Axes) -> None:
    from sklearn.metrics import roc_curve, auc
    fpr, tpr, _ = roc_curve(y_true, y_score)
    roc_auc = auc(fpr, tpr)
    ax.plot(fpr, tpr, label=f"ROC (AUC = {roc_auc:.2f})")
    ax.plot([0, 1], [0, 1], linestyle="--", color="grey", linewidth=1)
    ax.set_xlabel("False Positive Rate")
    ax.set_ylabel("True Positive Rate")
    ax.set_title("Receiver Operating Characteristic")
    ax.legend(loc="lower right")