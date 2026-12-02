# Student Guide — Week 2 AM Tuesday: NumPy + Pandas

Welcome to **NumPy + Pandas — Working With Data**.
Story anchor: **The workshop — NumPy is the power tool, Pandas is the workbench with labelled drawers.**

## 1. What You Will Learn
| # | Module | You will be able to… |
|---|---|---|
| 1 | NumPy: The Power Tool | explain `.shape`/`.dtype`, use broadcasting, and prove why vectorised math beats loops |
| 2 | Pandas: The Workbench | use `Series`, `DataFrame`, `loc`/`iloc`, and clean a messy CSV in code without manual edits |
| 3 | Joins, Group-By & Missing Values | catch duplicate-key join explosions, run `groupby`/`pivot_table`, and document missing-value rules |
| 4 | Fault Clinic & Wrap-Up | diagnose broken pipelines from row counts/dtypes and answer real business questions |

## 2. Get Your Laptop Ready (Before Class)
Everything runs **locally on your machine** (Python 3.10+ in VS Code + terminal — no cloud notebook required).

1. Open `numpy-pandas-course/` in VS Code / your AI co-pilot (start a **new session** so skills load).
2. Say **"set up my environment"**, or run in terminal:
   ```bash
   python scripts/setup.py
   ```
   If `numpy` or `pandas` are missing, run:
   ```bash
   python scripts/setup.py --venv
   ```
3. Confirm it works:
   ```bash
   python demos/demo1_timing_race.py
   ```

## 3. Cheat Sheet (NumPy + Pandas)

**NumPy Power Tool**
```python
arr = np.array([10.0, 20.0, 30.0])   # uniform dtype, contiguous memory
arr.shape, arr.ndim, arr.dtype       # inspect before computing
grid = np.arange(6).reshape(2, 3)    # (2, 3) + (3,) broadcasts right-to-left
```
- **Rule for broadcasting:** compare shapes right-to-left; trailing dimensions must be **equal** or **1**.

**Pandas Workbench**
```python
df = pd.read_csv("data/raw/sales_raw.csv", dtype=str)
df.dtypes                            # check types first!
df.loc[df["region"] == "West", ["order_id", "unit_price"]]   # label indexing
df.iloc[0:3, 0:2]                                            # integer positions
```

**Cleaning & Missing Values**
```python
df["region"] = df["region"].str.strip().str.title()
df["unit_price"] = pd.to_numeric(
    df["unit_price"].str.replace("$", "", regex=False).str.replace(",", "", regex=False),
    errors="coerce",                 # invalid strings become NaN instead of crashing
)
df.isna().sum()                      # find missing values before deciding drop vs fill!
```

**Safe Merge & Group-By ("Sorting Mail into Labelled Drawers")**
```python
customers_df["customer_id"].duplicated().any()               # check key uniqueness FIRST
merged = sales_df.merge(customers_df, on="customer_id", how="left", validate="many_to_one")
summary = merged.groupby("region", as_index=False).agg(total=("net_revenue", "sum"))
pivot = pd.pivot_table(merged, values="net_revenue", index="region", columns="category", aggfunc="sum", fill_value=0.0)
```

## 4. Exercises (Run Locally)
1. **Sales Cleaning (`~15 min`):** Edit `exercises/starter_sales_cleaning.py` and run `python exercises/starter_sales_cleaning.py`.
2. **Post-Acquisition Customer Merge (`~15 min`):** Edit `exercises/starter_customer_merge.py` and run `python exercises/starter_customer_merge.py`.
3. **Stretch — Sensor Logs:** Edit `exercises/starter_sensor_logs.py` (handle `-999.0` sentinel errors) and run `python exercises/starter_sensor_logs.py`.

Reset raw CSVs anytime with: `python scripts/fix_data.py`

## 5. Evening 4-Agent Rhythm (About 2 Hours, From PDF Page 84)
Attach `docs/templates/candidate-state.md` and run the four agents in order (never merge them):

1. **Tutor Agent (30 min):**
   > `Tutor Agent: Today we covered NumPy + Pandas - Working With Data. Teach it back to me using the story anchor (The workshop: NumPy is the power tool, Pandas is the workbench with labelled drawers). Ask me one question at a time, wait for my answer, and correct me before moving on. Do not do my assignment. End by naming my two weakest points today.`
2. **Practice Agent (45 min):**
   > `Practice Agent: Give me hands-on practice for NumPy + Pandas - Working With Data (NumPy arrays, shapes, broadcasting; Vectorised operations vs loops - and the speed difference you can feel; Pandas Series and DataFrames). One task at a time, real-scenario based, increasing difficulty. Check my evidence after each task before giving the next. Do not do the task for me.`
3. **Coding Agent (30 min):**
   > `Coding Agent: I am building today's work on NumPy + Pandas - Working With Data. Review my code in this order: does it run, is it correct, is it readable, is it production-shaped? Use your hint ladder - question, hint, outline, then code - and stop at the lowest rung that unblocks me.`
4. **Quiz Agent (15 min) + Daily Report (5 min):**
   > `Quiz Agent: Quiz me on NumPy + Pandas - Working With Data, one question at a time, no answers until the end. Score me per topic, name my weak areas, update my Candidate State, and close with the Daily Report block ready for me to send to my instructor.`
   Use `docs/templates/daily-report.md` for the exact fixed report format.
