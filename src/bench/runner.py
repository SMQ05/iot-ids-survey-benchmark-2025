"""
Benchmark runner for IoT IDS models.

This module defines a `BenchmarkRunner` class that orchestrates loading
datasets, preprocessing, model training and evaluation.  It produces metric
dictionaries that can be saved to JSON for later analysis.  For more
complex experiments (e.g. time‑aware splits, cross‑dataset transfer),
specialised runners can subclass this class.
"""
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List, Optional

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
import time

from ..data.loaders import load_dataset, preprocess_features
from ..models.baselines import BaseModel
from ..eval.metrics import compute_roc_auc, compute_pr_auc, compute_f1_scores, compute_mcc


@dataclass
class BenchmarkResult:
    dataset: str
    model: str
    roc_auc: float
    pr_auc: float
    f1_macro: float
    f1_minority: float
    mcc: float
    latency_ms: float


class BenchmarkRunner:
    def __init__(self, results_dir: Path = Path("results/metrics")) -> None:
        self.results_dir = results_dir
        self.results_dir.mkdir(parents=True, exist_ok=True)

    def run_single(self, dataset_name: str, model_name: str, model_factory: Callable[..., BaseModel], test_size: float = 0.3, random_state: int = 42) -> BenchmarkResult:
        """Run a benchmark on a single dataset with a single model.

        Args:
            dataset_name: Identifier of the processed dataset.
            model_name: Human‑readable name of the model.
            model_factory: Function returning a BaseModel instance.
            test_size: Fraction of data to hold out for testing.
            random_state: Seed for the train/test split.
        Returns:
            BenchmarkResult containing computed metrics and latency.
        """
        # Load and preprocess data
        df = load_dataset(dataset_name)
        X, y, _meta = preprocess_features(df)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=random_state, stratify=y)
        # Instantiate model
        model = model_factory()
        # Train
        start = time.perf_counter()
        model.fit(X_train.values, y_train.values)
        train_time = (time.perf_counter() - start) * 1000  # ms
        # Predict
        start = time.perf_counter()
        y_pred = model.predict(X_test.values)
        if hasattr(model, "predict_proba"):
            proba = model.predict_proba(X_test.values)[:, 1]
        else:
            proba = None
        pred_time = (time.perf_counter() - start) * 1000  # ms
        latency = pred_time / len(X_test) if len(X_test) > 0 else 0.0
        # Metrics
        roc_auc = compute_roc_auc(y_test, proba) if proba is not None else float('nan')
        pr_auc = compute_pr_auc(y_test, proba) if proba is not None else float('nan')
        f1_macro, f1_minority = compute_f1_scores(y_test, y_pred)
        mcc = compute_mcc(y_test, y_pred)
        # Save result
        result = BenchmarkResult(
            dataset=dataset_name,
            model=model_name,
            roc_auc=roc_auc,
            pr_auc=pr_auc,
            f1_macro=f1_macro,
            f1_minority=f1_minority,
            mcc=mcc,
            latency_ms=latency,
        )
        return result


    def save_result(self, result: BenchmarkResult) -> None:
        """Save a benchmark result to a JSON file in `results/metrics/`."""
        import json
        out_path = self.results_dir / f"{result.dataset}_{result.model}.json"
        with out_path.open("w") as f:
            json.dump(result.__dict__, f, indent=2)