"""Monitor production data for feature drift and model performance decay."""

import argparse
import json
import os
import pickle
import sys
import yaml
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from evaluate import compute_metrics
from features import build_feature_matrix
from preprocess import clean_dataframe
from model_def import HousePriceModel  # noqa: F401 - needed for unpickling


def load_params(path: str = "params.yaml") -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def check_drift(ref_df: pd.DataFrame, cur_df: pd.DataFrame, model, params: dict) -> dict:
    mon_cfg = params.get("monitor", {})
    drift_thresh = float(mon_cfg.get("drift_threshold_pct", 15.0))
    mape_thresh = float(mon_cfg.get("mape_alert_threshold", 18.0))

    feature_shifts = {}
    for col in ["sqft", "bedrooms", "age_years", "price_lakhs"]:
        ref_mean = float(ref_df[col].mean())
        cur_mean = float(cur_df[col].mean())
        pct_shift = abs(cur_mean - ref_mean) / max(abs(ref_mean), 1e-8) * 100.0
        feature_shifts[col] = {
            "ref_mean": round(ref_mean, 2),
            "cur_mean": round(cur_mean, 2),
            "pct_shift": round(pct_shift, 2),
            "drifted": pct_shift > drift_thresh,
        }

    X_cur = build_feature_matrix(cur_df)
    y_cur = cur_df["price_lakhs"].astype(float).to_numpy()
    y_pred = model.predict(X_cur)
    perf = compute_metrics(y_cur, y_pred)

    retrain_needed = (
        perf["mape_pct"] > mape_thresh
        or any(v["drifted"] for v in feature_shifts.values())
    )

    return {
        "status": "ALERT_RETRAIN_NEEDED" if retrain_needed else "OK",
        "retrain_needed": retrain_needed,
        "thresholds": {
            "drift_threshold_pct": drift_thresh,
            "mape_alert_threshold": mape_thresh,
        },
        "current_performance": perf,
        "feature_shifts": feature_shifts,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Check data & model drift.")
    parser.add_argument(
        "--current",
        default="data/seed/houses_dec_drift.csv",
        help="Path to incoming production CSV batch.",
    )
    parser.add_argument(
        "--output",
        default="drift_report.json",
        help="Where to write the JSON drift report.",
    )
    args = parser.parse_args()

    params = load_params()
    ref_df = pd.read_csv(params["data"]["clean_path"])
    cur_df = clean_dataframe(pd.read_csv(args.current))

    with open(params["train"]["model_path"], "rb") as f:
        model = pickle.load(f)

    report = check_drift(ref_df, cur_df, model, params)
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print(
        f"[monitor] status={report['status']} "
        f"MAPE={report['current_performance']['mape_pct']}% "
        f"R2={report['current_performance']['r2_score']:.4f} "
        f"-> wrote {args.output}"
    )


if __name__ == "__main__":
    main()
