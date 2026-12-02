# Complete Code & Data Walkthrough Guide (`numpy-pandas-course`)

This document explains **every file** in `numpy-pandas-course/`, **where the raw data lives**, **how the cleaning code works step by step**, and **every command you can run** (which input file it reads, what it does, and what output you get).

---

## 1. Big Picture: How Data Flows Through This Repo

```text
data/generate_data.py
   │  (writes 4 messy CSV files)
   ▼
data/raw/
   ├── sales_raw.csv            (22 messy order rows)
   ├── customers_main.csv       (10 clean customers)
   ├── customers_acquired.csv   (12 rows — C001 & C003 appear TWICE!)
   └── sensor_logs.csv          (10 warehouse sensor rows with -999.0 & duplicate)
   │
   │  (read in memory — demos NEVER overwrite data/raw/)
   ▼
src/workshop_toolkit.py
   ├── benchmark_loop_vs_vectorized()   -> NumPy vs Python loop timing
   ├── broadcast_tier_adjustments()     -> 2D * 1D NumPy broadcasting
   ├── clean_sales_df()                 -> 22 raw rows -> 17 clean rows + audit report
   ├── check_key_uniqueness()           -> finds duplicate customer_id keys
   ├── safe_merge_customers()           -> deduplicates & merges with validate='many_to_one'
   └── summarize_sales()                -> groupby("region") + pivot_table(region x category)
   │
   ▼
demos/demo1..demo4.py   (prints teaching output to terminal)
```

---

## 2. Where the Raw Data Lives & What Is Wrong With Each File

All raw input data lives in **`data/raw/`**. It is created deterministically by **`data/generate_data.py`**.

### A. `data/raw/sales_raw.csv` (22 rows, 8 columns)
This is the main messy sales dataset. It has **6 intentional data problems**:

| Row / Order ID | What is wrong in the raw CSV | How `clean_sales_df()` fixes it |
|---|---|---|
| `ORD-1001`, `ORD-1002`, `ORD-1003`, `ORD-1007`, `ORD-1013`, etc. | Extra spaces and inconsistent casing (`" west "`, `"NORTH"`, `"electronics "`) | `.str.strip().str.title()` turns them into `"West"`, `"North"`, `"Electronics"` |
| `ORD-1001` (`"$120.50"`), `ORD-1004` (`"$1,200.00"`) | Dollar signs and commas make numbers load as text (`object`) instead of `float` | Strips `"$"` and `","`, then runs `pd.to_numeric(..., errors="coerce")` |
| `ORD-1003` (`" 5 "`), `ORD-1014` (`"N/A"`) | `quantity` has spaces and `"N/A"` text | `pd.to_numeric(..., errors="coerce")` turns `" 5 "` -> `5` and `"N/A"` -> `NaN` |
| `ORD-1003` (twice), `ORD-1020` (twice) | Exact duplicate order rows (`22` rows includes `2` duplicates) | `.drop_duplicates()` removes the 2 duplicate rows (`22 -> 20` rows) |
| `ORD-1003` (`"10/02/2026"`), `ORD-1018` (`"bad_date"`) | Mixed date formats and an invalid date string | `pd.to_datetime(..., errors="coerce", format="mixed")` turns `"bad_date"` into `NaT` |
| `discount_pct` empty on 7 rows; `ORD-1007` missing `unit_price`; `ORD-1014` `NaN` qty; `ORD-1018` `NaT` date | Two different kinds of missing values | **Policy:** empty `discount_pct` is filled with `0.0` (no promo applied); rows missing `unit_price`, `quantity`, or `order_date` (3 rows: `ORD-1007`, `ORD-1014`, `ORD-1018`) are dropped (`20 -> 17` final rows) |

### B. `data/raw/customers_main.csv` (10 rows, 4 columns)
Clean customer lookup table (`C001` through `C010`, 1 row per customer, no duplicates). Used in Module 2 for `loc` / `iloc` and boolean filtering demos.

