# Module 03: Pandas GroupBy, Merge & Time Series

> **Story:** Raw receipts in a shoebox tell you nothing. Sorting them into folders by **Product Category**, **Region**, and **Month** turns noise into business answers.

## What You Learn (Data Analysis Guide: Pandas Aggregation & Time)

1. **Split-Apply-Combine (`groupby`):**
   ```python
   normal_df.groupby("category", as_index=False).agg(
       orders=("order_id", "count"),
       revenue=("total_amount", "sum"),
       avg_order=("total_amount", "mean"),
   )
   ```
2. **Date Parsing & Resampling:**
   - Convert text dates with `pd.to_datetime(df["order_date"])`.
   - Extract monthly buckets with `df["order_date"].dt.to_period("M").astype(str)`.
3. **Combining Tables (`merge` & `concat`):**
   - `pd.merge(orders, customers, on="customer_id", how="left")` enriches transactions with lookup tables.
   - `pd.concat([jan_df, feb_df])` stacks monthly exports vertically.

## In This Repo: `build_group_summary()`

In [clean_and_group.py](file:///Users/hrinnova-path.com/Desktop/untitled%20folder/wbl-technical-learning-hub/eda-viz-course/src/clean_and_group.py), `build_group_summary()` excludes flagged outliers (`normal_df = df[~df["is_any_outlier"]]`) before computing category, region, and monthly totals so a single `$95,000` spike does not distort a category's average order value.

## Try This Now

Inspect `reports/group_summary.json` and answer:
1. Which `category` generates the highest total revenue?
2. Which `region` has the most orders?

## Done-Check

- What are the three steps of Split-Apply-Combine?
- Why must string dates be converted with `pd.to_datetime()` before grouping or sorting chronologically?
