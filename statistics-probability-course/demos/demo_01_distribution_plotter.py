#!/usr/bin/env python3
"""Demo 1: Distribution Plotter (Normal, Right-Skewed, Heavy-Tailed).

Purpose:
    Generate realistic datasets illustrating three core distribution shapes,
    render terminal histograms + summary metrics, and export a visual SVG plot.
    Uses Python 3.10+ standard library only (optional --matplotlib GUI).

Usage:
    python3 demos/demo_01_distribution_plotter.py
    python3 demos/demo_01_distribution_plotter.py --brief
    python3 demos/demo_01_distribution_plotter.py --no-svg
    python3 demos/demo_01_distribution_plotter.py --matplotlib
"""

from __future__ import annotations

import argparse
import random
import statistics
from pathlib import Path

SVG_PATH = Path(__file__).resolve().parent / "output" / "distributions_comparison.svg"


def percentile(sorted_vals: list[float], pct: float) -> float:
    """Compute linear-interpolated percentile on sorted ascending values."""
    if not sorted_vals:
        return 0.0
    k = (len(sorted_vals) - 1) * (pct / 100.0)
    lo = int(k)
    hi = min(lo + 1, len(sorted_vals) - 1)
    frac = k - lo
    return sorted_vals[lo] * (1.0 - frac) + sorted_vals[hi] * frac


def generate_datasets(seed: int = 42, n: int = 1000) -> dict[str, list[float]]:
    """Create reproducible synthetic datasets for Normal, Skewed, and Heavy-Tailed shapes."""
    rng = random.Random(seed)
    normal = [max(40.0, rng.gauss(120.0, 15.0)) for _ in range(n)]
    skewed = [rng.gammavariate(2.5, 20.0) for _ in range(n)]
    heavy_tailed = [5.0 + rng.paretovariate(1.15) * 2.5 for _ in range(n)]
    return {
        "Normal (API Latency, ms)": normal,
        "Right-Skewed (Order Value, $)": skewed,
        "Heavy-Tailed (Error Spike Size)": heavy_tailed,
    }


def summarize(values: list[float]) -> dict[str, float]:
    """Return center, spread, and tail summary statistics."""
    ordered = sorted(values)
    return {
        "count": float(len(ordered)),
        "min": ordered[0],
        "median": statistics.median(ordered),
        "mean": statistics.fmean(ordered),
        "stdev": statistics.pstdev(ordered),
        "p95": percentile(ordered, 95.0),
        "p99": percentile(ordered, 99.0),
        "max": ordered[-1],
    }


def make_histogram(
    values: list[float],
    bins: int = 10,
    upper_cap: float | None = None,
) -> tuple[list[tuple[str, int]], int]:
    """Bin values into fixed-width buckets; return bucket labels/counts + overflow."""
    clipped = [v for v in values if upper_cap is None or v <= upper_cap]
    overflow = len(values) - len(clipped)
    lo = min(clipped)
    hi = max(clipped) if upper_cap is None else upper_cap
    step = (hi - lo) / bins if hi > lo else 1.0

    counts = [0] * bins
    for val in clipped:
        idx = min(int((val - lo) / step), bins - 1)
        counts[idx] += 1

    buckets: list[tuple[str, int]] = []
    for i, count in enumerate(counts):
        b_start = lo + i * step
        b_end = b_start + step
        buckets.append((f"{b_start:6.1f}-{b_end:6.1f}", count))
    return buckets, overflow


def render_ascii_histogram(title: str, values: list[float], upper_cap: float | None = None) -> None:
    """Print terminal summary stats and ASCII histogram for a dataset."""
    stats = summarize(values)
    buckets, overflow = make_histogram(values, bins=10, upper_cap=upper_cap)
    peak = max((c for _, c in buckets), default=1) or 1

    print(f"\n--- {title} ---")
    print(
        f"Mean={stats['mean']:.2f} | Median={stats['median']:.2f} | "
        f"Std={stats['stdev']:.2f} | P95={stats['p95']:.2f} | "
        f"P99={stats['p99']:.2f} | Max={stats['max']:.2f}"
    )
    for label, count in buckets:
        bar_len = int(round((count / peak) * 32))
        bar = "#" * bar_len
        print(f"  {label} | {bar:<32} ({count})")
    if overflow > 0:
        print(f"  > {upper_cap:.1f}       | {'*' * min(overflow, 32):<32} ({overflow} extreme tail points)")


