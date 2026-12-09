"""Exercise 1 (Topic 1 & 5): Fixing Data Leakage & Stratified Splitting.

Complete the two TODO functions, then run:
    python exercises/ex01_split_and_leakage.py
"""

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

COURSE_ROOT = Path(__file__).resolve().parent.parent
if str(COURSE_ROOT / "src") not in sys.path:
    sys.path.insert(0, str(COURSE_ROOT / "src"))


def make_pure_noise_data(n_rows: int = 240, n_cols: int = 60, seed: int = 7):
    """Return imbalanced coin-flip noise data (positive rate ~20%)."""
    rng = np.random.default_rng(seed)
    X = rng.normal(0.0, 1.0, size=(n_rows, n_cols))
    y = (rng.random(n_rows) < 0.20).astype(int)
    return X, y


def honest_pipeline_test_accuracy(X: np.ndarray, y: np.ndarray, k_best: int = 10) -> float:
    """TODO: Split X, y cleanly (stratify=y, test_size=0.3, random_state=42),
    build a Pipeline([StandardScaler, SelectKBest(..., k=k_best), LogisticRegression]),
    fit ONLY on X_train, y_train, and return test accuracy_score.
    """
    # TODO: Replace NotImplementedError with your leakage-safe implementation
    raise NotImplementedError("Complete honest_pipeline_test_accuracy")


def honest_stratified_cv_auc(X: np.ndarray, y: np.ndarray, k_best: int = 10, n_splits: int = 5) -> float:
    """TODO: Build the same leakage-safe Pipeline and evaluate mean roc_auc
    across StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=42).
    """
    # TODO: Replace NotImplementedError with your CV implementation
    raise NotImplementedError("Complete honest_stratified_cv_auc")


if __name__ == "__main__":
    X_noise, y_noise = make_pure_noise_data()
    try:
        acc = honest_pipeline_test_accuracy(X_noise, y_noise)
        cv_auc = honest_stratified_cv_auc(X_noise, y_noise)
    except NotImplementedError as exc:
        print(f"[INCOMPLETE] {exc}")
        raise SystemExit(1)

    print(f"Honest Test Accuracy (noise): {acc:.3f}")
    print(f"Honest 5-Fold ROC-AUC (noise): {cv_auc:.3f} (expected near 0.50!)")
    assert 0.35 <= cv_auc <= 0.65, "Wait — pure noise AUC should stay near random (0.50)!"
    print("[PASS] Exercise 1 checks passed!")
