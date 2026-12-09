"""Reusable Classical ML helpers for the Apprentice Chef kitchen scenarios."""

from kitchen_ml.datasets import (
    RAW_DATA_DIR,
    generate_all_datasets,
    load_credit_scoring,
    load_demand_forecasting,
    load_fraud_transactions,
    load_predictive_maintenance,
    make_polynomial_curve_data,
)
from kitchen_ml.metrics import (
    ascii_bar_chart,
    business_cost,
    classification_metrics,
    regression_metrics,
    sweep_thresholds,
)
from kitchen_ml.preprocessing import (
    build_tabular_preprocessor,
    honest_split,
    split_xy_dict_rows,
    time_ordered_split,
)

__all__ = [
    "RAW_DATA_DIR",
    "ascii_bar_chart",
    "build_tabular_preprocessor",
    "business_cost",
    "classification_metrics",
    "generate_all_datasets",
    "honest_split",
    "load_credit_scoring",
    "load_demand_forecasting",
    "load_fraud_transactions",
    "load_predictive_maintenance",
    "make_polynomial_curve_data",
    "regression_metrics",
    "split_xy_dict_rows",
    "sweep_thresholds",
    "time_ordered_split",
]
