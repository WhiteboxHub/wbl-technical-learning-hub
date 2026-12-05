"""Seaborn Statistical Visualizations (with clean Matplotlib fallback).

Generates distribution, categorical comparison, regression, and correlation
heatmap charts in reports/charts/. Uses seaborn when available, and falls back
gracefully to matplotlib when seaborn is not installed in the active Python
environment so the pipeline never crashes.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

try:
    import seaborn as sns  # type: ignore

    HAS_SEABORN = True
except ImportError:
    sns = None
    HAS_SEABORN = False

ROOT_DIR = Path(__file__).resolve().parent.parent
CLEAN_CSV = ROOT_DIR / "data" / "processed" / "clean_orders.csv"
CHARTS_DIR = ROOT_DIR / "reports" / "charts"


def generate_seaborn_charts(clean_csv: Path = CLEAN_CSV, out_dir: Path = CHARTS_DIR) -> list[Path]:
    """Generate 4 statistical charts (boxplot, violin/distribution, regplot, heatmap)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(clean_csv)
    normal = df[~df["is_any_outlier"]].copy()
    created: list[Path] = []

    if HAS_SEABORN:
        sns.set_theme(style="whitegrid")

    # 1. Boxplot: Order Amount by Category (shows median, IQR, spread)
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    categories = sorted(normal["category"].unique().tolist())
    if HAS_SEABORN:
        sns.boxplot(data=normal, x="category", y="total_amount", order=categories, ax=ax, palette="Set2", hue="category", legend=False)
    else:
        grouped = [normal.loc[normal["category"] == c, "total_amount"].values for c in categories]
        ax.boxplot(grouped, tick_labels=categories, patch_artist=True)
    ax.set_title("Order Amount Spread by Category (Boxplot)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Category")
    ax.set_ylabel("Total Amount ($)")
    fig.tight_layout()
    p1 = out_dir / "06_category_boxplot.png"
    fig.savefig(p1)
    plt.close(fig)
    created.append(p1)

    # 2. Violin / Distribution Plot: Delivery Days by Region
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    regions = sorted(normal["region"].unique().tolist())
    if HAS_SEABORN:
        sns.violinplot(data=normal, x="region", y="delivery_days", order=regions, ax=ax, palette="pastel", hue="region", legend=False)
    else:
        grouped_reg = [normal.loc[normal["region"] == r, "delivery_days"].values for r in regions]
        ax.violinplot(grouped_reg, showmeans=True, showmedians=True)
        ax.set_xticks(range(1, len(regions) + 1))
        ax.set_xticklabels(regions)
    ax.set_title("Delivery Days Distribution by Region (Violin)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Region")
    ax.set_ylabel("Delivery Days")
    fig.tight_layout()
    p2 = out_dir / "07_delivery_violin.png"
    fig.savefig(p2)
    plt.close(fig)
    created.append(p2)

    # 3. Regression Plot: Discount % vs Total Amount
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    if HAS_SEABORN:
        sns.regplot(data=normal, x="discount_pct", y="total_amount", ax=ax, scatter_kws={"alpha": 0.55}, line_kws={"color": "#ef4444"})
    else:
        x = normal["discount_pct"].to_numpy(dtype=float)
        y = normal["total_amount"].to_numpy(dtype=float)
        ax.scatter(x, y, alpha=0.6, color="#3b82f6")
        slope, intercept = np.polyfit(x, y, 1)
        x_line = np.linspace(x.min(), x.max(), 50)
        ax.plot(x_line, slope * x_line + intercept, color="#ef4444", linewidth=2)
    ax.set_title("Discount % vs. Total Amount (Regression Fit)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Discount (%)")
    ax.set_ylabel("Total Amount ($)")
    fig.tight_layout()
    p3 = out_dir / "08_discount_regplot.png"
    fig.savefig(p3)
    plt.close(fig)
    created.append(p3)

    # 4. Correlation Heatmap
    num_cols = ["quantity", "unit_price", "discount_pct", "delivery_days", "total_amount"]
    corr = normal[num_cols].corr()
    fig, ax = plt.subplots(figsize=(7, 5.5))
    if HAS_SEABORN:
        sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, square=True, ax=ax)
    else:
        im = ax.imshow(corr.values, cmap="coolwarm", vmin=-1, vmax=1)
        fig.colorbar(im, ax=ax)
        ax.set_xticks(range(len(num_cols)))
        ax.set_yticks(range(len(num_cols)))
        ax.set_xticklabels(num_cols, rotation=30, ha="right")
        ax.set_yticklabels(num_cols)
        for i in range(len(num_cols)):
            for j in range(len(num_cols)):
                ax.text(j, i, f"{corr.values[i, j]:.2f}", ha="center", va="center", color="black", fontsize=9)
    ax.set_title("Numeric Feature Correlation Heatmap", fontsize=13, fontweight="bold")
    fig.tight_layout()
    p4 = out_dir / "09_correlation_heatmap.png"
    fig.savefig(p4)
    plt.close(fig)
    created.append(p4)

    return created


def main() -> None:
    backend = "seaborn" if HAS_SEABORN else "matplotlib-fallback"
    paths = generate_seaborn_charts()
    print(f"=== STATISTICAL CHARTS GENERATED ({backend}) ===")
    for p in paths:
        print(f"  - {p.name}")


if __name__ == "__main__":
    main()
