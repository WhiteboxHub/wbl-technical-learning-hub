"""Instructor Reference Solution 3 — Sampling Bias & Signal vs. Noise (Topics 4 & 5).

Run directly from repository root:
    python3 course/solutions/solution_03_sampling_and_signal.py
"""

from __future__ import annotations


def check_sampling_representativeness(
    sample_share_a: float,
    population_share_a: float,
    tolerance: float = 0.10,
) -> str:
    """Detect whether Group A's sample proportion mismatches the population."""
    gap = abs(sample_share_a - population_share_a)
    return "biased_sample" if gap > tolerance else "representative"


def evaluate_ab_observations(weekly_diffs: list[float], sample_size_per_group: int) -> str:
    """Classify A/B results as 'not_enough_evidence', 'noise', or 'signal'."""
    if sample_size_per_group < 100:
        return "not_enough_evidence"
    all_positive = all(d > 2.0 for d in weekly_diffs)
    all_negative = all(d < -2.0 for d in weekly_diffs)
    if len(weekly_diffs) >= 2 and (all_positive or all_negative):
        return "signal"
    return "noise"


def run_self_check() -> None:
    print("=== Solution 3 Check: Sampling Bias & Signal vs. Noise ===")
    assert check_sampling_representativeness(0.90, 0.50) == "biased_sample"
    assert check_sampling_representativeness(0.52, 0.50) == "representative"
    print("  [OK] Caught 90/10 regional churn sample bias vs 50/50 population.")

    assert evaluate_ab_observations([-10.0, 5.0, 0.0], sample_size_per_group=20) == "not_enough_evidence"
    assert evaluate_ab_observations([-1.2, -0.1, -0.8], sample_size_per_group=1000) == "noise"
    assert evaluate_ab_observations([6.9, 4.9, 5.7], sample_size_per_group=1000) == "signal"
    print("  [OK] Distinguished small-sample uncertainty, noise, and repeatable signal.")
    print("Solution 3 checks passed!")


if __name__ == "__main__":
    run_self_check()

