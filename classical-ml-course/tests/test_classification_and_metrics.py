"""Tests for classification leaderboards, accuracy trap, and threshold tradeoffs."""

from __future__ import annotations

from kitchen_ml.classification import evaluate_classification_leaderboard
from kitchen_ml.metrics import classification_metrics, sweep_thresholds


def test_classification_metrics_expose_accuracy_trap():
    # 100 items: 2 positives, 98 negatives; model predicts 0 for everything
    y_true = [0] * 98 + [1, 1]
    y_prob = [0.05] * 100
    m = classification_metrics(y_true, y_prob, threshold=0.5, cost_fp=10.0, cost_fn=500.0)
    assert m["accuracy"] == 0.98
    assert m["recall"] == 0.0
    assert m["precision"] == 0.0
    assert m["f1"] == 0.0
    assert m["business_cost"] == 1000.0


def test_threshold_sweep_shows_recall_precision_tradeoff():
    y_true = [0, 0, 0, 0, 0, 0, 1, 1, 1, 1]
    y_prob = [0.05, 0.08, 0.12, 0.18, 0.25, 0.40, 0.22, 0.35, 0.65, 0.85]
    sweep = sweep_thresholds(y_true, y_prob, thresholds=[0.15, 0.50], cost_fp=10.0, cost_fn=500.0)
    low, high = sweep[0], sweep[1]
    assert low["recall"] >= high["recall"]
    assert low["business_cost"] < high["business_cost"]


def test_credit_and_maintenance_leaderboards_beat_dummy():
    for ds_name in ("credit", "maintenance"):
        rows = evaluate_classification_leaderboard(dataset_name=ds_name, cv_folds=3)
        by_name = {str(r["model"]): r for r in rows}
        dummy_auc = float(by_name["Dummy (most_frequent)"]["cv_roc_auc"])
        logreg_auc = float(by_name["LogisticRegression (baseline)"]["cv_roc_auc"])
        rf_auc = float(by_name["RandomForest (balanced, 60 trees)"]["cv_roc_auc"])
        assert dummy_auc == 0.5
        assert logreg_auc > 0.72
        assert rf_auc > 0.72
