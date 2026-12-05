"""Evaluate the trained house-price model on the held-out test split."""

import json
import os
import pickle
import sys
import yaml
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from features import build_feature_matrix
from model_def import HousePriceModel  # noqa: F401 - needed for unpickling


def load_params(path: str = "params.yaml") -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def compute_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> dict:
    err = y_true - y_pred
    mae = float(np.mean(np.abs(err)))
    rmse = float(np.sqrt(np.mean(err ** 2)))
    mape = float(np.mean(np.abs(err) / np.maximum(np.abs(y_true), 1e-8)) * 100.0)
    ss_res = float(np.sum(err ** 2))
    ss_tot = float(np.sum((y_true - y_true.mean()) ** 2))
    r2 = 1.0 - (ss_res / ss_tot) if ss_tot > 0 else 0.0
    return {
        "r2_score": round(r2, 4),
        "mae_lakhs": round(mae, 2),
        "rmse_lakhs": round(rmse, 2),
        "mape_pct": round(mape, 2),
    }


def main() -> None:
    params = load_params()
    test_df = pd.read_csv(params["data"]["test_path"])
    model_path = params["train"]["model_path"]

    with open(model_path, "rb") as f:
        model = pickle.load(f)

    X_test = build_feature_matrix(test_df)
    y_test = test_df["price_lakhs"].astype(float).to_numpy()
    y_pred = model.predict(X_test)

    metrics = compute_metrics(y_test, y_pred)
    metrics["model_version"] = getattr(model, "model_version", "unknown")
    metrics["n_test"] = int(len(test_df))

    with open("metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)

    print(
        f"[evaluate] version={metrics['model_version']} "
        f"R2={metrics['r2_score']:.4f} MAE={metrics['mae_lakhs']}L "
        f"RMSE={metrics['rmse_lakhs']}L MAPE={metrics['mape_pct']}%"
    )


if __name__ == "__main__":
    main()
