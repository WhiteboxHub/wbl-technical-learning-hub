"""Instructor Reference Solution 2 — Spread & Bayes Calculator (Topics 2 & 3).

Run directly from repository root:
    python3 course/solutions/solution_02_spread_and_bayes.py
"""

from __future__ import annotations

import statistics


def compare_spread(values_a: list[float], values_b: list[float]) -> dict[str, dict[str, float]]:
    """Compute mean, median, variance, and std_dev for two datasets."""
    return {
        "a": {
            "mean": statistics.fmean(values_a),
            "median": statistics.median(values_a),
            "variance": statistics.pvariance(values_a),
            "std_dev": statistics.pstdev(values_a),
        },
        "b": {
            "mean": statistics.fmean(values_b),
            "median": statistics.median(values_b),
            "variance": statistics.pvariance(values_b),
            "std_dev": statistics.pstdev(values_b),
        },
    }


def bayes_posterior_out_of_10k(base_rate: float, sensitivity: float, false_positive_rate: float) -> float:
    """Calculate P(Event | Positive Signal) via 10,000-case natural counts."""
    population = 10_000.0
    real_cases = population * base_rate
    non_cases = population - real_cases

    true_positives = real_cases * sensitivity
    false_positives = non_cases * false_positive_rate
    total_positives = true_positives + false_positives
    return true_positives / total_positives if total_positives > 0 else 0.0


def run_self_check() -> None:
    print("=== Solution 2 Check: Spread & Bayes ===")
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
    print("Solution 2 checks passed!")


if __name__ == "__main__":
    run_self_check()

