#!/usr/bin/env python3
"""Topic 2 Demo: Same Mean, Different Variance & Spread.

Purpose:
    Prove numerically and visually that two datasets with the exact same Mean (20.0)
    and Median (20.0) can behave completely differently due to spread, plus show how
    a single extreme outlier distorts the Mean.

Usage:
    python3 demos/demo_02_mean_variance_spread.py
    python3 demos/demo_02_mean_variance_spread.py --no-svg
"""

from __future__ import annotations

import argparse
import statistics
from pathlib import Path

SVG_PATH = Path(__file__).resolve().parent / "output" / "same_mean_different_spread.svg"


def compute_spread_metrics(values: list[float]) -> dict[str, float]:
    """Compute center and spread metrics for a list of numeric values."""
    return {
        "mean": statistics.fmean(values),
        "median": statistics.median(values),
        "min": min(values),
        "max": max(values),
        "range": max(values) - min(values),
        "variance": statistics.pvariance(values),
        "std_dev": statistics.pstdev(values),
    }


def ascii_number_line(label: str, values: list[float], width: int = 40) -> str:
    """Render values onto a shared 0..40 ASCII ruler."""
    line = ["."] * (width + 1)
    for v in values:
        pos = max(0, min(width, int(round(v))))
        line[pos] = "#" if pos == 20 else "*"
    return f"  {label:<17} 0 |{''.join(line)}| 40   values={[int(x) for x in values]}"


def write_spread_svg(a: list[float], b: list[float], svg_path: Path) -> Path:
    """Generate SVG dot comparison showing identical means with different spread."""
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    w, h = 760, 230
    ma, mb = compute_spread_metrics(a), compute_spread_metrics(b)

    def x_pos(val: float) -> float:
        return 90.0 + (val / 40.0) * 620.0

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        '<rect width="100%" height="100%" fill="#f8fafc"/>',
        '<text x="380" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="bold" fill="#0f172a">'
        'Same Mean (20.0), Totally Different Spread</text>',
        f'<line x1="{x_pos(20):.1f}" y1="48" x2="{x_pos(20):.1f}" y2="195" stroke="#64748b" stroke-dasharray="4 4"/>',
        f'<text x="{x_pos(20):.1f}" y="212" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" fill="#475569">Mean = 20.0</text>',
        '<line x1="90" y1="88" x2="710" y2="88" stroke="#cbd5e1" stroke-width="2"/>',
        '<line x1="90" y1="152" x2="710" y2="152" stroke="#cbd5e1" stroke-width="2"/>',
        f'<text x="20" y="82" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#2563eb">Model A (Steady)</text>',
        f'<text x="20" y="98" font-family="Arial, sans-serif" font-size="10" fill="#475569">Std={ma["std_dev"]:.2f}</text>',
        f'<text x="20" y="146" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#dc2626">Model B (Erratic)</text>',
        f'<text x="20" y="162" font-family="Arial, sans-serif" font-size="10" fill="#475569">Std={mb["std_dev"]:.2f}</text>',
    ]

    for val in a:
        lines.append(f'<circle cx="{x_pos(val):.1f}" cy="88" r="6" fill="#2563eb" opacity="0.85"/>')
    for val in b:
        lines.append(f'<circle cx="{x_pos(val):.1f}" cy="152" r="6" fill="#dc2626" opacity="0.85"/>')

    lines.append("</svg>")
    svg_path.write_text("\n".join(lines), encoding="utf-8")
    return svg_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Demo 2: Compare two datasets with the same mean but different variance.")
    parser.add_argument("--no-svg", action="store_true", help="Skip generating the SVG dot plot.")
    args = parser.parse_args()

    model_a = [18.0, 19.0, 20.0, 20.0, 20.0, 21.0, 22.0]
    model_b = [2.0, 5.0, 10.0, 20.0, 30.0, 35.0, 38.0]

    print("=== Topic 2 Demo: Same Mean, Different Variance & Spread ===")
    print("Scenario: Two delivery / forecast-error models both promise an 'average' of 20 minutes.\n")
    print(ascii_number_line("Model A (Steady)", model_a))
    print(ascii_number_line("Model B (Erratic)", model_b))

    ma = compute_spread_metrics(model_a)
    mb = compute_spread_metrics(model_b)
    print("\nMetric Comparison:")
    print(f"  Model A -> Mean={ma['mean']:.2f} | Median={ma['median']:.2f} | Range={ma['range']:.1f} | Variance={ma['variance']:.2f} | StdDev={ma['std_dev']:.2f}")
    print(f"  Model B -> Mean={mb['mean']:.2f} | Median={mb['median']:.2f} | Range={mb['range']:.1f} | Variance={mb['variance']:.2f} | StdDev={mb['std_dev']:.2f}")

    # Outlier trap demonstration
    base_salaries = [50.0, 52.0, 54.0, 56.0, 58.0]
    with_exec = base_salaries + [650.0]
    print("\n=== When the Average Lies (Outlier Trap, $k) ===")
    print(f"  5 engineers : Mean=${statistics.fmean(base_salaries):.1f}k | Median=${statistics.median(base_salaries):.1f}k")
    print(f"  +1 executive: Mean=${statistics.fmean(with_exec):.1f}k | Median=${statistics.median(with_exec):.1f}k")
    print("  Takeaway: One extreme outlier tripled the mean, while the median barely moved!")

    if not args.no_svg:
        out = write_spread_svg(model_a, model_b, SVG_PATH)
        print(f"\n[Saved visual SVG plot] {out}")


if __name__ == "__main__":
    main()

