"""Evaluation metrics, business cost calculators, and readable ASCII plots."""

from __future__ import annotations

from typing import Dict, Iterable, List, Optional, Sequence

import numpy as np
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    confusion_matrix,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    precision_score,
    r2_score,
    roc_auc_score,
)


def regression_metrics(y_true: Sequence[float], y_pred: Sequence[float]) -> Dict[str, float]:
    """Compute MAE, MSE, RMSE, R^2, and Pearson correlation."""
    yt = np.asarray(y_true, dtype=float)
    yp = np.asarray(y_pred, dtype=float)
    mse = float(mean_squared_error(yt, yp))
    rmse = float(np.sqrt(mse))
    mae = float(mean_absolute_error(yt, yp))
    r2 = float(r2_score(yt, yp))
    if np.std(yt) == 0 or np.std(yp) == 0:
        pearson_r = 0.0
    else:
        pearson_r = float(np.corrcoef(yt, yp)[0, 1])
    return {
        "mae": round(mae, 4),
        "mse": round(mse, 4),
        "rmse": round(rmse, 4),
        "r2": round(r2, 4),
        "pearson_r": round(pearson_r, 4),
    }


def business_cost(
    tp: int,
    fp: int,
    fn: int,
    tn: int,
    cost_fp: float = 10.0,
    cost_fn: float = 500.0,
    cost_tp: float = 0.0,
    cost_tn: float = 0.0,
) -> float:
    """Compute total business cost under asymmetric false-negative vs false-positive weights."""
    return float(fp * cost_fp + fn * cost_fn + tp * cost_tp + tn * cost_tn)


def classification_metrics(
    y_true: Sequence[int],
    y_score: Sequence[float],
    threshold: float = 0.5,
    cost_fp: float = 10.0,
    cost_fn: float = 500.0,
) -> Dict[str, float]:
    """Compute Accuracy, Precision, Recall, Specificity, F1, ROC-AUC, PR-AUC, and Cost."""
    yt = np.asarray(y_true, dtype=int)
    scores = np.asarray(y_score, dtype=float)
    y_pred = (scores >= threshold).astype(int)

    tn, fp, fn, tp = confusion_matrix(yt, y_pred, labels=[0, 1]).ravel()
    specificity = float(tn / (tn + fp)) if (tn + fp) > 0 else 0.0
    has_both = len(np.unique(yt)) == 2
    roc_auc = float(roc_auc_score(yt, scores)) if has_both else 0.5
    pr_auc = float(average_precision_score(yt, scores)) if has_both else float(np.mean(yt))

    return {
        "threshold": round(float(threshold), 3),
        "accuracy": round(float(accuracy_score(yt, y_pred)), 4),
        "precision": round(float(precision_score(yt, y_pred, zero_division=0)), 4),
        "recall": round(float(recall_score_safe(tp, fn)), 4),
        "specificity": round(specificity, 4),
        "f1": round(float(f1_score(yt, y_pred, zero_division=0)), 4),
        "roc_auc": round(roc_auc, 4),
        "pr_auc": round(pr_auc, 4),
        "tp": int(tp),
        "fp": int(fp),
        "fn": int(fn),
        "tn": int(tn),
        "business_cost": round(
            business_cost(int(tp), int(fp), int(fn), int(tn), cost_fp=cost_fp, cost_fn=cost_fn),
            2,
        ),
    }


def recall_score_safe(tp: int, fn: int) -> float:
    denom = tp + fn
    return float(tp / denom) if denom > 0 else 0.0


def sweep_thresholds(
    y_true: Sequence[int],
    y_prob: Sequence[float],
    thresholds: Optional[Iterable[float]] = None,
    cost_fp: float = 10.0,
    cost_fn: float = 500.0,
) -> List[Dict[str, float]]:
    """Evaluate precision/recall/F1/cost across multiple operating thresholds."""
    grid = list(thresholds) if thresholds is not None else [0.05, 0.10, 0.15, 0.20, 0.30, 0.50, 0.70]
    return [
        classification_metrics(y_true, y_prob, threshold=t, cost_fp=cost_fp, cost_fn=cost_fn)
        for t in grid
    ]


def ascii_bar_chart(
    labels: Sequence[str],
    values: Sequence[float],
    width: int = 34,
    value_fmt: str = "{:.3f}",
) -> List[str]:
    """Render clean horizontal ASCII bars for live classroom terminals."""
    vals = [max(0.0, float(v)) for v in values]
    max_val = max(vals) if vals and max(vals) > 0 else 1.0
    label_w = max((len(lbl) for lbl in labels), default=8)
    lines: List[str] = []
    for lbl, raw, clipped in zip(labels, values, vals):
        fill = int(round((clipped / max_val) * width))
        bar = "#" * fill + "." * max(0, width - fill)
        lines.append(f"  {lbl:<{label_w}} |{bar}| {value_fmt.format(raw)}")
    return lines
