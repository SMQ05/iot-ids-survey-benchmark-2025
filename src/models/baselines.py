"""
Baseline models for the IoT IDS benchmark.

This module defines simple wrapper classes around scikit‑learn classifiers and
unsupervised detectors.  Each model exposes `fit`, `predict` and
`predict_proba` methods for consistency.  The baseline set can be extended
with deep learning models in separate modules (e.g. using PyTorch or
TensorFlow).
"""
from dataclasses import dataclass
from typing import Any, Dict

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import IsolationForest


@dataclass
class BaseModel:
    model: Any

    def fit(self, X: np.ndarray, y: np.ndarray) -> None:
        self.model.fit(X, y)

    def predict(self, X: np.ndarray) -> np.ndarray:
        if hasattr(self.model, "predict"):
            return self.model.predict(X)
        raise NotImplementedError

    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        if hasattr(self.model, "predict_proba"):
            return self.model.predict_proba(X)
        elif hasattr(self.model, "decision_function"):
            # Map decision scores to [0,1] range using a logistic function
            scores = self.model.decision_function(X)
            # Ensure shape (n_samples, 2)
            probs = 1 / (1 + np.exp(-scores))
            return np.vstack([1 - probs, probs]).T
        else:
            raise NotImplementedError


def make_logistic_regression(**kwargs) -> BaseModel:
    return BaseModel(LogisticRegression(max_iter=1000, **kwargs))


def make_random_forest(**kwargs) -> BaseModel:
    return BaseModel(RandomForestClassifier(n_estimators=100, **kwargs))


def make_svm(**kwargs) -> BaseModel:
    return BaseModel(SVC(probability=True, **kwargs))


def make_knn(**kwargs) -> BaseModel:
    return BaseModel(KNeighborsClassifier(**kwargs))


def make_isolation_forest(**kwargs) -> BaseModel:
    # Unsupervised anomaly detector; treat negative scores as anomalies
    return BaseModel(IsolationForest(contamination="auto", **kwargs))