"""Student Lab 3 — Sampling Bias & Signal vs. Noise (Topics 4 & 5).

Goal:
    1. Detect when a sample subgroup share diverges from the true population share.
    2. Distinguish 'not_enough_evidence', 'noise', and 'signal' across repeated weeks.

Test your work:
    python3 exercises/exercise_03_sampling_and_signal.py
"""

from __future__ import annotations


def check_sampling_representativeness(
    sample_share_a: float,
    population_share_a: float,
    tolerance: float = 0.10,
) -> str:
    """Detect whether Group A's sample proportion mismatches the population.

    Return 'biased_sample' if abs(sample_share_a - population_share_a) > tolerance,
    otherwise return 'representative'.
    """
    # TODO: Compare the absolute gap against tolerance and return the status string.
    raise NotImplementedError("TODO: Implement check_sampling_representativeness")


def evaluate_ab_observations(weekly_diffs: list[float], sample_size_per_group: int) -> str:
    """Classify A/B results as 'not_enough_evidence', 'noise', or 'signal'.

    Rules:
        1. If sample_size_per_group < 100 -> return 'not_enough_evidence'.
        2. If len(weekly_diffs) >= 2 and either every difference is > 2.0 OR
           every difference is < -2.0 -> return 'signal'.
        3. Otherwise -> return 'noise'.
    """
    # TODO: Implement the three-way decision logic for experimental observations.
    raise NotImplementedError("TODO: Implement evaluate_ab_observations")


def run_self_check() -> None:
    print("=== Exercise 3 Self-Check: Sampling Bias & Signal vs. Noise ===")
    assert check_sampling_representativeness(0.90, 0.50) == "biased_sample"
    assert check_sampling_representativeness(0.52, 0.50) == "representative"
    print("  [OK] Caught 90/10 regional churn sample bias vs 50/50 population.")

    assert evaluate_ab_observations([-10.0, 5.0, 0.0], sample_size_per_group=20) == "not_enough_evidence"
    assert evaluate_ab_observations([-1.2, -0.1, -0.8], sample_size_per_group=1000) == "noise"
    assert evaluate_ab_observations([6.9, 4.9, 5.7], sample_size_per_group=1000) == "signal"
    print("  [OK] Distinguished small-sample uncertainty, noise, and repeatable signal.")
    print("Exercise 3 checks passed!")


if __name__ == "__main__":
    run_self_check()
