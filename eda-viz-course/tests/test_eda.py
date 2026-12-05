"""Unit tests for the EDA + Data Visualization course pipeline."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))

from anscombe_demo import compute_anscombe_stats, plot_anscombe
from clean_and_group import build_group_summary, clean_retail_orders
from eda_inspector import inspect_dataset
from eda_story_walkthrough import build_story_steps
from visualize_matplotlib import generate_matplotlib_charts
from visualize_seaborn import generate_seaborn_charts
from visualize_story import generate_story_charts


class TestEdaPipeline(unittest.TestCase):
    """End-to-end verification of inspection, cleaning, grouping, and plotting."""

    def test_eda_inspector_finds_missing_duplicates_and_outliers(self) -> None:
        summary = inspect_dataset(ROOT_DIR / "data" / "raw" / "retail_orders.csv")
        self.assertEqual(summary["rows"], 243)
        self.assertEqual(summary["duplicate_rows"], 3)
        self.assertGreater(sum(summary["missing_counts"].values()), 0)
        self.assertGreater(summary["outliers_iqr"]["total_amount"]["outlier_count"], 0)
        self.assertGreater(summary["outliers_iqr"]["delivery_days"]["outlier_count"], 0)

    def test_clean_and_group_removes_duplicates_and_imputes(self) -> None:
        raw_df = pd.read_csv(ROOT_DIR / "data" / "raw" / "retail_orders.csv")
        clean_df, audit = clean_retail_orders(raw_df)
        self.assertEqual(audit["duplicates_removed"], 3)
        self.assertEqual(audit["clean_rows"], 240)
        self.assertEqual(audit["missing_after_imputation"], 0)
        self.assertGreaterEqual(audit["outliers_flagged"], 2)

        group_summary = build_group_summary(clean_df, audit)
        self.assertEqual(len(group_summary["by_category"]), 4)
        self.assertEqual(len(group_summary["by_region"]), 4)
        self.assertGreater(len(group_summary["monthly_revenue"]), 0)

    def test_anscombe_quartet_has_matching_summary_stats(self) -> None:
        stats = compute_anscombe_stats(ROOT_DIR / "data" / "raw" / "anscombe_quartet.csv")
        self.assertEqual(set(stats.keys()), {"I", "II", "III", "IV"})
        for ds_stats in stats.values():
            self.assertEqual(ds_stats["count"], 11)
            self.assertAlmostEqual(ds_stats["x_mean"], 9.0, places=1)
            self.assertAlmostEqual(ds_stats["y_mean"], 7.5, places=1)
            self.assertAlmostEqual(ds_stats["corr_xy"], 0.816, places=2)

    def test_chart_generators_produce_non_empty_pngs(self) -> None:
        raw_df = pd.read_csv(ROOT_DIR / "data" / "raw" / "retail_orders.csv")
        clean_df, _ = clean_retail_orders(raw_df)
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            clean_csv = tmp / "clean_orders.csv"
            clean_df.to_csv(clean_csv, index=False)

            mpl_paths = generate_matplotlib_charts(clean_csv=clean_csv, out_dir=tmp)
            sns_paths = generate_seaborn_charts(clean_csv=clean_csv, out_dir=tmp)
            story_paths = generate_story_charts(clean_csv=clean_csv, out_dir=tmp)
            anscombe_path = plot_anscombe(
                csv_path=ROOT_DIR / "data" / "raw" / "anscombe_quartet.csv",
                out_path=tmp / "anscombe.png",
            )

            all_paths = [*mpl_paths, *sns_paths, *story_paths, anscombe_path]
            self.assertEqual(len(all_paths), 12)
            for p in all_paths:
                self.assertTrue(p.exists(), f"Missing chart: {p}")
                self.assertGreater(p.stat().st_size, 1000, f"Empty chart: {p}")

            steps = build_story_steps(clean_csv=clean_csv)
            self.assertEqual(len(steps), 5)


if __name__ == "__main__":
    unittest.main()
