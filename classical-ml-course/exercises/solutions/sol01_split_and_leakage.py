"""Reference Solution for Exercise 1: Anti-Leakage Pipeline & Stratified CV."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

COURSE_ROOT = Path(__file__).resolve().parent.parent.parent
if str(COURSE_ROOT / "src") not in sys.path:
    sys.path.insert(0, str(COURSE_ROOT / "src"))


def make_pure_noise_data(n_rows: int = 240, n_cols: int = 60, seed: int = 7):
    rng = np.random.default_rng(seed)
    X = rng.normal(0.0, 1.0, size=(n_rows, n_cols))
    y = (rng.random(n_rows) < 0.20).astype(int)
    return X, y


def _build_pipe(k_best: int = 10) -> Pipeline:
    return Pipeline(
        [
            ("scaler", StandardScaler()),
            ("select", SelectKBest(f_classif, k=k_best)),
            ("clf", LogisticRegression(max_iter=1000, random_state=42)),
        ]
    )


def honest_pipeline_test_accuracy(X: np.ndarray, y: np.ndarray, k_best: int = 10) -> float:
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, stratify=y, random_state=42
    )
    pipe = _build_pipe(k_best=k_best)
    pipe.fit(X_train, y_train)
    return float(accuracy_score(y_test, pipe.predict(X_test)))


def honest_stratified_cv_auc(X: np.ndarray, y: np.ndarray, k_best: int = 10, n_splits: int = 5) -> float:
    cv = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=42)
    scores = cross_val_score(_build_pipe(k_best=k_best), X, y, cv=cv, scoring="roc_auc")
    return float(np.mean(scores))


if __name__ == "__main__":
    X_noise, y_noise = make_pure_noise_data()
    acc = honest_pipeline_test_accuracy(X_noise, y_noise)
    auc = honest_stratified_cv_auc(X_noise, y_noise)
    print(f"Honest Test Accuracy (noise): {acc:.3f}")
    print(f"Honest 5-Fold ROC-AUC (noise): {auc:.3f}")
    assert 0.35 <= auc <= 0.65
    print("[PASS] Solution 1 verified!")
