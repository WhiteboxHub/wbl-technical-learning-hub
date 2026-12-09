"""Reference Solution for Exercise 2: Demand Forecasting Baseline & Ridge."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict

from sklearn.dummy import DummyRegressor
from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline

COURSE_ROOT = Path(__file__).resolve().parent.parent.parent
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
    ds = load_demand_forecasting()
    X, y, _ = split_xy_dict_rows(ds)
    X_train, X_test, y_train, y_test = time_ordered_split(X, y, test_fraction=0.2)

    prep = build_tabular_preprocessor(ds.numeric_cols, ds.categorical_cols, scale_numeric=True)
    dummy = Pipeline([("prep", prep), ("reg", DummyRegressor(strategy="mean"))])
    dummy.fit(X_train, y_train)
    dummy_m = regression_metrics(y_test, dummy.predict(X_test))

    ridge = Pipeline([("prep", prep), ("reg", Ridge(alpha=alpha, random_state=42))])
    ridge.fit(X_train, y_train)
    ridge_m = regression_metrics(y_test, ridge.predict(X_test))

    return {"dummy": dummy_m, "ridge": ridge_m}


if __name__ == "__main__":
    res = evaluate_demand_baseline_and_ridge()
    print("Dummy Baseline Test Metrics :", res["dummy"])
    print("Ridge Regression Test Metrics:", res["ridge"])
    assert res["ridge"]["rmse"] < res["dummy"]["rmse"]
    assert res["ridge"]["r2"] > 0.70
    print("[PASS] Solution 2 verified!")
