"""Tests for polynomial overfitting, Ridge regularization, and Demand Forecasting."""

from __future__ import annotations

from kitchen_ml.metrics import regression_metrics
from kitchen_ml.regression import benchmark_demand_models, evaluate_polynomial_sweep


def test_polynomial_sweep_shows_underfit_sweetspot_and_overfit():
    rows = evaluate_polynomial_sweep(degrees=(1, 3, 14), ridge_alpha=None)
    by_deg = {r["degree"]: r for r in rows}

    # Degree 1 underfits relative to degree 3
    assert by_deg[1]["test_rmse"] > by_deg[3]["test_rmse"]
    # Degree 14 memorizes train (lower train error) but blows up test error!
    assert by_deg[14]["train_rmse"] < by_deg[3]["train_rmse"]
    assert by_deg[14]["test_rmse"] > by_deg[3]["test_rmse"] * 2.0


def test_ridge_regularization_rescues_degree14_overfit():
    unreg = {r["degree"]: r for r in evaluate_polynomial_sweep(degrees=(14,), ridge_alpha=None)}
    reg = {r["degree"]: r for r in evaluate_polynomial_sweep(degrees=(14,), ridge_alpha=1.0)}
    assert reg[14]["test_rmse"] < unreg[14]["test_rmse"]
    assert reg[14]["max_abs_coef"] < unreg[14]["max_abs_coef"]


def test_demand_forecasting_models_beat_dummy_baseline():
    rows = benchmark_demand_models()
    by_name = {str(r["model"]): r for r in rows}
    dummy_rmse = float(by_name["Dummy Mean Baseline"]["test_rmse"])
    ridge_rmse = float(by_name["Ridge Regression (L2=5.0)"]["test_rmse"])
    ridge_r2 = float(by_name["Ridge Regression (L2=5.0)"]["test_r2"])

    assert ridge_rmse < dummy_rmse
    assert ridge_r2 > 0.70


def test_negative_r2_is_possible_for_bad_predictions():
    m = regression_metrics([10.0, 12.0, 11.0, 13.0], [50.0, -20.0, 90.0, 0.0])
    assert m["r2"] < 0.0
