# Module 04: Matplotlib Core Charts & Subplots

> **Story:** Think of `Figure` as the framed canvas on the wall, and `Axes` as each individual painting inside that frame. Once you separate the canvas from the painting, multi-panel dashboards become effortless.

## What You Learn (Data Analysis Guide: Matplotlib)

1. **`Figure` vs. `Axes` (`fig, ax = plt.subplots()`):** The object-oriented interface gives you exact control over titles, labels, legends, and layouts.
2. **Choosing the Right Core Chart:**
   - **Line Chart (`ax.plot`):** Trends over time (`01_monthly_revenue_line.png`).
   - **Bar Chart (`ax.bar`):** Comparing totals across categories (`02_category_revenue_bar.png`).
   - **Histogram (`ax.hist`):** Distribution shape of a single numeric variable (`03_order_amount_hist.png`) — notice how **Mean** sits to the right of **Median** when a distribution is right-skewed!
   - **Scatter Plot (`ax.scatter`):** Relationship between two numeric variables (`04_price_vs_total_scatter.png`).
3. **Subplots (`plt.subplots(2, 2)`):** Combining 4 views into one executive summary (`05_matplotlib_2x2_dashboard.png`).

## Try This Now

```bash
python3 src/visualize_matplotlib.py
```

Open `reports/charts/03_order_amount_hist.png` and look at the dashed red **Mean** line vs. the solid green **Median** line.

## Done-Check

- When should you use a **Bar Chart** vs. a **Histogram**?
- If the Mean line is noticeably to the right of the Median line on a histogram, what does that tell you about the data's skew?
