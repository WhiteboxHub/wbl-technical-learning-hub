"""Exercise 2 (Topic 2): Demand Forecasting Baseline & Regularization.

Complete the TODO functions, then run:
    python exercises/ex02_regression_demand.py
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict

from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.pipeline import Pipeline

COURSE_ROOT = Path(__file__).resolve().parent.parent
if str(COURSE_ROOT / "src") not in sys.path:
    sys.path.insert(0, str(COURSE_ROOT / "src"))

from kitchen_ml.datasets import load_demand_forecasting  # noqa: E402
from kitchen_ml.metrics import regression_metrics  # noqa: E402
from kitchen_ml.preprocessing import (  # noqa: E402
    build_tabular_preprocessor,
    split_xy_dict_rows,
    time_ordered_split,
)


def evaluate_demand_baseline_and_ridge(alpha: float = 5.0) -> Dict[str, Dict[str, float]]:
    """TODO:
    1. Load Demand Forecasting dataset (`load_demand_forecasting()`).
    2. Convert rows via `split_xy_dict_rows` and split chronologically (`time_ordered_split`, test_fraction=0.2).
    3. Fit a `DummyRegressor(strategy="mean")` pipeline as your floor baseline.
    4. Fit a `Ridge(alpha=alpha, random_state=42)` pipeline using `build_tabular_preprocessor`.
    5. Return {"dummy": regression_metrics(y_test, ...), "ridge": regression_metrics(y_test, ...)}.
    """
    # TODO: Implement steps 1-5
    raise NotImplementedError("Complete evaluate_demand_baseline_and_ridge")


if __name__ == "__main__":
    try:
        res = evaluate_demand_baseline_and_ridge()
    except NotImplementedError as exc:
        print(f"[INCOMPLETE] {exc}")
        raise SystemExit(1)

    print("Dummy Baseline Test Metrics :", res["dummy"])
    print("Ridge Regression Test Metrics:", res["ridge"])
    assert res["ridge"]["rmse"] < res["dummy"]["rmse"], "Ridge must beat Dummy RMSE!"
    assert res["ridge"]["r2"] > 0.70, f"Expected R^2 > 0.70, got {res['ridge']['r2']}"
    print("[PASS] Exercise 2 checks passed!")
