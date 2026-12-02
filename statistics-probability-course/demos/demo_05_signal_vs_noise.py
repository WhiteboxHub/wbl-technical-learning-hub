#!/usr/bin/env python3
"""Topic 5 Demo: Hypothesis Thinking — Signal vs. Noise.

Purpose:
    Show visually and numerically why small samples produce misleading streaks
    (random noise) and why larger, consistent evidence is needed before acting
    on an A/B test or weather-forecast claim — without advanced formula procedures.

Usage:
    python3 demos/demo_05_signal_vs_noise.py
"""

from __future__ import annotations

import random


def simulate_ab_test(rate_a: float, rate_b: float, n_per_group: int, rng: random.Random) -> tuple[float, float]:
    """Simulate two checkout variants and return observed conversion rates."""
    conv_a = sum(1 for _ in range(n_per_group) if rng.random() < rate_a)
    conv_b = sum(1 for _ in range(n_per_group) if rng.random() < rate_b)
    return conv_a / n_per_group, conv_b / n_per_group


def main() -> None:
    rng = random.Random(7)

    print("=== Topic 5 Demo: Hypothesis Thinking — Signal vs. Noise ===\n")

    # Part 1: Pure noise in small vs. large A/B checkout test (true rates are EQUAL: 10% vs 10%)
    print("1. A/B Checkout Page Trap (True Reality: Version A = 10%, Version B = 10% -> NO difference!)")
    print("   Small sample (n=20 visitors each) — 5 separate mornings:")
    for morning in range(1, 6):
        obs_a, obs_b = simulate_ab_test(0.10, 0.10, 20, rng)
        diff = (obs_b - obs_a) * 100
        verdict = "Looks like a huge winner!" if abs(diff) >= 10 else "Close"
        print(f"     Morning {morning}: A={obs_a*100:5.1f}% | B={obs_b*100:5.1f}% | Diff={diff:+5.1f} pts  [{verdict}]")

    print("\n   Larger sample (n=1,000 visitors each) — same EQUAL reality:")
    for week in range(1, 4):
        obs_a, obs_b = simulate_ab_test(0.10, 0.10, 1000, rng)
        diff = (obs_b - obs_a) * 100
        print(f"     Week {week}   : A={obs_a*100:5.1f}% | B={obs_b*100:5.1f}% | Diff={diff:+5.1f} pts  [Noise shrinks!]")

    # Part 2: True Signal (Version A = 10%, Version B = 16%)
    print("\n2. Real Signal (True Reality: Version A = 10%, Version B = 16% -> B is genuinely better)")
    for week in range(1, 4):
        obs_a, obs_b = simulate_ab_test(0.10, 0.16, 1000, rng)
        diff = (obs_b - obs_a) * 100
        print(f"     Week {week}   : A={obs_a*100:5.1f}% | B={obs_b*100:5.1f}% | Diff={diff:+5.1f} pts  [Consistent signal!]")

    print("\nTakeaway:")
    print("  - One lucky morning (n=20) is an OBSERVATION, not EVIDENCE.")
    print("  - Noise swings wildly at small sample sizes; true signal stays consistent as evidence grows.")


if __name__ == "__main__":
    main()