### C. `data/raw/customers_acquired.csv` (12 rows, 5 columns)
Simulates a customer table inherited from an acquisition. **Intentional trap:**
- Only `10` unique `customer_id` values exist, **but there are `12` rows**:
  - `C001` appears **twice** (`West-ERP` on `2026-09-01` and `HQ-CRM` on `2026-10-01`)
  - `C003` appears **twice** (`North-ERP` on `2026-09-10` and `HQ-CRM` on `2026-10-02`)
- **What goes wrong:** If you merge `sales_clean` (`17` rows) directly with `customers_acquired.csv`, those duplicate keys multiply matching sales rows (`17 -> 21` rows) and invent **`+$1,211.05` of fake revenue**.
- **How `safe_merge_customers()` fixes it:** Sorts by `updated_at`, keeps the latest record per `customer_id` (`keep="last"`), and enforces `validate="many_to_one"` so duplicates can never sneak through silently.

### D. `data/raw/sensor_logs.csv` (10 rows, 5 columns)
Simulates warehouse IoT readings for the stretch exercise (`exercises/starter_sensor_logs.py`):
- Has inconsistent zone casing (`"dry-goods "`)
- Has 1 exact duplicate row (`S-02` at `08:10:00`)
- Has **`-999.0` sentinel values** (device error codes in `temp_c` and `humidity_pct`) and blank `NaN` gaps.

---

## 3. What Every File in `numpy-pandas-course/` Does

### Root Files
| File | Use |
|---|---|
| `README.md` | Course overview, quick-start commands, and folder layout |
| `instructor-steps.md` | Instructor runbook: what to run before, during, and after class |
| `requirements.txt` | Python dependencies (`numpy>=1.26.0`, `pandas>=2.2.0`, `pytest>=8.0.0`) |
| `.gitignore` | Ignores `.venv/`, `.class/`, `.practice/`, `__pycache__/`, `.fault_state.json` |

### Code, Data & Demos
| File | Use |
|---|---|
| `data/generate_data.py` | Creates/resets all 4 CSVs in `data/raw/` |
| `data/raw/*.csv` | The 4 raw input CSV datasets (`sales_raw`, `customers_main`, `customers_acquired`, `sensor_logs`) |
| `src/workshop_toolkit.py` | Reusable NumPy + Pandas functions (benchmark, broadcasting, cleaning, key-check, safe merge, `groupby` + `pivot_table`) |
| `demos/demo1_timing_race.py` | Live demo: Python loop vs NumPy vectorised speed race + broadcasting |
| `demos/demo2_dirty_csv_cleaning.py` | Live demo: Raw CSV bug (`'21 5 '` string concat) + cleaning `sales_raw.csv` (`22 -> 17` rows) |
| `demos/demo3_broken_join.py` | Live demo: Naive merge row explosion (`17 -> 21` rows) + diagnosis + fixed merge |
| `demos/demo4_groupby_pivot.py` | Live demo: `groupby("region")` + `pivot_table` + missing-value decision comparison |

### Setup, Verification & Fault Clinic Scripts
| File | Use |
|---|---|
| `scripts/setup.py` (+ `setup.sh`) | Checks Python, installs `.venv` if `--venv` is passed, generates `data/raw/`, runs `smoke.py` |
| `scripts/smoke.py` (+ `smoke.sh`) | Health check: verifies imports, all 4 CSVs, pipeline output, and all 4 demos |
| `scripts/break_data.py` | Fault injector for Module 4: temporarily corrupts `data/raw/` (`duplicate-keys`, `string-prices`, `nan-spike`) |
| `scripts/fix_data.py` | Undoes `break_data.py` by regenerating clean `data/raw/*.csv` |

### Exercises & Automated Tests
| File | Use |
|---|---|
| `exercises/starter_sales_cleaning.py` | Student exercise: clean `sales_raw.csv` (`TODO`s + built-in `assert` checks) |
| `exercises/starter_customer_merge.py` | Student exercise: deduplicate & merge `customers_acquired.csv` + summarize by `segment` |
| `exercises/starter_sensor_logs.py` | Stretch exercise: clean `sensor_logs.csv` and convert `-999.0` to `np.nan` |
| `exercises/solutions/reference_solutions.py` | Reference solutions for all 3 exercises |
| `tests/test_data_integrity.py` | Tests that `data/generate_data.py` produces the exact messy traps |
| `tests/test_workshop_toolkit.py` | Unit tests for `src/workshop_toolkit.py` and `reference_solutions.py` |
| `tests/test_demos.py` | Integration tests running all 4 demos (+ variations), `break/fix`, and `smoke.py` |

