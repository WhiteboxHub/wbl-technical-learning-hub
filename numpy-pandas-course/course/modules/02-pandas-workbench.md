# Module 2 — Pandas: The Workbench with Labelled Drawers & Cleaning Dirty CSVs

Teach-skill content file. Format is described in `.claude/skills/teach-data-class/SKILL.md`.
Deck: `Data Analysis` presentation (`Course Material > Presentations`).
Story anchor: **The workshop — NumPy is the power tool, Pandas is the workbench with labelled drawers.**
Environment: Local Python (`python scripts/setup.py` READY; `data/raw/sales_raw.csv` present).
Time: about 45 minutes with demos and questions.

## Objectives
By the end of Module 2, candidates can distinguish `Series` from `DataFrame`, index cleanly with `loc`/`iloc` and boolean masks, and load and clean a deliberately dirty CSV without manual edits.

---

### Beat 2.1 — `Series` and `DataFrame`: The Labelled Drawers
- **Slides:** `Data Analysis` (Pandas Series & DataFrame section)
- **Say:**
  - Return to the workshop: NumPy gave us raw speed, but unnamed column `0` and column `1` are painful when a table has 40 columns.
  - **Pandas is the workbench with labelled drawers:**
    - A **`Series`** is a single labelled drawer (1D NumPy array + index labels).
    - A **`DataFrame`** is the whole workbench: multiple Series (columns) sharing the same row index.
  - Because each drawer keeps its own `dtype`, you check `df.dtypes` and `df.info()` before trusting any math.
- **Demo (run: agent):** inspect raw `sales_raw.csv` without cleaning.
  ```bash
  python demos/demo2_dirty_csv_cleaning.py --raw-only
  ```
  **Point out:** every column came in as `object`/`str` (`unit_price` has `"$1,200.00"`, `quantity` has `"N/A"`, `region` has `" west "` and `"WEST"`).
- **Ask:**
  - Q: What is the difference between a `Series` and a `DataFrame`? — A: A Series is 1D (a single labelled column/drawer); a DataFrame is 2D (a table of aligned Series sharing an index).
  - Q: What happens if you call `.info()` or `.dtypes` right after `pd.read_csv()`? — A: You see how many non-null entries each column has and whether numbers were silently loaded as strings (`object`/`str`).
- **Done when:** candidates can inspect `shape`, `dtypes`, and sample rows on a freshly loaded CSV.

### Beat 2.2 — Indexing (`loc` vs `iloc`) & Boolean Masks
- **Slides:** `Data Analysis` (Indexing & Filtering) · Supplement: "Labelled Drawer (`loc`) vs Slot Position (`iloc`)"
- **Say:**
  - Two ways to reach into the workbench:
    - **`loc[rows, cols]`** uses **labels** (row index labels and column names).
    - **`iloc[rows, cols]`** uses **integer positions** (`0, 1, 2...`).
  - **Boolean masking** is how you pull only the rows matching a condition (`df[df["region"] == "West"]`), remembering `&` / `|` with parentheses instead of Python `and` / `or`.
- **Demo (run: agent):** compare `loc`, `iloc`, and boolean filtering.
  ```bash
  python -c "import pandas as pd; df = pd.read_csv('data/raw/customers_main.csv'); print('iloc[0, 1]:', df.iloc[0, 1]); print('loc[0, customer_name]:', df.loc[0, 'customer_name']); print('\nGold customers:'); print(df.loc[df['account_tier'] == 'Gold', ['customer_id', 'customer_name']])"
  ```
  **Point out:** `loc` reads like a sentence (`df.loc[mask, cols]`); never chain `df[mask][col] = ...` (chained indexing risks `SettingWithCopyWarning`).
- **Ask:**
  - Q: When do you use `loc` vs `iloc`? — A: `loc` for label-based lookup; `iloc` for integer position-based lookup.
  - Q: Why does `df[df["tier"] == "Gold" and df["segment"] == "Enterprise"]` fail? — A: Pandas boolean masks require `&` with parentheses `(cond1) & (cond2)`, not Python's `and`.
- **Done when:** candidates write a `df.loc[condition, columns]` filter correctly.

### Beat 2.3 — Demo-First: Live Cleaning of a Dirty CSV (No Manual Edits)
- **Slides:** `Data Analysis` (Data Cleaning) · Supplement: "Week 1's `'5' + '5' == '55'` Trap at Scale"
- **Say:**
  - Remember Week 1 Monday? `"5" + "5"` gives `"55"` because text joins instead of adding.
  - Let's prove that Week 1 bug lives inside real CSVs right before we clean `sales_raw.csv`.
- **Demo (run: agent):** first show the raw bug (`--show-bug`), then run the reproducible cleaning script.
  ```bash
  python demos/demo2_dirty_csv_cleaning.py --show-bug
  python demos/demo2_dirty_csv_cleaning.py
  ```
  **Point out:**
  - `--show-bug` prints `'21 5 '` — string concatenation instead of `8`!
  - The clean pipeline fixes 5 things reproducibly in code (never editing the CSV in Excel):
    1. `.str.strip().str.title()` normalizes `" west "`, `"West"`, `"WEST"` into `"West"`.
    2. `.str.replace("$", "").str.replace(",", "")` + `pd.to_numeric(..., errors="coerce")` turns `"$1,200.00"` into `1200.0` and `"N/A"` into `NaN` instead of crashing.
    3. `pd.to_datetime(..., errors="coerce", format="mixed")` turns `"bad_date"` into `NaT`.
    4. `.drop_duplicates()` removes exact duplicate rows (`ORD-1003`, `ORD-1020`).
    5. Missing `discount_pct` is filled (`0.0`); missing critical `unit_price`/`quantity`/`order_date` are dropped and logged.
- **Ask:**
  - Q: Why use `errors="coerce"` in `pd.to_numeric()` instead of `.astype(float)`? — A: `.astype(float)` crashes the whole pipeline on `"N/A"`; `errors="coerce"` turns unparseable entries into `NaN` so you can inspect and count them.
  - Q: Why never clean a CSV by opening it in Excel? — A: Manual edits aren't repeatable, aren't auditable in Git, and break the next time a fresh CSV arrives.
- **Done when:** candidates can explain all 5 cleaning steps and run `demo2_dirty_csv_cleaning.py`.

---

## Exercise (candidates, ~15 min)
Open `exercises/starter_sales_cleaning.py`, complete the `TODO` sections (strip/normalize text, coerce `unit_price` and `quantity`, drop duplicates, compute `net_revenue`), and run:
```bash
python exercises/starter_sales_cleaning.py
```
Stretch: repeat the same cleaning pattern on `data/raw/sensor_logs.csv` using `exercises/starter_sensor_logs.py` (turning `-999.0` sentinel readings into `NaN` before calculating zone averages).

## Done-check (instructor asks the room; agent records the result)
1. Distinguish `Series` from `DataFrame` in the workshop metaphor.
2. Explain `loc` vs `iloc`.
3. Explain what `errors="coerce"` does on dirty numeric or date strings.
4. Confirm `exercises/starter_sales_cleaning.py` runs locally and passes its built-in assertions.

## Clean-up
No raw files were modified; proceed to `03-joins-groupby-missing.md`.
