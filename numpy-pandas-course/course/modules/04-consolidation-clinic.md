# Module 4 — Fault Clinic, Real Scenarios, Conclusion & Exit Check

Teach-skill content file. Format is described in `.claude/skills/teach-data-class/SKILL.md`.
Deck: none (live fault diagnosis + 3-act conclusion).
Story anchor: **The workshop — NumPy is the power tool, Pandas is the workbench with labelled drawers.**
Environment: Local Python (`python scripts/setup.py` READY; `scripts/break_data.py` and `scripts/fix_data.py` available).
Time: about 35 minutes.

## Objectives
By the end of Module 4, candidates can diagnose three realistic data faults from terminal evidence, map today's tools onto real ML engineering scenarios, answer the 3 PDF Exit Check questions without notes, and launch their evening 4-agent loop.

---

### Beat 4.1 — Fault Clinic: Break It, Diagnose From Evidence, Fix It
- **Slides:** none
- **Say:**
  - Just like Week 1's break-it clinic, I am going to inject silent data faults into `data/raw/`.
  - Don't guess — look at the evidence (row counts, dtypes, `isna().sum()`, revenue totals) and name which workshop step caught or missed it.
- **Demo (run: agent):** inject one fault at a time, let the room diagnose from output, then run `fix_data.py`.
  ```bash
  python scripts/break_data.py duplicate-keys
  python demos/demo3_broken_join.py
  python scripts/fix_data.py

  python scripts/break_data.py string-prices
  python demos/demo2_dirty_csv_cleaning.py
  python scripts/fix_data.py

  python scripts/break_data.py nan-spike
  python demos/demo4_groupby_pivot.py --policy drop-all
  python demos/demo4_groupby_pivot.py
  python scripts/fix_data.py
  ```
  **Point out (instructor diagnosis notes):**
  - `duplicate-keys`: naive merge row count jumped even higher; `check_key_uniqueness` + `safe_merge_customers` protects the total.
  - `string-prices`: `"USD $120.50"` breaks a parser that only strips `"$"`; `clean_sales_df` flags the dropped rows immediately in `critical_rows_dropped`!
  - `nan-spike`: blind `dropna()` collapses row count dramatically; documented policy preserves valid rows and exposes the upstream spike in `unit_price` drops.
- **Ask:**
  - Q: Which audit number in `demo2` or `demo3` alerts you immediately when an upstream vendor changes format? — A: `critical_rows_dropped` in the cleaning report and row-count delta / `MergeError` in `safe_merge_customers`.
- **Done when:** candidates diagnose at least two of the three faults from terminal evidence before seeing the fix.

### Beat 4.2 — Three Real-World Scenarios
- **Slides:** Supplement: "Where You Use This Every Week"
- **Say:** Connect today's workshop directly to the PDF's three real-world jobs:
  1. **Preparing a sales dataset for forecasting, joins and all** — cleaning currency/dates, checking key uniqueness before joining store/customer tables, grouping by week/region.
  2. **Cleaning sensor logs before any model sees them** — turning `-999.0` sentinel errors into `NaN`, removing duplicate timestamps, documenting imputation so downstream ML models don't train on fake zeros.
  3. **Merging customer tables from two systems after an acquisition** — resolving duplicate customer IDs by `updated_at` and validating `many_to_one` before reporting KPIs.
- **Ask:**
  - Q: Which of today's tools protects you most in scenario 3 (post-acquisition merge)? — A: `.duplicated()` inspection + `merge(..., validate="many_to_one")` after deterministic deduplication.
- **Done when:** candidates can tie each scenario to a concrete NumPy/Pandas check.

### Beat 4.3 — Act 3: Conclusion, Exit Check & Wednesday Hook (Last 15 min)
- **Slides:** `Data Analysis` wrap-up
- **Say:**
  - **1-Minute Workshop Retelling:** *"NumPy is your power tool — one uniform dtype, vectorised math, and broadcasting across matching trailing dimensions. Pandas is your workbench with labelled drawers — `Series` and `DataFrame` let you clean messy CSVs in code, sort mail into drawers with `groupby`/`pivot_table`, guard merges against duplicate keys, and document every missing-value decision."*
  - **Three things that must survive tonight:** (1) Vectorise + broadcast instead of looping, (2) Check key uniqueness before every `merge`, (3) Never delete or fill missing values without inspecting *why* and documenting it.
  - **Tomorrow's hook (Wednesday — EDA + Data Visualization):** *"Now that the workbench is clean, tomorrow you become the detective walking the crime scene — looking at distributions, outliers, and honest charts before any model touches the data."*
- **Ask (Official PDF Exit Check — ask out loud, withhold answers until asked):**
  - Q1: What does broadcasting do? — A: It lets NumPy apply operations across arrays of different shapes by stretching the smaller one along missing dimensions.
  - Q2: Your join doubled the row count. What happened? — A: Duplicate keys on one side — a many-to-many join; check key uniqueness before merging.
  - Q3: Delete or impute missing values? — A: It depends on how many, why they are missing, and what the model will do — the decision must be deliberate and documented.
- **Done when:** all three Exit Check questions are answered cleanly without notes.

---

## Exercise (candidates, evening 4-agent loop — ~2 hours)
Follow the evening rhythm in `docs/student-guide.md`:
1. **Tutor Agent (30 min):** Retell the Workshop story (`NumPy = power tool`, `Pandas = workbench with labelled drawers`).
2. **Practice Agent (45 min):** Complete `exercises/starter_sales_cleaning.py`, `exercises/starter_customer_merge.py`, and `exercises/starter_sensor_logs.py`.
3. **Coding Agent (30 min):** Get hints-first code review on your scripts.
4. **Quiz Agent (15 min + 5 min Daily Report):** Take the closed-book quiz and send the fixed `DAILY REPORT` block.

## Done-check (instructor records the result)
1. Load and clean a messy CSV without manual edits.
2. Use `groupby`, `merge` (with key check), and `pivot_table` to answer a business question.
3. Explain broadcasting and why vectorised code is faster.
4. Explain what to check when a join doubles rows, and how to decide/document missing values.

## Clean-up
Run `python scripts/fix_data.py` and `python scripts/smoke.py` to leave the repo clean for tomorrow.
