"""Exercise 3 (Topic 3 & 4): Fraud Detection Metrics & Cost-Optimal Thresholding.

Complete the TODO function, then run:
    python exercises/ex03_classification_metrics.py
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict

from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

COURSE_ROOT = Path(__file__).resolve().parent.parent
if str(COURSE_ROOT / "src") not in sys.path:
    sys.path.insert(0, str(COURSE_ROOT / "src"))

from kitchen_ml.datasets import load_fraud_transactions  # noqa: E402
from kitchen_ml.metrics import classification_metrics, sweep_thresholds  # noqa: E402
from kitchen_ml.preprocessing import (  # noqa: E402
    build_tabular_preprocessor,
    honest_split,
    split_xy_dict_rows,
)


def find_best_fraud_threshold(
    cost_fp: float = 10.0,
    cost_fn: float = 500.0,
) -> Dict[str, object]:
    """TODO:
    1. Load `load_fraud_transactions(fraud_rate=0.015, n_rows=2000, seed=42)`.
    2. Use `split_xy_dict_rows` and `honest_split(..., test_size=0.25, stratify=True, seed=42)`.
    3. Fit a scaled `LogisticRegression(max_iter=1000, random_state=42)` Pipeline on train.
    4. Get predicted positive probabilities (`predict_proba(X_test)[:, 1]`).
    5. Compare `threshold=0.50` metrics against `sweep_thresholds(..., cost_fp=cost_fp, cost_fn=cost_fn)`
       across thresholds `[0.05, 0.10, 0.15, 0.25, 0.35, 0.50, 0.70]`, pick the threshold
       with lowest `business_cost`, and return:
       {"default_metrics": ..., "best_metrics": ...}
    """
    # TODO: Implement steps 1-5
    raise NotImplementedError("Complete find_best_fraud_threshold")


if __name__ == "__main__":
    try:
        out = find_best_fraud_threshold()
    except NotImplementedError as exc:
        print(f"[INCOMPLETE] {exc}")
        raise SystemExit(1)

    d = out["default_metrics"]
    b = out["best_metrics"]
    print(f"Default (0.50): Recall={d['recall']:.3f}, Cost=${d['business_cost']:.0f}")
    print(f"Tuned ({b['threshold']:.2f})  : Recall={b['recall']:.3f}, Cost=${b['business_cost']:.0f}")
    assert b["recall"] >= d["recall"]
    assert b["business_cost"] <= d["business_cost"]
    print("[PASS] Exercise 3 checks passed!")
