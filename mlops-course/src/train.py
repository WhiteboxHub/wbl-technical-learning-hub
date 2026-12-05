"""Train the Hyderabad house-price prediction model and log to MLflow when available."""

import os
import pickle
import sys
import yaml
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from features import build_feature_matrix
from model_def import HousePriceModel


def load_params(path: str = "params.yaml") -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def try_mlflow_log(params: dict, model: HousePriceModel, train_r2: float, model_path: str) -> None:
    """Log params, metrics, and model artifact to MLflow if installed and reachable."""
    try:
        import mlflow
        mlflow_cfg = params.get("mlflow", {})
        uri = os.environ.get("MLFLOW_TRACKING_URI", mlflow_cfg.get("tracking_uri", ""))
        if not uri:
            return
        mlflow.set_tracking_uri(uri)
        mlflow.set_experiment(mlflow_cfg.get("experiment_name", "hyderabad-house-prices"))
        with mlflow.start_run(run_name=f"train-{model.model_version}"):
            mlflow.log_param("model_type", params["train"]["model_type"])
            mlflow.log_param("alpha", model.alpha)
            mlflow.log_param("model_version", model.model_version)
            mlflow.log_metric("train_r2", train_r2)
            mlflow.log_artifact(model_path)
        print(f"[train] Logged run to MLflow at {uri}")
    except Exception as exc:
        print(f"[train] MLflow logging skipped ({exc})")


def main() -> None:
    params = load_params()
    train_df = pd.read_csv(params["data"]["train_path"])
    X_train = build_feature_matrix(train_df)
    y_train = train_df["price_lakhs"].astype(float).to_numpy()

    train_cfg = params["train"]
    model = HousePriceModel(
        alpha=train_cfg.get("alpha", 1.0),
        model_version=train_cfg.get("model_version", "v1"),
    )
    model.fit(X_train, y_train)

    preds = model.predict(X_train)
    ss_res = float(np.sum((y_train - preds) ** 2))
    ss_tot = float(np.sum((y_train - y_train.mean()) ** 2))
    train_r2 = 1.0 - (ss_res / ss_tot) if ss_tot > 0 else 0.0

    model_path = train_cfg["model_path"]
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    with open(model_path, "wb") as f:
        pickle.dump(model, f)

    print(f"[train] Saved {model_path} (version={model.model_version}, train_r2={train_r2:.4f})")
    try_mlflow_log(params, model, train_r2, model_path)


if __name__ == "__main__":
    main()
