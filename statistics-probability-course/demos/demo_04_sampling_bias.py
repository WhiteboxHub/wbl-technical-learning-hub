#!/usr/bin/env python3
"""Demo 3 / Topic 4: Sampling Bias Simulator (Front Row Poll & ML Churn Bias).

Purpose:
    Demonstrate why a non-random convenience sample (polling only the classroom front row,
    or training a churn model predominantly on Urban accounts) gives confident, wrong answers.

Usage:
    python3 demos/demo_04_sampling_bias.py
    python3 demos/demo_04_sampling_bias.py --scenario classroom
    python3 demos/demo_04_sampling_bias.py --scenario churn
    python3 demos/demo_04_sampling_bias.py --no-svg
"""

from __future__ import annotations

import argparse
import random
import statistics
from dataclasses import dataclass
from pathlib import Path

SVG_PATH = Path(__file__).resolve().parent / "output" / "sampling_bias_comparison.svg"


@dataclass(frozen=True)
class Student:
    row: int
    score: float
    ready: bool


def build_classroom(seed: int = 42) -> list[Student]:
    """Build 120 synthetic students across 6 classroom rows (20 per row)."""
    rng = random.Random(seed)
    students: list[Student] = []
    row_means = {1: 87.0, 2: 78.0, 3: 71.0, 4: 65.0, 5: 59.0, 6: 54.0}
    for row in range(1, 7):
        base = row_means[row]
        for _ in range(20):
            score = max(25.0, min(100.0, rng.gauss(base, 5.5)))
            students.append(Student(row=row, score=score, ready=score >= 75.0))
    return students


def summarize_group(label: str, group: list[Student]) -> tuple[float, float]:
    """Print mean readiness score and percent ready for a student group."""
    mean_score = statistics.fmean(s.score for s in group)
    ready_pct = (sum(1 for s in group if s.ready) / len(group)) * 100.0
    print(f"  {label:<32} | n={len(group):3d} | Mean Score={mean_score:5.1f}% | Ready={ready_pct:5.1f}%")
    return mean_score, ready_pct


def write_bias_svg(true_mean: float, front_mean: float, rand_mean: float, svg_path: Path) -> Path:
    """Create a horizontal bar chart SVG contrasting True vs Biased vs Random samples."""
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    w, h = 720, 220
    bars = [
        ("True Classroom (n=120)", true_mean, "#0f766e"),
        ("Front Row Only (n=20)", front_mean, "#dc2626"),
        ("Random Whole Room (n=20)", rand_mean, "#2563eb"),
    ]
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        '<rect width="100%" height="100%" fill="#f8fafc"/>',
        '<text x="360" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="bold" fill="#0f172a">'
        'Sampling Bias: Front-Row Convenience Poll vs. Random Whole-Room Poll</text>',
    ]
    for i, (label, val, color) in enumerate(bars):
        y = 55 + i * 50
        bw = (val / 100.0) * 400.0
        lines.append(f'<text x="20" y="{y + 20}" font-family="Arial, sans-serif" font-size="12" fill="#1e293b">{label}</text>')
        lines.append(f'<rect x="235" y="{y + 4}" width="{bw:.1f}" height="24" rx="4" fill="{color}" opacity="0.88"/>')
        lines.append(f'<text x="{245 + bw:.1f}" y="{y + 21}" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#0f172a">{val:.1f}%</text>')
    lines.append("</svg>")
    svg_path.write_text("\n".join(lines), encoding="utf-8")
    return svg_path


def run_classroom_scenario(seed: int = 42, write_svg: bool = True) -> None:
    rng = random.Random(seed)
    classroom = build_classroom(seed=seed)
    front_row = [s for s in classroom if s.row == 1]
    random_sample = rng.sample(classroom, 20)

    print("=== Demo 3: Sampling Bias (Classroom Poll) ===")
    print("Question: Did the class master today's statistics lesson?\n")
    true_m, _ = summarize_group("True Whole Classroom (Rows 1-6)", classroom)
    front_m, _ = summarize_group("Biased Sample (Front Row Only)", front_row)
    rand_m, _ = summarize_group("Random Sample (Whole Room)", random_sample)

    print(f"\n  Front-row bias error : {front_m - true_m:+.1f} percentage points (misleads the instructor!)")
    print(f"  Random sample error  : {rand_m - true_m:+.1f} percentage points (representative of the room)")

    if write_svg:
        out = write_bias_svg(true_m, front_m, rand_m, SVG_PATH)
        print(f"\n[Saved visual SVG plot] {out}")


def run_churn_scenario(seed: int = 42) -> None:
    rng = random.Random(seed)
    urban = [1 if i < 60 else 0 for i in range(1000)]     # 6.0% urban churn
    rural = [1 if i < 240 else 0 for i in range(1000)]    # 24.0% rural churn
    true_national = (sum(urban) + sum(rural)) / 2000.0 * 100.0

    biased_train = rng.sample(urban, 180) + rng.sample(rural, 20)
    biased_rate = sum(biased_train) / len(biased_train) * 100.0

    random_train = rng.sample(urban + rural, 200)
    random_rate = sum(random_train) / len(random_train) * 100.0

    print("\n=== ML Scenario: Churn Model Regional Sampling Bias ===")
    print(f"  True National Population (50% Urban / 50% Rural): {true_national:.1f}% churn")
    print(f"  Biased Training Sample   (90% Urban / 10% Rural): {biased_rate:.1f}% churn  <-- UNDERESTIMATES RISK!")
    print(f"  Random Balanced Sample   (n=200)                : {random_rate:.1f}% churn  <-- ACCURATE!")
    print("  Result: The biased churn model predicts 'almost nobody churns' and fails badly in rural regions.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Demo 3: Sampling Bias Simulator.")
    parser.add_argument("--scenario", choices=["classroom", "churn", "both"], default="both")
    parser.add_argument("--no-svg", action="store_true", help="Skip generating SVG plot.")
    args = parser.parse_args()

    if args.scenario in ("classroom", "both"):
        run_classroom_scenario(write_svg=not args.no_svg)
    if args.scenario in ("churn", "both"):
        run_churn_scenario()


if __name__ == "__main__":
    main()

