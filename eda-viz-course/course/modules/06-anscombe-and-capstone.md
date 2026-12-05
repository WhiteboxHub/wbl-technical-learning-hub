# Module 06: Anscombe's Quartet & EDA Capstone

> **Story:** Four witnesses give the exact same police statement: "Average X is 9.0, average Y is 7.5, correlation is 0.82." Then you look at the security camera footage—and see four completely different events.

## What You Learn (WBL Week 2 AM Wednesday Core Lesson)

1. **Anscombe's Quartet (`src/anscombe_demo.py`):**
   - Dataset **I**: Clean linear relationship.
   - Dataset **II**: Curved (non-linear) relationship — a straight line misses the pattern!
   - Dataset **III**: Tight line ruined by one vertical outlier.
   - Dataset **IV**: Vertical stack at `x = 8` plus one extreme point at `x = 19` creating fake correlation.
2. **Correlation ≠ Causation:** A strong `r` value is a starting clue, never proof that X causes Y.
3. **The Iterative EDA Loop (`Question -> Explore -> Visualize -> Interpret -> Next Question`):**
   Run `python3 src/eda_story_walkthrough.py` (or open **Tab 4** in `web/index.html`) to walk through the **5-Chart Analytical Story**:
   1. `03_order_amount_hist.png` (Data Trust & Skew) → *Which category drives revenue?*
   2. `02_category_revenue_bar.png` (Top Revenue Driver) → *Does that mix vary by region?*
   3. `11_category_region_composition.png` (**Composition Chart:** 100% stacked bar) → *Do discounts increase order size?*
   4. `08_discount_regplot.png` (Discount Hypothesis) → *Where are delivery bottlenecks?*
   5. `07_delivery_violin.png` (Regional Delivery Spread) → Final recommendation.
4. **Spotting Misleading Visualizations (`12_misleading_vs_honest.png`):**
   Always check for **truncated Y-axes** (non-zero baselines on bar charts), **cherry-picked date ranges**, **dual-axis tricks**, and **3D/area distortion**.
5. **The Detective's 3-Finding Executive Brief:** Good EDA ends with clear, evidence-backed findings—not just a folder full of PNGs.

## Capstone Exercise

1. Run the full suite:
   ```bash
   bash scripts/setup.sh
   ```
2. Open the interactive gallery (`http://localhost:8080/web/index.html`).
3. Write a **3-bullet Executive Brief** answering:
   - **Data Quality:** What 3 issues were found in `retail_orders.csv` before cleaning?
   - **Revenue Driver:** Which category leads revenue, and is the order amount distribution symmetric or skewed?
   - **Actionable Clue:** Based on the correlation heatmap and delivery violin plot, what should the operations team investigate next?

## Done-Check

- Why is plotting Anscombe's Quartet mandatory before fitting any linear regression model?
- You are ready to run `agents/master-prompts/04-quiz-assessment-agent.md` to test your mastery!
