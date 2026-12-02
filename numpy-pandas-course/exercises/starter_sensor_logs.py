"""Exercise 3 (Stretch — Sensor Logs Scenario): Clean Warehouse Sensor Logs.

Run:
    python exercises/starter_sensor_logs.py
Complete every TODO below so all assertions at the bottom pass.
"""

from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd

COURSE_ROOT = Path(__file__).resolve().parent.parent


def clean_sensor_logs(raw_df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    df = raw_df.copy()

    # TODO 1: Normalize zone text (strip whitespace, Title Case like 'Cold-Storage').

    # TODO 2: Drop exact duplicate rows.

    # TODO 3: Replace sentinel -999.0 in temp_c and humidity_pct with np.nan.

    # TODO 4: Documented decision: keep rows with partial sensor readings,
    #         and compute mean temp_c and mean humidity_pct per zone using groupby.
    zone_summary = pd.DataFrame()
    return df, zone_summary


if __name__ == "__main__":
    raw = pd.read_csv(COURSE_ROOT / "data" / "raw" / "sensor_logs.csv")
    cleaned, summary = clean_sensor_logs(raw)

    assert len(cleaned) == 9, f"Expected 9 deduplicated sensor rows, got {len(cleaned)}"
    assert (cleaned["temp_c"] == -999.0).sum() == 0, "Sentinel -999.0 still in temp_c!"
    assert (cleaned["humidity_pct"] == -999.0).sum() == 0, "Sentinel -999.0 still in humidity_pct!"
    assert not summary.empty and summary["temp_c"].min() > 0, "Summary mean temp_c corrupted by sentinel!"
    print("PASS: starter_sensor_logs.py completed!\n", summary.to_string(index=False))
