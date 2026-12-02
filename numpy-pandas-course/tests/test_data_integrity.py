"""Tests verifying deterministic messy datasets contain all intended lesson traps."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd

COURSE_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(COURSE_ROOT))

from data.generate_data import (
    build_customers_acquired,
    build_customers_main,
    build_sales_raw,
    build_sensor_logs,
    generate_all,
)


class TestDataIntegrity(unittest.TestCase):
    def test_sales_raw_traps(self) -> None:
        df = build_sales_raw()
        self.assertEqual(len(df), 22)
        self.assertGreaterEqual(df.duplicated().sum(), 2)
        self.assertTrue(df["unit_price"].astype(str).str.contains(r"\$").any())
        self.assertTrue((df["quantity"] == "N/A").any())
        self.assertTrue((df["order_date"] == "bad_date").any())
        self.assertGreater(df["discount_pct"].isna().sum(), 0)
        self.assertGreater(df["unit_price"].isna().sum(), 0)

    def test_customers_main_is_unique(self) -> None:
        df = build_customers_main()
        self.assertEqual(len(df), 10)
        self.assertFalse(df["customer_id"].duplicated().any())

    def test_customers_acquired_has_duplicate_key_trap(self) -> None:
        df = build_customers_acquired()
        self.assertEqual(len(df), 12)
        self.assertEqual(df["customer_id"].nunique(), 10)
        self.assertTrue(df["customer_id"].duplicated().any())

    def test_sensor_logs_has_sentinel_and_duplicates(self) -> None:
        df = build_sensor_logs()
        self.assertEqual(len(df), 10)
        self.assertTrue((df["temp_c"] == -999.0).any())
        self.assertTrue((df["humidity_pct"] == -999.0).any())
        self.assertEqual(df.duplicated().sum(), 1)

    def test_generate_all_writes_all_four_csvs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            written = generate_all(Path(tmp))
            self.assertEqual(
                set(written.keys()),
                {"sales_raw.csv", "customers_main.csv", "customers_acquired.csv", "sensor_logs.csv"},
            )
            for path in written.values():
                self.assertTrue(path.exists())
                loaded = pd.read_csv(path)
                self.assertGreater(len(loaded), 0)


if __name__ == "__main__":
    unittest.main()
