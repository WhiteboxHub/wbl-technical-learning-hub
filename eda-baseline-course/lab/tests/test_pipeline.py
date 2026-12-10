"""Modules 3-4 tests: leak-free baseline pipeline vs dummy & leakage trap."""

from eda_lab.pipeline import train_baseline


def test_logreg_beats_dummy_baseline():
    dummy = train_baseline(model_kind="dummy", save=False)
    logreg = train_baseline(model_kind="logreg", save=False)
    assert dummy["metrics"]["roc_auc"] == 0.5
    assert logreg["metrics"]["roc_auc"] >= 0.72


def test_leakage_inflates_auc_artificially():
    clean = train_baseline(model_kind="logreg", include_leakage=False, save=False)
    leaked = train_baseline(model_kind="logreg", include_leakage=True, save=False)
    assert leaked["metrics"]["roc_auc"] > clean["metrics"]["roc_auc"] + 0.15

