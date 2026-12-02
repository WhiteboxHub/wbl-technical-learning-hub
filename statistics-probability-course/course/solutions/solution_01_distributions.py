"""Instructor Reference Solution 1 — Distributions & Shapes (Topic 1).

Run directly from repository root:
    python3 course/solutions/solution_01_distributions.py
"""

from __future__ import annotations


def classify_distribution_shape(mean: float, median: float, p99: float, max_val: float) -> str:
    """Return 'normal', 'right_skewed', or 'heavy_tailed' from summary metrics."""
    if max_val >= median * 15 or max_val >= p99 * 3:
        return "heavy_tailed"
    if mean > median * 1.15:
        return "right_skewed"
    return "normal"


def recommend_ml_handling(shape: str) -> str:
    """Return concise ML engineering guidance matching the distribution shape."""
    notes = {
        "normal": "Symmetric bell: standard Z-score scaling and Mean behave cleanly.",
        "right_skewed": "Right tail pulls mean up: inspect median/percentiles or apply log transform.",
        "heavy_tailed": "Extreme spikes dominate: do not assume Gaussian limits; plan for tail risk.",
    }
    return notes.get(shape, "Inspect plot visually before modeling.")


def run_self_check() -> None:
    cases = [
        ((119.7, 119.7, 154.3, 176.3), "normal"),
        ((49.6, 42.2, 154.5, 211.6), "right_skewed"),
        ((16.3, 9.6, 98.4, 828.8), "heavy_tailed"),
    ]
    print("=== Solution 1 Check: Distribution Diagnostics ===")
    for (mean, median, p99, max_val), expected in cases:
        got = classify_distribution_shape(mean, median, p99, max_val)
        assert got == expected, f"Expected {expected}, got {got} for {(mean, median, p99, max_val)}"
        print(f"  [OK] Mean={mean}, Median={median}, Max={max_val} -> {got}")
        print(f"       ML guidance: {recommend_ml_handling(got)}")
    print("Solution 1 checks passed!")


if __name__ == "__main__":
    run_self_check()

