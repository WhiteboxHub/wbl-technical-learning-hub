"""Fault injector for Module 4 (Consolidation & Fault Clinic)."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import pandas as pd

COURSE_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = COURSE_ROOT / "data" / "raw"
FAULT_STATE = COURSE_ROOT / ".fault_state.json"


def record_fault(name: str) -> None:
    FAULT_STATE.write_text(json.dumps({"active_fault": name}, indent=2), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Inject a data fault for Module 4 diagnosis.")
    parser.add_argument("fault", choices=["duplicate-keys", "string-prices", "nan-spike"])
    args = parser.parse_args()

    if args.fault == "duplicate-keys":
        path = RAW_DIR / "customers_acquired.csv"
        df = pd.read_csv(path)
        extra = df.head(4).copy()
        extra["legacy_system"] = "Injected-Mirror-DB"
        pd.concat([df, extra], ignore_index=True).to_csv(path, index=False)
        record_fault(args.fault)
        print("fault injected: duplicate-keys (run demo3_broken_join.py to observe row explosion)")
        return 0

    if args.fault == "string-prices":
        path = RAW_DIR / "sales_raw.csv"
        df = pd.read_csv(path, dtype=str)
        df.loc[df.index[:5], "unit_price"] = "USD " + df.loc[df.index[:5], "unit_price"].fillna("50.00")
        df.to_csv(path, index=False)
        record_fault(args.fault)
        print("fault injected: string-prices (prefixed 'USD ' breaks naive '$' stripping)")
        return 0

    if args.fault == "nan-spike":
        path = RAW_DIR / "sales_raw.csv"
        df = pd.read_csv(path, dtype=str)
        df.loc[df.index[::2], "discount_pct"] = None
        df.loc[df.index[:8], "unit_price"] = None
        df.to_csv(path, index=False)
        record_fault(args.fault)
        print("fault injected: nan-spike (40%+ missing unit_price & discount_pct; check dropna impact)")
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
