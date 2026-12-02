"""Smoke test for the NumPy + Pandas Workshop course."""

from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

COURSE_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(COURSE_ROOT))

from src.workshop_toolkit import clean_sales_df, safe_merge_customers, summarize_sales


def check(label: str, ok: bool, detail: str = "") -> bool:
    status = "PASS" if ok else "FAIL"
    suffix = f" ({detail})" if detail else ""
    print(f"{status}  {label}{suffix}")
    return ok


def main() -> int:
    passed = True

    passed &= check("numpy imported", True, np.__version__)
    passed &= check("pandas imported", True, pd.__version__)

    raw_dir = COURSE_ROOT / "data" / "raw"
    required_files = [
        "sales_raw.csv",
        "customers_main.csv",
        "customers_acquired.csv",
        "sensor_logs.csv",
    ]
    for fname in required_files:
        fpath = raw_dir / fname
        passed &= check(f"dataset {fname} exists", fpath.exists())

    if not passed:
        print("\nSOME CHECKS FAILED")
        return 1

    sales_raw = pd.read_csv(raw_dir / "sales_raw.csv", dtype=str)
    cust_acq = pd.read_csv(raw_dir / "customers_acquired.csv")
    passed &= check("sales_raw has expected dirty duplicates", sales_raw.duplicated().sum() >= 2, f"{sales_raw.duplicated().sum()} dups")
    passed &= check("customers_acquired has duplicate-key trap", cust_acq["customer_id"].duplicated().sum() >= 2, f"{cust_acq['customer_id'].duplicated().sum()} dup keys")

    clean_df, _ = clean_sales_df(sales_raw)
    merged = safe_merge_customers(clean_df, cust_acq)
    by_region, pivot = summarize_sales(merged)
    passed &= check("clean -> safe_merge -> summarize pipeline", len(merged) == len(clean_df) and not by_region.empty and not pivot.empty, f"{len(merged)} rows, {len(by_region)} regions")

    demos = [
        "demos/demo1_timing_race.py",
        "demos/demo2_dirty_csv_cleaning.py",
        "demos/demo3_broken_join.py",
        "demos/demo4_groupby_pivot.py",
    ]
    for demo in demos:
        t0 = time.perf_counter()
        res = subprocess.run([sys.executable, str(COURSE_ROOT / demo)], capture_output=True, text=True)
        elapsed = time.perf_counter() - t0
        passed &= check(f"demo {demo}", res.returncode == 0 and elapsed < 10.0, f"{elapsed:.2f}s")
        if res.returncode != 0:
            print(res.stderr)

    print()
    if passed:
        print("ALL CHECKS PASSED")
        return 0
    print("SOME CHECKS FAILED")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
