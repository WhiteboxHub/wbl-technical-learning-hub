"""EDA Story Visualizations: Composition Chart & Misleading vs. Honest Chart.

Generates:
  11_category_region_composition.png — 100% stacked bar chart showing part-to-whole
      revenue composition by Category within each Region.
  12_misleading_vs_honest.png — Side-by-side comparison showing how a truncated
      Y-axis exaggerates a small regional difference vs. an honest zero-baseline axis.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent
CLEAN_CSV = ROOT_DIR / "data" / "processed" / "clean_orders.csv"
CHARTS_DIR = ROOT_DIR / "reports" / "charts"


def generate_story_charts(clean_csv: Path = CLEAN_CSV, out_dir: Path = CHARTS_DIR) -> list[Path]:
    """Generate composition (11) and misleading-vs-honest (12) PNG charts."""
    out_dir.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(clean_csv)
    normal = df[~df["is_any_outlier"]].copy()
    created: list[Path] = []

    plt.rcParams.update({"figure.dpi": 130, "axes.grid": True, "grid.alpha": 0.25})

    # 11. Composition Chart: 100% Stacked Bar (Category Mix per Region)
    pivot = normal.pivot_table(
        index="region", columns="category", values="total_amount", aggfunc="sum", fill_value=0.0
    )
    pct = pivot.div(pivot.sum(axis=1), axis=0) * 100.0
    categories = ["Electronics", "Home", "Clothing", "Books"]
    colors = ["#2563eb", "#10b981", "#f59e0b", "#8b5cf6"]

    fig, ax = plt.subplots(figsize=(8.2, 4.8))
    bottom = np.zeros(len(pct))
    regions = pct.index.tolist()
    for cat, col in zip(categories, colors):
        vals = pct[cat].to_numpy() if cat in pct.columns else np.zeros(len(pct))
        bars = ax.bar(regions, vals, bottom=bottom, label=cat, color=col, edgecolor="white")
        for i, v in enumerate(vals):
            if v >= 8.0:
                ax.text(i, bottom[i] + v / 2, f"{v:.0f}%", ha="center", va="center", color="white", fontsize=9, fontweight="bold")
        bottom += vals

    ax.set_title("Revenue Composition: Category Share (%) Within Each Region", fontsize=13, fontweight="bold")
    ax.set_xlabel("Region")
    ax.set_ylabel("Share of Regional Revenue (%)")
    ax.set_ylim(0, 105)
    ax.legend(title="Category", bbox_to_anchor=(1.02, 1), loc="upper left")
    fig.tight_layout()
    p11 = out_dir / "11_category_region_composition.png"
    fig.savefig(p11)
    plt.close(fig)
    created.append(p11)

    # 12. Misleading vs. Honest Visualization (Truncated Y-axis vs. Zero Baseline)
    reg_rev = normal.groupby("region")["total_amount"].sum().sort_values(ascending=False)
    min_rev = float(reg_rev.min())
    max_rev = float(reg_rev.max())
    trunc_low = max(0.0, min_rev * 0.92)

    fig, (ax_bad, ax_good) = plt.subplots(1, 2, figsize=(11, 4.5))
    bar_colors = ["#ef4444", "#f97316", "#f59e0b", "#eab308"]

    ax_bad.bar(reg_rev.index, reg_rev.values, color=bar_colors)
    ax_bad.set_ylim(trunc_low, max_rev * 1.03)
    ax_bad.set_title("MISLEADING: Truncated Y-Axis\n(Makes small gap look huge!)", fontsize=11, fontweight="bold", color="#b91c1c")
    ax_bad.set_ylabel("Revenue ($)")

    ax_good.bar(reg_rev.index, reg_rev.values, color="#2563eb")
    ax_good.set_ylim(0, max_rev * 1.12)
    ax_good.set_title("HONEST: Zero-Baseline Y-Axis\n(Shows true regional scale)", fontsize=11, fontweight="bold", color="#047857")
    ax_good.set_ylabel("Revenue ($)")

    fig.suptitle("How Charts Can Lie: Same Data, Different Y-Axis Baseline", fontsize=13, fontweight="bold")
    fig.tight_layout()
    p12 = out_dir / "12_misleading_vs_honest.png"
    fig.savefig(p12)
    plt.close(fig)
    created.append(p12)

    return created


def main() -> None:
    paths = generate_story_charts()
    print("=== EDA STORY CHARTS GENERATED ===")
    for p in paths:
        print(f"  - {p.name}")


if __name__ == "__main__":
    main()
