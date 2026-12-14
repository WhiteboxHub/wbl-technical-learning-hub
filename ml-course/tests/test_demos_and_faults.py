import os
import subprocess
import sys

from .conftest import sample_tx


def test_fault_injection_bad_schema_and_latency(client, test_workspace):
    test_workspace["fault"].write_text('{"fault":"bad-schema"}', encoding="utf-8")
    assert client.get("/health").status_code == 503
    assert client.post("/v1/predict", json=sample_tx()).status_code == 500

    test_workspace["fault"].write_text('{"fault":"latency-spike"}', encoding="utf-8")
    assert client.get("/health").status_code == 200
    r = client.post("/v1/predict", json=sample_tx())
    assert r.status_code == 200
    assert r.json()["latency_ms"] >= 200.0

    test_workspace["fault"].write_text('{"fault":"bad-threshold"}', encoding="utf-8")
    r_thr = client.post("/v1/predict", json=sample_tx())
    assert r_thr.status_code == 200
    assert r_thr.json()["threshold"] == 0.99


def test_offline_demo_scripts_run_cleanly(tmp_path):
    env = {
        **os.environ,
        "PYTHONPATH": ".",
        "ARTIFACTS_DIR": str(tmp_path / "artifacts"),
        "DATA_PATH": str(tmp_path / "transactions.csv"),
        "FAULT_STATE_PATH": str(tmp_path / ".fault_state.json"),
        "MLFLOW_TRACKING_URI": (tmp_path / "mlruns").as_uri(),
    }
    for script in [
        "demos/m01_01_unreproducible.py",
        "demos/m03_01_fastapi_service.py",
        "demos/m03_03_validation_vs_corrupt.py",
        "demos/m03_04_rollback_and_latency.py",
        "demos/m04_01_drift_stream.py",
        "demos/m04_02_monitoring_readout.py",
        "demos/m04_03_alert_tuning.py",
        "demos/m05_01_fraud_end_to_end.py",
    ]:
        res = subprocess.run([sys.executable, script], capture_output=True, text=True, timeout=30, env=env)
        assert res.returncode == 0, f"{script} failed: {res.stderr}"
