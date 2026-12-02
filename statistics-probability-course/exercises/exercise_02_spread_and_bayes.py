"""Student Lab 2 — Spread & Bayes Natural-Frequency Calculator (Topics 2 & 3).

Goal:
    1. Implement `compare_spread` using Python's built-in `statistics` module.
    2. Implement `bayes_posterior_out_of_10k` using natural frequencies (counts out
       of 10,000 cases) without hardcoding answers.

Test your work:
    python3 exercises/exercise_02_spread_and_bayes.py
"""

from __future__ import annotations

import statistics


def compare_spread(values_a: list[float], values_b: list[float]) -> dict[str, dict[str, float]]:
    """Compute mean, median, variance, and std_dev for two datasets.

    Return structure:
        {
            "a": {"mean": ..., "median": ..., "variance": ..., "std_dev": ...},
            "b": {"mean": ..., "median": ..., "variance": ..., "std_dev": ...},
        }

    Hint: `statistics.fmean`, `statistics.median`, `statistics.pvariance`, `statistics.pstdev`.
    """
    # TODO: Compute and return the summary dictionary for both "a" and "b".
    raise NotImplementedError("TODO: Implement compare_spread")


def bayes_posterior_out_of_10k(base_rate: float, sensitivity: float, false_positive_rate: float) -> float:
    """Calculate P(Event | Positive Signal) via 10,000-case natural counts.

    Steps:
        1. Start with population = 10_000.0.
        2. Split into real_cases = population * base_rate and non_cases = population - real_cases.
        3. Compute true_positives = real_cases * sensitivity and
           false_positives = non_cases * false_positive_rate.
        4. Return true_positives / (true_positives + false_positives) (or 0.0 if denominator is 0).
    """
    # TODO: Compute the exact natural-frequency posterior probability.
    raise NotImplementedError("TODO: Implement bayes_posterior_out_of_10k")


def run_self_check() -> None:
    print("=== Exercise 2 Self-Check: Spread & Bayes ===")
    a = [18.0, 19.0, 20.0, 20.0, 20.0, 21.0, 22.0]
    b = [2.0, 5.0, 10.0, 20.0, 30.0, 35.0, 38.0]
    spread = compare_spread(a, b)
    assert abs(spread["a"]["mean"] - spread["b"]["mean"]) < 1e-9
    assert spread["b"]["std_dev"] > spread["a"]["std_dev"] * 5
    print(f"  [OK] Equal means ({spread['a']['mean']:.1f}), StdDev differs: A={spread['a']['std_dev']:.2f} vs B={spread['b']['std_dev']:.2f}")

    med_posterior = bayes_posterior_out_of_10k(0.01, 0.95, 405.0 / 9900.0)
    assert abs(med_posterior - 0.19) < 0.005
    print(f"  [OK] Rare disease positive odds: {med_posterior * 100:.2f}%")

    fraud_posterior = bayes_posterior_out_of_10k(0.002, 0.90, 0.02)
    assert abs(fraud_posterior - 0.0827) < 0.005
    print(f"  [OK] Fraud alert odds: {fraud_posterior * 100:.2f}%")
    print("Exercise 2 checks passed!")


if __name__ == "__main__":
    run_self_check()