def write_svg_comparison(datasets: dict[str, list[float]], svg_path: Path) -> Path:
    """Write a clean 3-panel SVG histogram chart using Python stdlib only."""
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    width, height = 980, 340
    panel_w = 300
    gap = 25
    colors = ["#2563eb", "#d97706", "#dc2626"]
    caps = [None, 200.0, 80.0]

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#f8fafc"/>',
        '<text x="490" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="bold" fill="#0f172a">'
        'Three Distribution Personalities: Normal vs. Right-Skewed vs. Heavy-Tailed</text>',
    ]

    for idx, (title, vals) in enumerate(datasets.items()):
        x0 = 20 + idx * (panel_w + gap)
        y0 = 48
        panel_h = 265
        lines.append(f'<rect x="{x0}" y="{y0}" width="{panel_w}" height="{panel_h}" rx="8" fill="#ffffff" stroke="#cbd5e1"/>')
        lines.append(
            f'<text x="{x0 + panel_w / 2:.1f}" y="{y0 + 22}" text-anchor="middle" '
            f'font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#1e293b">{title}</text>'
        )

        stats = summarize(vals)
        lines.append(
            f'<text x="{x0 + panel_w / 2:.1f}" y="{y0 + 40}" text-anchor="middle" '
            f'font-family="Arial, sans-serif" font-size="10" fill="#475569">'
            f'Mean={stats["mean"]:.1f} | Med={stats["median"]:.1f} | Max={stats["max"]:.1f}</text>'
        )

        buckets, overflow = make_histogram(vals, bins=12, upper_cap=caps[idx])
        peak = max((c for _, c in buckets), default=1) or 1
        chart_x = x0 + 18
        chart_y = y0 + 55
        chart_w = panel_w - 36
        chart_h = 170
        bar_w = chart_w / len(buckets)

        lines.append(f'<line x1="{chart_x}" y1="{chart_y + chart_h}" x2="{chart_x + chart_w}" y2="{chart_y + chart_h}" stroke="#94a3b8"/>')
        for b_i, (_, count) in enumerate(buckets):
            bh = (count / peak) * (chart_h - 10)
            bx = chart_x + b_i * bar_w + 2
            by = chart_y + chart_h - bh
            lines.append(
                f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bar_w - 4:.1f}" height="{bh:.1f}" '
                f'fill="{colors[idx]}" opacity="0.85"/>'
            )

        note = (
            "Symmetric: Mean ≈ Median" if idx == 0
            else "Right tail pulls Mean > Median" if idx == 1
            else f"Extreme tail ({overflow} pts > 80)"
        )
        lines.append(
            f'<text x="{x0 + panel_w / 2:.1f}" y="{y0 + 248}" text-anchor="middle" '
            f'font-family="Arial, sans-serif" font-size="10" fill="#334155">{note}</text>'
        )

    lines.append("</svg>")
    svg_path.write_text("\n".join(lines), encoding="utf-8")
    return svg_path


def render_matplotlib(datasets: dict[str, list[float]]) -> None:
    """Optional interactive Matplotlib window if installed."""
    try:
        import matplotlib.pyplot as plt  # type: ignore
    except ImportError:
        print("\n[Info] matplotlib is not installed. Run `pip install matplotlib` for GUI plots; SVG chart was still generated.")
        return

    fig, axes = plt.subplots(1, 3, figsize=(13, 4))
    caps = [None, 200.0, 80.0]
    colors = ["#2563eb", "#d97706", "#dc2626"]
    for ax, (title, vals), cap, color in zip(axes, datasets.items(), caps, colors):
        clipped = [v for v in vals if cap is None or v <= cap]
        ax.hist(clipped, bins=25, color=color, alpha=0.8, edgecolor="white")
        ax.axvline(statistics.fmean(vals), color="black", linestyle="--", label="Mean")
        ax.axvline(statistics.median(vals), color="green", linestyle=":", label="Median")
        ax.set_title(title, fontsize=10)
        ax.legend(fontsize=8)
    plt.tight_layout()
    plt.show()


def main() -> None:
    parser = argparse.ArgumentParser(description="Demo 1: Plot Normal, Skewed, and Heavy-Tailed distributions.")
    parser.add_argument("--brief", action="store_true", help="Show compact summary for the 15-minute intro preview.")
    parser.add_argument("--no-svg", action="store_true", help="Skip writing the SVG comparison file.")
    parser.add_argument("--matplotlib", action="store_true", help="Open an interactive Matplotlib figure if installed.")
    args = parser.parse_args()

    datasets = generate_datasets()
    print("=== Demo 1: Distribution Plotter (n=1,000 per dataset) ===")
    print("Weather Anchor: A forecaster cannot just say 'average rain' — the SHAPE tells you how often surprises hit.")

    if args.brief:
        for title, vals in datasets.items():
            s = summarize(vals)
            print(f"- {title}: Mean={s['mean']:.1f}, Median={s['median']:.1f}, P99={s['p99']:.1f}, Max={s['max']:.1f}")
        return

    caps = [None, 200.0, 80.0]
    summaries: list[dict[str, float]] = []
    for (title, vals), cap in zip(datasets.items(), caps):
        render_ascii_histogram(title, vals, upper_cap=cap)
        summaries.append(summarize(vals))

    s_norm, s_skew, s_heavy = summaries
    print("\n=== What These Shapes Mean for an ML Model ===")
    print(
        f"1. Normal (API Latency): Mean ({s_norm['mean']:.1f} ms) ≈ Median ({s_norm['median']:.1f} ms). "
        "Standard scaling & Z-scores behave cleanly."
    )
    print(
        f"2. Right-Skewed (Order Value): Mean (${s_skew['mean']:.1f}) > Median (${s_skew['median']:.1f}). "
        "Rare big orders pull the average up; consider log transform."
    )
    print(
        f"3. Heavy-Tailed (Error Spikes): Mean ({s_heavy['mean']:.1f}) hides a Max of {s_heavy['max']:.1f}. "
        "Standard Gaussian assumptions fail on tail risk!"
    )

    if not args.no_svg:
        out = write_svg_comparison(datasets, SVG_PATH)
        print(f"\n[Saved visual SVG plot] {out}")

    if args.matplotlib:
        render_matplotlib(datasets)


if __name__ == "__main__":
    main()
