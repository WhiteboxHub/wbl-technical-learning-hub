# Instructor Prompt Bank (5A–5D) — EDA + Data Visualization

Platform-neutral prompts for instructors preparing or teaching **Week 2 AM Wednesday: EDA + Data Visualization**.

## 5A — Before Class (Pre-Flight & Hook)

> "I am about to teach a 90-minute hands-on class on **EDA + Data Visualization** (NumPy, Pandas, Matplotlib, Seaborn) using `eda-viz-course`. Give me:
> 1. A 2-minute opening hook using Anscombe's Quartet (`10_anscombe_quartet.png`).
> 2. Three surprising 'crime scene' clues hidden in `retail_orders.csv` (3 duplicates, missing values, `$95,000` + `29-day` outliers).
> 3. One warm-up question to ask the room before running `src/eda_inspector.py`."

## 5B — Live Concept Explanation

> "I am explaining **[insert concept: e.g., IQR vs Standard Deviation / Mean vs Median / Boxplot vs Violin Plot / Correlation vs Causation]** live on screen. Give me a 45-second plain-English story analogy and one quick question I can ask students to check understanding."

## 5C — Live Debugging Demo

> "I want to intentionally introduce a realistic beginner bug in `src/clean_and_group.py` or `src/visualize_matplotlib.py` (for example, forgetting `pd.to_datetime()` before sorting months, or plotting `mean` without flagging the `$95,000` outlier). Give me the 1-line bug, the misleading output it produces, and 2 guiding questions to help students spot it."

## 5D — End-of-Class Debrief & Daily Report

> "Class just wrapped up. Based on today's session on `eda-viz-course`, generate:
> 1. A 3-bullet class recap in plain English.
> 2. One 5-minute homework prompt students should run in their **Practice Agent** tonight.
> 3. A template **DAILY REPORT** entry for `candidate-state.md`."
