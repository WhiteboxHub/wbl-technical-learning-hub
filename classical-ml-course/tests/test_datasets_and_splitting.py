"""Tests for deterministic datasets, CSV loaders, and leakage-safe splitting."""

from __future__ import annotations

import numpy as np

from kitchen_ml.datasets import (
    RAW_DATA_DIR,
    load_credit_scoring,
    load_demand_forecasting,
    load_fraud_transactions,
    load_predictive_maintenance,
)
from kitchen_ml.preprocessing import (
    build_tabular_preprocessor,
    honest_split,
    split_xy_dict_rows,
    time_ordered_split,
)


def test_all_four_csv_datasets_exist_and_load():
    for filename in (
        "demand_forecasting.csv",
        "credit_scoring.csv",
        "predictive_maintenance.csv",
        "fraud_transactions.csv",
    ):
        assert (RAW_DATA_DIR / filename).exists()

    demand = load_demand_forecasting()
    credit = load_credit_scoring()
    maint = load_predictive_maintenance()
    fraud = load_fraud_transactions()

    assert demand.task == "regression" and len(demand.rows) == 450
    assert credit.task == "classification" and len(credit.rows) == 800
    assert maint.task == "classification" and len(maint.rows) == 900
    assert fraud.task == "classification" and len(fraud.rows) == 2000


def test_stratified_and_three_way_honest_split():
    ds = load_fraud_transactions(fraud_rate=0.015, n_rows=2000, seed=42)
    X, y, _ = split_xy_dict_rows(ds)
    X_tr, X_val, X_te, y_tr, y_val, y_te = honest_split(
        X, y, test_size=0.2, val_size=0.2, stratify=True, seed=42
    )
    assert len(X_tr) + len(X_val) + len(X_te) == 2000
    # Fraud rate should stay ~1.5% in every split
    for split_y in (y_tr, y_val, y_te):
        rate = float(np.mean(split_y))
        assert 0.01 <= rate <= 0.025


def test_time_ordered_split_preserves_chronology():
    ds = load_demand_forecasting()
    X, y, cols = split_xy_dict_rows(ds)
    day_col = cols.index("day_index")
    X_tr, X_te, _, _ = time_ordered_split(X, y, test_fraction=0.2)
    max_train_day = float(np.max(X_tr[:, day_col].astype(float)))
    min_test_day = float(np.min(X_te[:, day_col].astype(float)))
    assert max_train_day < min_test_day


def test_preprocessor_handles_missing_and_unseen_categories():
    ds = load_credit_scoring()
    X, _, _ = split_xy_dict_rows(ds)
    prep = build_tabular_preprocessor(ds.numeric_cols, ds.categorical_cols, scale_numeric=True)
    X_tr = prep.fit_transform(X[:600])
    # Inject a completely unseen categorical value + NaN numeric in test
    X_probe = X[600:605].copy()
    X_probe[0, 0] = np.nan
    X_probe[0, -1] = "crypto_loan_unseen"
    X_te = prep.transform(X_probe)
    assert X_tr.shape[1] == X_te.shape[1]
    assert not np.isnan(X_te).any()
