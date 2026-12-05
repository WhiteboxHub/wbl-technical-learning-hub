"""5-Chart Analytical Story Walkthrough: Question -> Explore -> Visualize -> Interpret -> Next Question.

Prints the step-by-step investigative narrative grounded in the actual numbers
from data/processed/clean_orders.csv so learners see how one question leads
to the next in real EDA.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent
CLEAN_CSV = ROOT_DIR / "data" / "processed" / "clean_orders.csv"


def build_story_steps(clean_csv: Path = CLEAN_CSV) -> list[dict[str, str]]:
    """Compute the 5-step EDA analytical story from clean_orders.csv."""
    df = pd.read_csv(clean_csv)
    normal = df[~df["is_any_outlier"]].copy()

    raw_mean = float(df["total_amount"].mean())
    clean_mean = float(normal["total_amount"].mean())
    clean_median = float(normal["total_amount"].median())

    cat_rev = normal.groupby("category")["total_amount"].sum().sort_values(ascending=False)
    top_cat = str(cat_rev.index[0])
    top_cat_rev = float(cat_rev.iloc[0])

    reg_cat = normal.pivot_table(index="region", columns="category", values="total_amount", aggfunc="sum", fill_value=0.0)
    reg_pct = reg_cat.div(reg_cat.sum(axis=1), axis=0) * 100.0
    top_share_reg = str(reg_pct[top_cat].idxmax())
    top_share_val = float(reg_pct.loc[top_share_reg, top_cat])

    disc_corr = float(normal["discount_pct"].corr(normal["total_amount"]))
    del_by_reg = normal.groupby("region")["delivery_days"].median().sort_values(ascending=False)
    slowest_reg = str(del_by_reg.index[0])
    slowest_med = float(del_by_reg.iloc[0])

    return [
        {
            "step": "1",
            "chart": "03_order_amount_hist.png",
            "question": "Is our order data clean and symmetric, or are extremes distorting the average?",
            "explore": f"Compare mean with outliers (${raw_mean:,.2f}) vs. without (${clean_mean:,.2f}) and median (${clean_median:,.2f}).",
            "interpret": "Order amounts are right-skewed; extreme outliers pull the mean far above the typical order.",
            "next_question": "Now that extremes are flagged, which product category drives the most revenue?",
        },
        {
            "step": "2",
            "chart": "02_category_revenue_bar.png",
            "question": "Which product category drives the most revenue?",
            "explore": "Group clean orders by category and sum total_amount.",
            "interpret": f"{top_cat} leads total revenue at ${top_cat_rev:,.2f}.",
            "next_question": f"Does {top_cat} dominate equally in every region, or does the mix shift?",
        },
        {
            "step": "3",
            "chart": "11_category_region_composition.png",
            "question": "What is the part-to-whole category composition inside each region?",
            "explore": "Compute 100% stacked share of category revenue per region.",
            "interpret": f"{top_share_reg} has the highest {top_cat} share ({top_share_val:.1f}%), showing regional mix differences.",
            "next_question": "Are higher discounts actually driving larger order totals?",
        },
        {
            "step": "4",
            "chart": "08_discount_regplot.png",
            "question": "Do larger discounts correlate with higher total order amounts?",
            "explore": f"Fit a regression line and check Pearson r between discount_pct and total_amount (r = {disc_corr:.2f}).",
            "interpret": f"Correlation is {disc_corr:.2f} — discounts alone do not strongly predict bigger orders.",
            "next_question": "If discounts aren't the main lever, are shipping delays hurting specific regions?",
        },
        {
            "step": "5",
            "chart": "07_delivery_violin.png",
            "question": "Which region experiences the slowest or widest delivery times?",
            "explore": "Compare delivery_days distribution and median across all 4 regions.",
            "interpret": f"{slowest_reg} has the highest median delivery time ({slowest_med:.1f} days) — inspect carrier bottlenecks there.",
            "next_question": "Action: Audit carrier SLAs in the slowest region and re-check monthly trends.",
        },
    ]


def main() -> None:
    steps = build_story_steps()
    print("=== 5-CHART EDA ANALYTICAL STORY ===")
    for s in steps:
        print(f"\n[Step {s['step']} -> {s['chart']}]")
        print(f"  Question:      {s['question']}")
        print(f"  Explore:       {s['explore']}")
        print(f"  Interpret:     {s['interpret']}")
        print(f"  Next Question: {s['next_question']}")


if __name__ == "__main__":
    main()
