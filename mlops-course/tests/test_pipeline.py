"""Unit and integration tests for the Hyderabad house-price MLOps pipeline."""

import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "api"))

from evaluate import compute_metrics  # noqa: E402
from features import FEATURE_NAMES, build_feature_matrix  # noqa: E402
from monitor import check_drift  # noqa: E402
from preprocess import clean_dataframe  # noqa: E402
from model_def import HousePriceModel  # noqa: E402


class TestMLOpsPipeline(unittest.TestCase):
    def setUp(self):
        self.jan_df = pd.read_csv(ROOT / "data" / "seed" / "houses_jan.csv")
        self.dec_df = pd.read_csv(ROOT / "data" / "seed" / "houses_dec_drift.csv")

    def test_clean_dataframe_removes_nans_and_duplicates(self):
        cleaned = clean_dataframe(self.jan_df)
        self.assertFalse(cleaned.isna().any().any())
        self.assertLessEqual(len(cleaned), len(self.jan_df))

    def test_feature_matrix_shape(self):
        cleaned = clean_dataframe(self.jan_df)
        X = build_feature_matrix(cleaned)
        self.assertEqual(X.shape, (len(cleaned), len(FEATURE_NAMES)))

    def test_train_and_evaluate_reasonable_r2(self):
        cleaned = clean_dataframe(self.jan_df)
        X = build_feature_matrix(cleaned)
        y = cleaned["price_lakhs"].to_numpy()
        model = HousePriceModel(alpha=1.0, model_version="test-v1").fit(X, y)
        preds = model.predict(X)
        metrics = compute_metrics(y, preds)
        self.assertGreater(metrics["r2_score"], 0.75)

    def test_drift_detector_flags_december_shift(self):
        jan_clean = clean_dataframe(self.jan_df)
        dec_clean = clean_dataframe(self.dec_df)
        X = build_feature_matrix(jan_clean)
        y = jan_clean["price_lakhs"].to_numpy()
        model = HousePriceModel(alpha=1.0, model_version="v1").fit(X, y)

        report = check_drift(
            jan_clean,
            dec_clean,
            model,
            {"monitor": {"drift_threshold_pct": 15.0, "mape_alert_threshold": 18.0}},
        )
        self.assertTrue(report["retrain_needed"])
        self.assertEqual(report["status"], "ALERT_RETRAIN_NEEDED")


if __name__ == "__main__":
    unittest.main()
