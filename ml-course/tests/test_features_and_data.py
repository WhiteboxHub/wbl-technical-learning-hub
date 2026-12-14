import json
from pathlib import Path
import subprocess
import sys

from fraud_system.data_gen import generate_transactions
from fraud_system.evaluate import evaluate_metrics
from fraud_system.features import ENGINEERED_FEATURES, engineer_features
from fraud_system.monitor import compute_psi
from fraud_system.train import _compute_reference_stats, train_and_save


def test_deterministic_data_generation():
    df1 = generate_transactions(n_rows=300, seed=42, version="v1")
    df2 = generate_transactions(n_rows=300, seed=42, version="v1")
    assert df1.equals(df2)
    assert set(df1["is_fraud"].unique()) <= {0, 1}


def test_feature_engineering_parity():
    df = generate_transactions(n_rows=200, seed=7)
    feats = engineer_features(df)
    assert list(feats.columns) == ENGINEERED_FEATURES
    assert (feats["log_amount"] > 0).all()
    assert set(feats["is_night"].unique()) <= {0, 1}
    assert (feats.loc[df["hour_of_day"] == 5, "is_night"] == 1).all()
    assert (feats.loc[df["hour_of_day"] == 6, "is_night"] == 0).all()


def test_reference_stats_binary_and_psi_out_of_range():
    df = generate_transactions(n_rows=300, seed=42, version="v1")
    stats = _compute_reference_stats(df)
    intl = stats["features"]["is_international"]
    assert len(intl["edges"]) == 3
    assert abs(sum(intl["expected_pct"]) - 1.0) < 1e-6

    amt = stats["features"]["amount"]
    extreme_vals = [amt["edges"][-1] * 10.0] * 50
    psi = compute_psi(amt["expected_pct"], amt["edges"], extreme_vals)
    assert psi > 1.0


def test_train_and_evaluate_pipeline(tmp_path, monkeypatch):
    monkeypatch.setenv("MLFLOW_TRACKING_URI", (tmp_path / "mlruns").as_uri())
    data_path = tmp_path / "tx.csv"
    art_dir = tmp_path / "artifacts"
    eval_path = tmp_path / "eval.json"

    generate_transactions(n_rows=1000, seed=42, version="v1").to_csv(data_path, index=False)
    res = train_and_save(data_path=data_path, params_path=Path("params.yaml"), artifacts_dir=art_dir)

    assert res["version"].startswith("v1-")
    assert (art_dir / "model.joblib").exists()
    assert (art_dir / "metrics.json").exists()
    assert (art_dir / "reference_stats.json").exists()
    assert res["metrics"]["roc_auc"] > 0.70

    params_v2 = tmp_path / "params_v2.yaml"
    params_v2.write_text(
        Path("params.yaml").read_text(encoding="utf-8").replace("version: v1", "version: v2"),
        encoding="utf-8",
    )
    res_v2 = train_and_save(data_path=data_path, params_path=params_v2, artifacts_dir=tmp_path / "art_v2")
    assert res_v2["version"].startswith("v2-")

    report = evaluate_metrics(art_dir / "metrics.json", params_v2, eval_path)
    assert eval_path.exists()
    assert "passed" in report and "recommendation" in report

    strict_params = tmp_path / "params_strict.yaml"
    strict_params.write_text("monitoring:\n  min_recall_gate: 1.01\n", encoding="utf-8")
    proc = subprocess.run(
        [
            sys.executable,
            "-m",
            "fraud_system.evaluate",
            "--metrics",
            str(art_dir / "metrics.json"),
            "--params",
            str(strict_params),
            "--out",
            str(tmp_path / "eval_fail.json"),
        ],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 1
    assert json.loads((tmp_path / "eval_fail.json").read_text(encoding="utf-8"))["recommendation"] == "HOLD"
