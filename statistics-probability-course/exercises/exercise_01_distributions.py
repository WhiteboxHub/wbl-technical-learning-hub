"""Student Lab 1 — Distributions & Shapes (Topic 1).

Goal:
    Implement the two functions below so you can distinguish Normal,
    Right-Skewed, and Heavy-Tailed distributions from summary metrics and map
    each shape to ML handling.

Test your work:
    python3 exercises/exercise_01_distributions.py
"""

from __future__ import annotations


def classify_distribution_shape(mean: float, median: float, p99: float, max_val: float) -> str:
    """Return 'normal', 'right_skewed', or 'heavy_tailed' from summary metrics.

    Hints:
        1. Extreme spike check first: if max_val >= median * 15 or max_val >= p99 * 3,
           the tail spikes dominate -> return 'heavy_tailed'.
        2. Right-skew check next: if mean > median * 1.15, the right tail is pulling
           the mean upward -> return 'right_skewed'.
        3. Otherwise -> return 'normal'.
    """
    # TODO: Replace NotImplementedError with your classification rules.
    raise NotImplementedError("TODO: Implement classify_distribution_shape")


def recommend_ml_handling(shape: str) -> str:
    """Return concise ML engineering guidance matching the distribution shape.

    Expected keys: 'normal', 'right_skewed', 'heavy_tailed'.
    Return a helpful sentence explaining what to do (or watch out for) in ML
    for each shape, and a sensible fallback message if an unknown shape is passed.
    """
    # TODO: Map 'normal', 'right_skewed', and 'heavy_tailed' to plain-English ML advice.
    raise NotImplementedError("TODO: Implement recommend_ml_handling")


def run_self_check() -> None:
    cases = [
        ((119.7, 119.7, 154.3, 176.3), "normal"),
        ((49.6, 42.2, 154.5, 211.6), "right_skewed"),
        ((16.3, 9.6, 98.4, 828.8), "heavy_tailed"),
    ]
    print("=== Exercise 1 Self-Check: Distribution Diagnostics ===")
    for (mean, median, p99, max_val), expected in cases:
        got = classify_distribution_shape(mean, median, p99, max_val)
        assert got == expected, f"Expected {expected}, got {got} for {(mean, median, p99, max_val)}"
        advice = recommend_ml_handling(got)
        assert isinstance(advice, str) and len(advice.strip()) > 10, "Return meaningful ML advice."
        print(f"  [OK] Mean={mean}, Median={median}, Max={max_val} -> {got}")
        print(f"       ML guidance: {advice}")
    print("Exercise 1 checks passed!")


if __name__ == "__main__":
    run_self_check()
