"""Unit tests for src/workshop_toolkit.py and exercise reference solutions."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

COURSE_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(COURSE_ROOT))

from data.generate_data import build_customers_acquired, build_sales_raw, build_sensor_logs
from exercises.solutions.reference_solutions import (
    solve_customer_merge,
    solve_sales_cleaning,
    solve_sensor_logs,
)
from src.workshop_toolkit import (
    benchmark_loop_vs_vectorized,
    broadcast_tier_adjustments,
    check_key_uniqueness,
    clean_sales_df,
    safe_merge_customers,
    summarize_sales,
)


class TestWorkshopToolkit(unittest.TestCase):
    def test_benchmark_loop_vs_vectorized(self) -> None:
        res = benchmark_loop_vs_vectorized(size=50_000)
        self.assertEqual(res["size"], 50_000.0)
        self.assertLess(res["max_diff"], 1e-9)
        self.assertGreater(res["loop_ms"], 0.0)
        self.assertGreater(res["vec_ms"], 0.0)

    def test_broadcasting_valid_and_invalid(self) -> None:
        base = np.array([[100.0, 200.0, 300.0], [150.0, 250.0, 350.0]])
        mult = np.array([1.0, 2.0, 0.5])
        out = broadcast_tier_adjustments(base, mult)
        self.assertEqual(out.shape, (2, 3))
        np.testing.assert_allclose(out[0], [100.0, 400.0, 150.0])

        with self.assertRaises(ValueError):
            broadcast_tier_adjustments(base, np.array([1.0, 2.0]))

    def test_clean_sales_df(self) -> None:
        raw = build_sales_raw()
        cleaned, report = clean_sales_df(raw)

        self.assertEqual(report["initial_rows"], 22)
        self.assertEqual(report["duplicates_removed"], 2)
        self.assertEqual(report["critical_rows_dropped"], 3)
        self.assertEqual(len(cleaned), 17)
        self.assertTrue(cleaned["region"].isin(["West", "East", "North", "South"]).all())
        self.assertTrue(cleaned["category"].isin(["Electronics", "Office", "Furniture"]).all())
        self.assertEqual(cleaned["discount_pct"].isna().sum(), 0)
        self.assertTrue(pd.api.types.is_numeric_dtype(cleaned["net_revenue"]))

    def test_safe_merge_prevents_row_explosion(self) -> None:
        sales_clean, _ = clean_sales_df(build_sales_raw())
        cust_acq = build_customers_acquired()

        dups = check_key_uniqueness(cust_acq, "customer_id")
        self.assertEqual(len(dups), 4)  # C001 x2, C003 x2

        naive = sales_clean.merge(cust_acq, on="customer_id", how="left")
        self.assertGreater(len(naive), len(sales_clean))

        with self.assertRaises(pd.errors.MergeError):
            safe_merge_customers(sales_clean, cust_acq, deduplicate_customers=False)

        fixed = safe_merge_customers(sales_clean, cust_acq, deduplicate_customers=True)
        self.assertEqual(len(fixed), len(sales_clean))
        self.assertAlmostEqual(fixed["net_revenue"].sum(), sales_clean["net_revenue"].sum(), places=2)

    def test_summarize_sales(self) -> None:
        sales_clean, _ = clean_sales_df(build_sales_raw())
        by_region, pivot = summarize_sales(sales_clean)
        self.assertEqual(set(by_region["region"]), {"West", "East", "North", "South"})
        self.assertAlmostEqual(by_region["total_revenue"].sum(), sales_clean["net_revenue"].sum(), places=2)
        self.assertAlmostEqual(pivot.to_numpy().sum(), sales_clean["net_revenue"].sum(), places=2)

    def test_reference_solutions(self) -> None:
        sales_clean = solve_sales_cleaning(build_sales_raw())
        self.assertEqual(len(sales_clean), 17)

        merged, by_segment = solve_customer_merge(sales_clean, build_customers_acquired())
        self.assertEqual(len(merged), 17)
        self.assertEqual(set(by_segment["segment"]), {"Enterprise", "Mid-Market", "SMB"})

        sensor_clean, zone_summary = solve_sensor_logs(build_sensor_logs())
        self.assertEqual(len(sensor_clean), 9)
        self.assertEqual((sensor_clean["temp_c"] == -999.0).sum(), 0)
        self.assertGreater(zone_summary["temp_c"].min(), 0.0)


if __name__ == "__main__":
    unittest.main()