### Teaching Modules, Docs & AI Skills
| File | Use |
|---|---|
| `course/modules/01-numpy-power-tool.md` | Module 1 teaching script (Intro hook, `ndarray`, timing race, broadcasting) |
| `course/modules/02-pandas-workbench.md` | Module 2 teaching script (`Series`/`DataFrame`, `loc`/`iloc`, dirty CSV cleaning) |
| `course/modules/03-joins-groupby-missing.md` | Module 3 teaching script (join row explosion, `groupby`/`pivot_table`, missing values) |
| `course/modules/04-consolidation-clinic.md` | Module 4 teaching script (fault clinic, 3 real scenarios, Exit Check) |
| `docs/course-toc.md` | High-level table of contents for all 4 modules |
| `docs/class-day-quickstart.md` | 5-minute instructor pre-class checklist |
| `docs/instructor-guide.md` | Full instructor guide, common student traps, Exit Check answers, Tutor prompt |
| `docs/student-guide.md` | Student guide, cheat sheet, exercises, and evening 4-agent prompts |
| `docs/walkthrough-guide.md` | This file — complete explanation of files, raw data, cleaning, and commands |
| `docs/templates/candidate-state.md` | Candidate State tracking template (from PDF Part 0) |
| `docs/templates/daily-report.md` | Fixed Daily Report template (from PDF Part 0) |
| `.claude/skills/*/SKILL.md` | AI co-pilot skills: `setup-data-class`, `teach-data-class`, `setup-candidate`, `practice-data` |

---

## 4. Every Command: What It Reads, What It Does, What Comes Out

> **Important:** None of the `demos/*.py` commands modify `data/raw/*.csv`. They read from `data/raw/` into memory and print results to your terminal. Only `data/generate_data.py`, `scripts/setup.py --reset`, `scripts/break_data.py`, and `scripts/fix_data.py` write files in `data/raw/`.

