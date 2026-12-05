# Module 05: Seaborn Statistical Plots & Heatmaps

> **Story:** If Matplotlib is a manual camera where you set shutter speed and focus by hand, Seaborn is a smart portrait lens built specifically for statistical data.

## What You Learn (Data Analysis Guide: Seaborn)

1. **Boxplot (`sns.boxplot`):** Shows the median, middle 50% (IQR box), whiskers, and outliers for each category side by side (`06_category_boxplot.png`).
2. **Violin Plot (`sns.violinplot`):** Combines a boxplot with a smoothed density curve (KDE) so you can see *where* values cluster (`07_delivery_violin.png`).
3. **Regression Plot (`sns.regplot`):** Scatter plot plus a best-fit linear trend line (`08_discount_regplot.png`).
4. **Correlation Heatmap (`sns.heatmap`):** Color-coded grid of Pearson correlation coefficients (`-1` to `+1`) across all numeric columns (`09_correlation_heatmap.png`).

## Engineering Resilience in `src/visualize_seaborn.py`

In real teams, not every machine has identical optional packages installed. Look at how [visualize_seaborn.py](file:///Users/hrinnova-path.com/Desktop/untitled%20folder/wbl-technical-learning-hub/eda-viz-course/src/visualize_seaborn.py) imports `seaborn` inside `try / except ImportError` and falls back cleanly to Matplotlib so the reporting pipeline never breaks.

## Try This Now

```bash
python3 src/visualize_seaborn.py
```

Open `reports/charts/09_correlation_heatmap.png` and find the strongest positive correlation and the strongest negative (or near-zero) correlation.

## Done-Check

- What extra information does a **Violin Plot** show that a **Bar Chart** of means hides?
- If `discount_pct` and `total_amount` show a weak correlation in the heatmap, does that prove discounts don't work? Why or why not?
