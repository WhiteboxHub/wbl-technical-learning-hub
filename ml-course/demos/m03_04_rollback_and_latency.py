"""Module 3 Demo 4: Fast rollback (/v1/rollback) and p50/p95 latency + throughput check.

Live variation: --requests 50 --bad-threshold 0.95
"""
import argparse
from pathlib import Path
import sys
import time

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi.testclient import TestClient

from fraud_system.serve import app


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--requests", type=int, default=25, help="Number of predictions for latency/throughput check")
    parser.add_argument("--bad-threshold", type=float, default=0.99, help="Simulated bad threshold before rollback")
    args = parser.parse_args()

    high_risk_tx = {
        "amount": 1850.0,
        "hour_of_day": 2,
        "merchant_risk_score": 0.85,
        "tx_velocity_24h": 5,
        "distance_from_home_km": 220.0,
        "is_international": 1,
        "card_present": 0,
        "account_age_days": 60,
    }

    print("\n=== MODULE 3 DEMO 4: FAST ROLLBACK & LATENCY ===")
    with TestClient(app) as client:
        before = client.post("/v1/predict", json=high_risk_tx).json()
        print(f"Baseline  | ver={before['model_version']} | thr={before['threshold']} | is_fraud={before['is_fraud']}")

        client.post("/v1/rollback", json={"threshold": args.bad_threshold, "restore_baseline": False})
        degraded = client.post("/v1/predict", json=high_risk_tx).json()
        print(f"Bad push  | ver={degraded['model_version']} | thr={degraded['threshold']} | is_fraud={degraded['is_fraud']}")

        restored_meta = client.post("/v1/rollback", json={"restore_baseline": True}).json()
        after = client.post("/v1/predict", json=high_risk_tx).json()
        print(f"Rolled back| ver={restored_meta['active_version']} | thr={after['threshold']} | is_fraud={after['is_fraud']}")

        latencies = []
        t_start = time.perf_counter()
        for _ in range(args.requests):
            r = client.post("/v1/predict", json=high_risk_tx)
            latencies.append(r.json()["latency_ms"])
        elapsed = max(time.perf_counter() - t_start, 1e-6)
        p50 = round(float(np.percentile(latencies, 50)), 2)
        p95 = round(float(np.percentile(latencies, 95)), 2)
        rps = round(args.requests / elapsed, 1)
        print(f"Latency ({args.requests} reqs) | p50={p50}ms | p95={p95}ms | throughput={rps} req/s")


if __name__ == "__main__":
    main()