| Command | Input File(s) Read | What It Does | Output You Get |
|---|---|---|---|
| `python scripts/setup.py` | `data/raw/*.csv` (generates if missing) | Verifies Python 3.10+, `numpy`, `pandas`, datasets, and runs `smoke.py` | `ALL CHECKS PASSED` and `== READY` |
| `python scripts/setup.py --venv` | `requirements.txt` | Creates `.venv/`, installs `numpy`/`pandas`/`pytest`, generates data, runs `smoke.py` | Fresh isolated environment + `READY` |
| `python scripts/setup.py --reset` | Writes `data/raw/*.csv` | Regenerates all 4 raw CSVs cleanly and runs `smoke.py` | Fresh datasets + `ALL CHECKS PASSED` |
| `python scripts/smoke.py` | `data/raw/*.csv`, `src/workshop_toolkit.py`, `demos/*.py` | Runs quick health checks across imports, CSV traps, cleaning pipeline, and all 4 demos | `PASS` per check + `ALL CHECKS PASSED` |
| `python demos/demo1_timing_race.py` | None (generates 200k random numbers in memory) | Races Python loop vs NumPy vectorised math + demonstrates `(2, 3) * (3,)` broadcasting | Timing in `ms`, speedup (`~5x–13x`), `Max diff: 0.00e+00`, adjusted 2×3 array |
| `python demos/demo1_timing_race.py --size 2000000` | None (in-memory 2M numbers) | Same race with 10× more numbers | Loop ~150+ ms vs NumPy ~13 ms |
| `python demos/demo1_timing_race.py --bad-shape` | None (in-memory `(2, 3)` & `(2,)`) | Deliberately multiplies incompatible shapes | `Caught expected ValueError` explaining why trailing dims must match or be `1` |
| `python demos/demo2_dirty_csv_cleaning.py --raw-only` | `data/raw/sales_raw.csv` | Loads raw CSV with `dtype=str` and prints uncleaned types & first 5 messy rows | `(22, 8)` shape, all `object` dtypes, `"$120.50"`, `" west "` |
| `python demos/demo2_dirty_csv_cleaning.py --show-bug` | `data/raw/sales_raw.csv` | Sums the first 3 uncleaned string quantities | `'21 5 '` (proves string concatenation instead of math `8`) |
| `python demos/demo2_dirty_csv_cleaning.py` | `data/raw/sales_raw.csv` | Runs `clean_sales_df()`: strips text, parses `$`/`,`, drops 2 duplicates & 3 unusable rows, fills `discount_pct` NaN with `0.0`, computes `net_revenue` | Cleaning report (`22 -> 17` rows), clean sample table, `$5,206.00` total net revenue |
| `python demos/demo3_broken_join.py` | `data/raw/sales_raw.csv` + `data/raw/customers_acquired.csv` | Cleans sales (`17` rows), runs naive `.merge()` (explodes to `21` rows), prints duplicate keys (`C001`, `C003`), then runs `safe_merge_customers()` | Shows `+$1,211.05` fake revenue in naive merge vs exact `$5,206.00` (`17` rows) in fixed merge |
| `python demos/demo3_broken_join.py --strict` | `data/raw/sales_raw.csv` + `data/raw/customers_acquired.csv` | Runs `.merge(..., validate="many_to_one")` without deduplicating first | `Caught MergeError: Merge keys are not unique in right dataset` |
| `python demos/demo4_groupby_pivot.py` | `data/raw/sales_raw.csv` | Cleans sales, runs `groupby("region")` and `pivot_table(region x category)`, prints missing-value policy | Region summary (`West` `$1,987.40`, `East` `$1,399.50`, `South` `$1,282.20`, `North` `$536.90`), 4×3 pivot table, 4 documented policies |
| `python demos/demo4_groupby_pivot.py --policy drop-all` | `data/raw/sales_raw.csv` | Runs blind `raw_df.dropna()` without checking why values are missing | `Rows kept: 14 / 22` (shows valid sales destroyed just because `discount_pct` was blank) |
| `python scripts/break_data.py duplicate-keys` | Modifies `data/raw/customers_acquired.csv` | Injects 4 extra duplicate customer rows (for Module 4 fault clinic) | `fault injected: duplicate-keys` (re-run `demo3` to observe higher row explosion) |
| `python scripts/break_data.py string-prices` | Modifies `data/raw/sales_raw.csv` | Prefixes `"USD "` onto first 5 prices | `fault injected: string-prices` (re-run `demo2` to see dropped rows jump) |
| `python scripts/break_data.py nan-spike` | Modifies `data/raw/sales_raw.csv` | Wipes out `unit_price` and `discount_pct` on many rows | `fault injected: nan-spike` (re-run `demo4 --policy drop-all` vs `demo4`) |
| `python scripts/fix_data.py` | Rewrites `data/raw/*.csv` | Calls `generate_all()` and removes `.fault_state.json` | `Restored 4 clean raw datasets to data/raw/` |
| `python exercises/starter_sales_cleaning.py` | `data/raw/sales_raw.csv` | Student exercise file (fails assertions until TODOs are completed) | `AssertionError` until solved, then `PASS` |
| `python exercises/starter_customer_merge.py` | `sales_raw.csv` + `customers_acquired.csv` | Student exercise for post-acquisition merge & segment summary | `AssertionError` until solved, then `PASS` |
| `python exercises/starter_sensor_logs.py` | `data/raw/sensor_logs.csv` | Stretch exercise for `-999.0` sentinel cleaning & zone averages | `AssertionError` until solved, then `PASS` |
| `python -m unittest discover -s tests -v` | All code + `data/raw/*.csv` + `demos/*.py` | Runs all 17 automated unit & integration tests | `Ran 17 tests ... OK` |
