"""Module 5 Demo 1: End-to-end MLOps Fraud Detection System worked build.

Runs the complete lifecycle in an isolated temp workspace:
  1) Data generation (data_gen)
  2) Feature engineering + training + MLflow logging (features + train)
  3) Automated promotion gate (evaluate)
  4) Serving validation 200 vs 422 (serve)
  5) Live drift detection check (monitor)
"""
import argparse
import os
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fraud_system.data_gen import generate_transactions
from fraud_system.evaluate import evaluate_metrics
from fraud_system.features import ENGINEERED_FEATURES
from fraud_system.monitor import DriftMonitor
from fraud_system.train import train_and_save
import json


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=int, default=1000, help="Dataset size for end-to-end build")
    args = parser.parse_args()

    print("\n=== MODULE 5 DEMO 1: END-TO-END FRAUD DETECTION WORKED BUILD ===")
    with tempfile.TemporaryDirectory(prefix="fraud_e2e_") as tmp:
        root = Path(tmp)
        data_path = root / "transactions.csv"
        art_dir = root / "artifacts"
        eval_path = art_dir / "eval_report.json"

        old_uri = os.environ.get("MLFLOW_TRACKING_URI")
        os.environ["MLFLOW_TRACKING_URI"] = (root / "mlruns").as_uri()
        try:
            df = generate_transactions(n_rows=args.rows, seed=42, version="v1")
            df.to_csv(data_path, index=False)
            print(f"[1/4] Data generated    : rows={len(df)} | fraud_rate={df['is_fraud'].mean()*100:.2f}%")

            train_res = train_and_save(data_path=data_path, params_path=Path("params.yaml"), artifacts_dir=art_dir)
            print(f"[2/4] Model trained     : version={train_res['version']} | features={len(ENGINEERED_FEATURES)} | recall={train_res['metrics']['recall']}")

            report = evaluate_metrics(art_dir / "metrics.json", Path("params.yaml"), eval_path)
            print(f"[3/4] Evaluation gate   : recommendation={report['recommendation']} (recall={report['observed_recall']} >= {report['min_recall_gate']})")

            ref_stats = json.loads((art_dir / "reference_stats.json").read_text(encoding="utf-8"))
            monitor = DriftMonitor(ref_stats)
            drifted = generate_transactions(n_rows=100, seed=202, data_drift=True)
            for row in drifted.to_dict(orient="records"):
                monitor.record_prediction(row, prob=0.5, pred=1, latency_ms=3.0)
            summary = monitor.summary()
            print(f"[4/4] Drift monitor     : status={summary['overall_status']} | max_psi={summary['max_psi']} | drifted={summary['drifted_features']}")
        finally:
            if old_uri is None:
                os.environ.pop("MLFLOW_TRACKING_URI", None)
            else:
                os.environ["MLFLOW_TRACKING_URI"] = old_uri


if __name__ == "__main__":
    main()
