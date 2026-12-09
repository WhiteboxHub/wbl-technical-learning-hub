"""Regression models, polynomial overfitting helpers, and Demand Forecasting benchmarks."""

from __future__ import annotations

from typing import Dict, List, Optional, Sequence

import numpy as np
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import ElasticNet, Lasso, LinearRegression, Ridge
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

from kitchen_ml.datasets import load_demand_forecasting, make_polynomial_curve_data
from kitchen_ml.metrics import regression_metrics
from kitchen_ml.preprocessing import (
    build_tabular_preprocessor,
    split_xy_dict_rows,
    time_ordered_split,
)


def fit_polynomial_model(
    X_train: np.ndarray,
    y_train: np.ndarray,
    degree: int,
    ridge_alpha: Optional[float] = None,
) -> Pipeline:
    """Fit a degree-d polynomial regression pipeline with optional Ridge (L2) penalty."""
    estimator = (
        Ridge(alpha=float(ridge_alpha), random_state=42)
        if ridge_alpha and ridge_alpha > 0
        else LinearRegression()
    )
    pipe = Pipeline(
        [
            ("poly", PolynomialFeatures(degree=degree, include_bias=False)),
            ("scaler", StandardScaler()),
            ("reg", estimator),
        ]
    )
    pipe.fit(X_train, y_train)
    return pipe


def evaluate_polynomial_sweep(
    degrees: Sequence[int] = (1, 2, 3, 5, 9, 14),
    ridge_alpha: Optional[float] = None,
    n_samples: int = 28,
    noise_std: float = 0.75,
    seed: int = 42,
) -> List[Dict[str, float]]:
    """Evaluate underfitting vs overfitting across polynomial degrees."""
    X_train, y_train, X_test, y_test = make_polynomial_curve_data(
        n_samples=n_samples, noise_std=noise_std, seed=seed
    )
    results: List[Dict[str, float]] = []
    for deg in degrees:
        pipe = fit_polynomial_model(X_train, y_train, degree=deg, ridge_alpha=ridge_alpha)
        tr_metrics = regression_metrics(y_train, pipe.predict(X_train))
        te_metrics = regression_metrics(y_test, pipe.predict(X_test))
        max_coef = float(np.max(np.abs(pipe.named_steps["reg"].coef_)))
        if deg == 1:
            regime = "Underfit (High Bias)"
        elif te_metrics["rmse"] <= min(0.65, tr_metrics["rmse"] * 2.2) and deg <= 5:
            regime = "Sweet Spot"
        elif te_metrics["rmse"] > tr_metrics["rmse"] * 2.2:
            regime = "Overfit (High Var)"
        else:
            regime = "Regularized" if ridge_alpha else "Complex Fit"
        results.append(
            {
                "degree": int(deg),
                "train_rmse": tr_metrics["rmse"],
                "test_rmse": te_metrics["rmse"],
                "train_r2": tr_metrics["r2"],
                "test_r2": te_metrics["r2"],
                "max_abs_coef": round(max_coef, 2),
                "regime": regime,
            }
        )
    return results


def benchmark_demand_models(test_fraction: float = 0.2) -> List[Dict[str, object]]:
    """Run baseline -> Linear -> Ridge -> Lasso on chronological Demand Forecasting rows."""
    ds = load_demand_forecasting()
    X, y, _ = split_xy_dict_rows(ds)
    X_train, X_test, y_train, y_test = time_ordered_split(X, y, test_fraction=test_fraction)

    prep = build_tabular_preprocessor(ds.numeric_cols, ds.categorical_cols, scale_numeric=True)
    candidates = [
        ("Dummy Mean Baseline", Pipeline([("prep", prep), ("reg", DummyRegressor(strategy="mean"))])),
        ("Linear Regression (OLS)", Pipeline([("prep", prep), ("reg", LinearRegression())])),
        ("Ridge Regression (L2=5.0)", Pipeline([("prep", prep), ("reg", Ridge(alpha=5.0, random_state=42))])),
        ("Lasso Regression (L1=0.5)", Pipeline([("prep", prep), ("reg", Lasso(alpha=0.5, random_state=42, max_iter=5000))])),
        ("ElasticNet (L1+L2)", Pipeline([("prep", prep), ("reg", ElasticNet(alpha=0.2, l1_ratio=0.5, random_state=42))])),
        (
            "Overfit Poly (deg=3, unreg)",
            Pipeline(
                [
                    ("prep", prep),
                    ("poly", PolynomialFeatures(degree=3, include_bias=False)),
                    ("reg", LinearRegression()),
                ]
            ),
        ),
    ]

    rows: List[Dict[str, object]] = []
    for label, model in candidates:
        model.fit(X_train, y_train)
        tr = regression_metrics(y_train, model.predict(X_train))
        te = regression_metrics(y_test, model.predict(X_test))
        rows.append(
            {
                "model": label,
                "train_rmse": tr["rmse"],
                "test_rmse": te["rmse"],
                "test_mae": te["mae"],
                "test_r2": te["r2"],
            }
        )
    return rows


def compare_demand_models() -> None:
    """Print clean CLI benchmark table for Module 2 classroom walkthrough."""
    rows = benchmark_demand_models()
    print("\n=== Demand Forecasting (Chronological 80/20 Split) ===")
    print(f"{'Model':<30} | {'Train RMSE':>10} | {'Test RMSE':>9} | {'Test MAE':>8} | {'Test R^2':>8}")
    print("-" * 76)
    for r in rows:
        print(
            f"{str(r['model']):<30} | {float(r['train_rmse']):>10.2f} | "
            f"{float(r['test_rmse']):>9.2f} | {float(r['test_mae']):>8.2f} | {float(r['test_r2']):>8.4f}"
        )
