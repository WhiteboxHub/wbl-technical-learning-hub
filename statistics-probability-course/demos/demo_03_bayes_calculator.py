#!/usr/bin/env python3
"""Demo 2 / Topic 3: Step-by-Step Bayes Calculator (Natural Frequencies).

Purpose:
    Demonstrate Bayes' Theorem without intimidating formulas first by walking
    through counts out of 10,000 cases for Medical Screening and ML Fraud Alerts.

Usage:
    python3 demos/demo_03_bayes_calculator.py --scenario medical
    python3 demos/demo_03_bayes_calculator.py --scenario pdf
    python3 demos/demo_03_bayes_calculator.py --scenario fraud
    python3 demos/demo_03_bayes_calculator.py --prior 0.05 --sensitivity 0.95 --fpr 0.05
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass


@dataclass(frozen=True)
class BayesScenario:
    name: str
    event_label: str
    signal_label: str
    prior: float
    sensitivity: float
    false_positive_rate: float
    population: int = 10_000


SCENARIOS: dict[str, BayesScenario] = {
    "medical": BayesScenario(
        name="Medical Screening Test (Rare Disease)",
        event_label="Has Disease",
        signal_label="Tests Positive",
        prior=0.01,          # 1% base rate (100 in 10,000)
        sensitivity=0.95,    # P(Positive | Disease) = 95%
        false_positive_rate=0.0409,  # Overall P(+) ~= 5% -> yields 19% posterior
    ),
    "pdf": BayesScenario(
        name="Course Slide Medical Example (Exact P(+)=0.05)",
        event_label="Has Disease (A)",
        signal_label="Tests Positive (B)",
        prior=0.01,
        sensitivity=0.95,
        false_positive_rate=(0.05 - 0.95 * 0.01) / 0.99,
    ),
    "fraud": BayesScenario(
        name="ML Fraud Screening (Imbalanced Transactions)",
        event_label="Actual Fraud",
        signal_label="Fraud Alert Triggered",
        prior=0.002,         # 0.2% of transactions are fraudulent (20 in 10,000)
        sensitivity=0.90,    # Model catches 90% of fraud
        false_positive_rate=0.02,  # 2% false alarm rate on legitimate traffic
    ),
}


def choose_natural_population(base_population: int, prior: float, max_scale: int = 1000) -> int:
    """Scale base population by powers of 10 when needed so prior yields whole cases."""
    pop = base_population
    scale = 1
    while abs(pop * prior - round(pop * prior)) > 1e-9 and scale < max_scale:
        pop *= 10
        scale *= 10
    return pop


def _format_count(value: float) -> str:
    """Format natural-frequency counts cleanly as whole integers or decimals."""
    if abs(value - round(value)) <= 1e-9:
        return f"{round(value):,}"
    return f"{value:,.2f}".rstrip("0").rstrip(".")


def _format_pct(prob: float) -> str:
    """Format probabilities as percentages without truncating fine priors like 0.125%."""
    pct = prob * 100.0
    if abs(pct - round(pct, 2)) <= 1e-9:
        return f"{pct:.2f}%"
    return f"{pct:.4f}".rstrip("0").rstrip(".") + "%"


def compute_bayes(scenario: BayesScenario) -> dict[str, float]:
    """Compute step-by-step Bayesian update and exact natural frequencies."""
    p_event = scenario.prior
    p_no_event = 1.0 - p_event
    p_pos_given_event = scenario.sensitivity
    p_pos_given_no_event = scenario.false_positive_rate

    true_positive_joint = p_pos_given_event * p_event
    false_positive_joint = p_pos_given_no_event * p_no_event
    p_signal = true_positive_joint + false_positive_joint
    posterior = true_positive_joint / p_signal if p_signal > 0 else 0.0

    pop = choose_natural_population(scenario.population, p_event)
    # Use exact population products so natural-frequency ratios always agree with posterior.
    actual_positives = pop * p_event
    actual_negatives = pop * p_no_event
    tp_count = actual_positives * p_pos_given_event
    fp_count = actual_negatives * p_pos_given_no_event
    total_alerts = tp_count + fp_count

    return {
        "population": float(pop),
        "prior": p_event,
        "sensitivity": p_pos_given_event,
        "fpr": p_pos_given_no_event,
        "p_signal": p_signal,
        "posterior": posterior,
        "actual_positives": actual_positives,
        "actual_negatives": actual_negatives,
        "tp_count": tp_count,
        "fp_count": fp_count,
        "total_alerts": total_alerts,
    }


def print_bayes_breakdown(scenario: BayesScenario) -> None:
    """Print human-friendly step-by-step Bayes explanation."""
    res = compute_bayes(scenario)
    pop = int(res["population"])

    print(f"=== Demo 2: Step-by-Step Bayes Calculator — {scenario.name} ===")
    print(f"Question: Given '{scenario.signal_label}', what is the true chance of '{scenario.event_label}'?\n")

    print("Step 1 — Starting Odds (Prior / Base Rate):")
    if pop != scenario.population:
        print(f"  (Scaled population from {scenario.population:,} to {pop:,} so the base rate represents whole cases.)")
    print(
        f"  Out of {pop:,} cases, only {_format_pct(res['prior'])} "
        f"({_format_count(res['actual_positives'])}) are '{scenario.event_label}'."
    )
    print(
        f"  The remaining {_format_pct(1.0 - res['prior'])} "
        f"({_format_count(res['actual_negatives'])}) are NOT '{scenario.event_label}'.\n"
    )

    print("Step 2 — Apply Test / Model Accuracy to Both Groups:")
    print(
        f"  True Positives  (caught real cases) : {res['tp_count']:8.2f}  "
        f"({_format_pct(res['sensitivity'])} of {_format_count(res['actual_positives'])})"
    )
    print(
        f"  False Positives (false alarms)      : {res['fp_count']:8.2f}  "
        f"({_format_pct(res['fpr'])} of {_format_count(res['actual_negatives'])})"
    )
    print(f"  Total Positive Signals              : {res['total_alerts']:8.2f}  (P(Signal) = {res['p_signal']:.6f})\n")

    print("Step 3 — Update Your Belief (Bayes' Theorem):")
    print("  P(Event | Signal) = True Positives / Total Positive Signals")
    print(f"                    = {res['tp_count']:.2f} / {res['total_alerts']:.2f}")
    print(f"                    = {res['posterior']:.4f}  ({_format_pct(res['posterior'])})\n")

    print("Step 4 — Plain-English Takeaway:")
    print(
        f"  Even with {_format_pct(res['sensitivity'])} accuracy on positive cases, "
        f"a positive result only means a {_format_pct(res['posterior'])} chance — "
        f"because the {_format_pct(1.0 - res['prior'])} negative majority generates {_format_count(res['fp_count'])} false alarms!"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Demo 2: Step-by-step Bayes Calculator.")
    parser.add_argument("--scenario", choices=list(SCENARIOS), default="medical", help="Preset scenario to explain.")
    parser.add_argument("--prior", type=float, default=None, help="Custom base rate between 0 and 1 (e.g., 0.01).")
    parser.add_argument("--sensitivity", type=float, default=None, help="Custom sensitivity P(+|Event) between 0 and 1.")
    parser.add_argument("--fpr", type=float, default=None, help="Custom false positive rate P(+|No Event) between 0 and 1.")
    args = parser.parse_args()

    scenario = SCENARIOS[args.scenario]
    if args.prior is not None or args.sensitivity is not None or args.fpr is not None:
        prior = scenario.prior if args.prior is None else args.prior
        sens = scenario.sensitivity if args.sensitivity is None else args.sensitivity
        fpr = scenario.false_positive_rate if args.fpr is None else args.fpr
        if not (0.0 < prior < 1.0 and 0.0 <= sens <= 1.0 and 0.0 <= fpr <= 1.0):
            raise SystemExit("Error: Probabilities must be between 0 and 1 (e.g., use 0.01 for 1%).")
        scenario = BayesScenario(
            name=f"Custom What-If ({scenario.name})",
            event_label=scenario.event_label,
            signal_label=scenario.signal_label,
            prior=prior,
            sensitivity=sens,
            false_positive_rate=fpr,
        )

    print_bayes_breakdown(scenario)


if __name__ == "__main__":
    main()

