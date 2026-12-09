"""Reference Solution for Exercise 3: Fraud Metrics & Cost-Optimal Threshold."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict

from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

COURSE_ROOT = Path(__file__).resolve().parent.parent.parent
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
    ds = load_fraud_transactions(fraud_rate=0.015, n_rows=2000, seed=42)
    X, y, _ = split_xy_dict_rows(ds)
    X_train, X_test, y_train, y_test = honest_split(
        X, y, test_size=0.25, stratify=True, seed=42
    )

    prep = build_tabular_preprocessor(ds.numeric_cols, ds.categorical_cols, scale_numeric=True)
    pipe = Pipeline([("prep", prep), ("clf", LogisticRegression(max_iter=1000, random_state=42))])
    pipe.fit(X_train, y_train)
    probs = pipe.predict_proba(X_test)[:, 1]

    default_m = classification_metrics(
        y_test, probs, threshold=0.50, cost_fp=cost_fp, cost_fn=cost_fn
    )
    sweep = sweep_thresholds(
        y_test,
        probs,
        thresholds=[0.05, 0.10, 0.15, 0.25, 0.35, 0.50, 0.70],
        cost_fp=cost_fp,
        cost_fn=cost_fn,
    )
    best_m = min(sweep, key=lambda m: float(m["business_cost"]))
    return {"default_metrics": default_m, "best_metrics": best_m}


if __name__ == "__main__":
    out = find_best_fraud_threshold()
    d = out["default_metrics"]
    b = out["best_metrics"]
    print(f"Default (0.50): Recall={d['recall']:.3f}, Cost=${d['business_cost']:.0f}")
    print(f"Tuned ({b['threshold']:.2f})  : Recall={b['recall']:.3f}, Cost=${b['business_cost']:.0f}")
    assert b["recall"] >= d["recall"]
    assert b["business_cost"] <= d["business_cost"]
    print("[PASS] Solution 3 verified!")
