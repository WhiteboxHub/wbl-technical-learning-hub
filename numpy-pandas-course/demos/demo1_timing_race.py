"""Demo 1: NumPy Power Tool — Loop vs. Vectorised Timing Race & Broadcasting.

Story anchor: NumPy is the power tool in the workshop.
Run:
    python demos/demo1_timing_race.py
Deliberate live variations:
    python demos/demo1_timing_race.py --size 2000000
    python demos/demo1_timing_race.py --bad-shape
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np

COURSE_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(COURSE_ROOT))

from src.workshop_toolkit import benchmark_loop_vs_vectorized, broadcast_tier_adjustments


def main() -> int:
    parser = argparse.ArgumentParser(description="Demo 1: Loop vs Vectorised race and broadcasting.")
    parser.add_argument("--size", type=int, default=200_000, help="Number of prices to process (default: 200000)")
    parser.add_argument("--bad-shape", action="store_true", help="Trigger a deliberate broadcasting shape mismatch")
    args = parser.parse_args()

    print("=" * 64)
    print("DEMO 1: THE POWER TOOL — LOOP vs. VECTORISED + BROADCASTING")
    print("=" * 64)

    res = benchmark_loop_vs_vectorized(size=args.size)
    print(f"\n[1] Timing Race (N = {int(res['size']):,} prices)")
    print(f"    Python for-loop : {res['loop_ms']:8.2f} ms")
    print(f"    NumPy vectorised: {res['vec_ms']:8.2f} ms")
    print(f"    Speedup         : {res['speedup']:8.1f}x faster")
    print(f"    Max numerical diff: {res['max_diff']:.2e} (identical math)")

    print("\n[2] Broadcasting: 2D Store x Category Matrix + 1D Region Multipliers")
    base_prices = np.array([
        [100.0, 200.0, 300.0],
        [150.0, 250.0, 350.0],
    ])
    print(f"    base_prices shape       : {base_prices.shape}")

    if args.bad_shape:
        bad_mult = np.array([1.05, 1.10])
        print(f"    region_multipliers shape: {bad_mult.shape}  <-- DELIBERATE MISMATCH")
        try:
            _ = broadcast_tier_adjustments(base_prices, bad_mult)
        except ValueError as exc:
            print(f"    Caught expected ValueError: {exc}")
            print("    Lesson: trailing dimensions must match or equal 1!")
            return 0

    good_mult = np.array([1.05, 1.10, 0.95])
    adjusted = broadcast_tier_adjustments(base_prices, good_mult)
    print(f"    region_multipliers shape: {good_mult.shape} -> stretched to (2, 3)")
    print("    Adjusted prices:\n", adjusted)
    print("\nTip: Re-run with --size 2000000 or --bad-shape to show live variations.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
