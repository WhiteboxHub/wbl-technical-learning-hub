"""Matplotlib Visualizations: Line, Bar, Histogram, Scatter, and 2x2 Subplots.

Generates core Matplotlib charts from clean_orders.csv and saves them to
reports/charts/ using a non-interactive Agg backend so it runs cleanly in
headless terminals and CI.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent
CLEAN_CSV = ROOT_DIR / "data" / "processed" / "clean_orders.csv"
CHARTS_DIR = ROOT_DIR / "reports" / "charts"


def generate_matplotlib_charts(clean_csv: Path = CLEAN_CSV, out_dir: Path = CHARTS_DIR) -> list[Path]:
    """Generate 5 Matplotlib PNG charts and return their paths."""
    out_dir.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(clean_csv)
    normal = df[~df["is_any_outlier"]].copy()
    created: list[Path] = []

    plt.rcParams.update({"figure.dpi": 130, "axes.grid": True, "grid.alpha": 0.25})

    # 1. Line Chart: Monthly Revenue Trend
    monthly = normal.groupby("order_month")["total_amount"].sum().sort_index()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(monthly.index, monthly.values, marker="o", linewidth=2.2, color="#2563eb")
    ax.set_title("Monthly Revenue Trend (Clean Orders)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Order Month")
    ax.set_ylabel("Total Revenue ($)")
    plt.xticks(rotation=30, ha="right")
    fig.tight_layout()
    p1 = out_dir / "01_monthly_revenue_line.png"
    fig.savefig(p1)
    plt.close(fig)
    created.append(p1)

    # 2. Bar Chart: Revenue by Category
    cat_rev = normal.groupby("category")["total_amount"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    bars = ax.bar(cat_rev.index, cat_rev.values, color=["#2563eb", "#0ea5e9", "#10b981", "#f59e0b"])
    ax.set_title("Total Revenue by Product Category", fontsize=13, fontweight="bold")
    ax.set_xlabel("Category")
    ax.set_ylabel("Revenue ($)")
    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, h, f"${h:,.0f}", ha="center", va="bottom", fontsize=9)
    fig.tight_layout()
    p2 = out_dir / "02_category_revenue_bar.png"
    fig.savefig(p2)
    plt.close(fig)
    created.append(p2)

    # 3. Histogram: Order Total Distribution
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    ax.hist(normal["total_amount"], bins=20, color="#6366f1", edgecolor="white", alpha=0.88)
    ax.axvline(normal["total_amount"].mean(), color="#ef4444", linestyle="--", linewidth=1.8, label="Mean")
    ax.axvline(normal["total_amount"].median(), color="#10b981", linestyle="-", linewidth=1.8, label="Median")
    ax.set_title("Order Total Distribution (Histogram)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Order Amount ($)")
    ax.set_ylabel("Frequency")
    ax.legend()
    fig.tight_layout()
    p3 = out_dir / "03_order_amount_hist.png"
    fig.savefig(p3)
    plt.close(fig)
    created.append(p3)

    # 4. Scatter Plot: Unit Price vs Total Amount (colored by Category)
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    palette = {"Electronics": "#2563eb", "Home": "#10b981", "Clothing": "#f59e0b", "Books": "#8b5cf6"}
    for cat, sub in normal.groupby("category"):
        ax.scatter(sub["unit_price"], sub["total_amount"], label=cat, alpha=0.75, s=42, color=palette.get(str(cat), "#64748b"))
    ax.set_title("Unit Price vs. Total Amount by Category", fontsize=13, fontweight="bold")
    ax.set_xlabel("Unit Price ($)")
    ax.set_ylabel("Total Amount ($)")
    ax.legend(title="Category")
    fig.tight_layout()
    p4 = out_dir / "04_price_vs_total_scatter.png"
    fig.savefig(p4)
    plt.close(fig)
    created.append(p4)

    # 5. 2x2 Subplot Dashboard
    fig, axes = plt.subplots(2, 2, figsize=(11, 7.5))
    axes[0, 0].plot(monthly.index, monthly.values, marker="o", color="#2563eb")
    axes[0, 0].set_title("Monthly Revenue")
    axes[0, 0].tick_params(axis="x", rotation=30)

    axes[0, 1].bar(cat_rev.index, cat_rev.values, color="#0ea5e9")
    axes[0, 1].set_title("Revenue by Category")

    axes[1, 0].hist(normal["delivery_days"], bins=10, color="#10b981", edgecolor="white")
    axes[1, 0].set_title("Delivery Days Distribution")
    axes[1, 0].set_xlabel("Days")

    reg_counts = normal["region"].value_counts()
    axes[1, 1].barh(reg_counts.index, reg_counts.values, color="#f59e0b")
    axes[1, 1].set_title("Orders by Region")

    fig.suptitle("Retail Orders — Executive 2x2 Dashboard", fontsize=14, fontweight="bold")
    fig.tight_layout()
    p5 = out_dir / "05_matplotlib_2x2_dashboard.png"
    fig.savefig(p5)
    plt.close(fig)
    created.append(p5)

    return created


def main() -> None:
    paths = generate_matplotlib_charts()
    print("=== MATPLOTLIB CHARTS GENERATED ===")
    for p in paths:
        print(f"  - {p.name}")


if __name__ == "__main__":
    main()
