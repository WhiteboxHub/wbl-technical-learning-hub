# Module 3 — Joins, Group-By ("Sorting Mail"), Pivot & Missing-Value Decisions

Teach-skill content file. Format is described in `.claude/skills/teach-data-class/SKILL.md`.
Deck: `Data Analysis` presentation (`Course Material > Presentations`).
Story anchor: **The workshop — NumPy is the power tool, Pandas is the workbench with labelled drawers.**
Environment: Local Python (`python scripts/setup.py` READY; `sales_raw.csv` + `customers_acquired.csv` present).
Time: about 55 minutes with demos and questions.

## Objectives
By the end of Module 3, candidates can detect and fix a row-exploding `merge`, use `groupby`/`agg`/`pivot_table` to answer business questions, and make + document deliberate missing-value decisions.

---

### Beat 3.1 — Demo-First: The Two-Table Join That Goes Wrong (Row Explosion)
- **Slides:** `Data Analysis` (Merging / Joining) · Supplement: "Week 1 SQL Joins Meet Pandas `merge(..., validate=)`"
- **Say:**
  - Remember Wednesday of Week 1 (The Wedding Guest Lists): a wrong JOIN duplicates rows and lies to your boss.
  - Real scenario: your company acquires another business, and you merge `sales` with `customers_acquired.csv` on `customer_id`.
  - Watch what happens when we run a naive `sales.merge(customers_acquired, on="customer_id", how="left")` without checking key uniqueness first.
- **Demo (run: agent):** run the broken-then-fixed join demo, then show the strict `validate="many_to_one"` variation.
  ```bash
  python demos/demo3_broken_join.py
  python demos/demo3_broken_join.py --strict
  ```
  **Point out:**
  - Clean sales had **17** rows; the naive join silently grew rows and inflated total revenue because `C001` and `C003` appear **twice** in `customers_acquired.csv` (a many-to-many join!).
  - Passing `validate="many_to_one"` makes Pandas fail loudly with `MergeError` instead of silently lying.
  - Fix: inspect `.duplicated(subset=["customer_id"])`, sort by `updated_at`, keep the latest row per customer (`drop_duplicates(subset=["customer_id"], keep="last")`), then `merge(..., validate="many_to_one")`.
- **Ask:**
  - Q: Your join doubled the row count. What happened, and what do you check first? — A: Duplicate keys on one (or both) sides created a many-to-many join; check key uniqueness with `.duplicated()` or `validate="many_to_one"` before trusting the result.
  - Q: Why is a silent row inflation more dangerous than a Python crash? — A: A crash stops the pipeline; a silent row explosion ships wrong revenue numbers to leadership.
- **Done when:** candidates can diagnose duplicate keys and name `validate="many_to_one"`.

### Beat 3.2 — Group-By & Pivot: "Sorting Mail into Labelled Drawers"
- **Slides:** `Data Analysis` (GroupBy & Pivot Tables)
- **Say:**
  - How do you explain `groupby` without hand-waving? **Sorting mail into labelled drawers, then counting each drawer.**
  - Step 1 (**Split**): sort rows into drawers by key (e.g., `region`).
  - Step 2 (**Apply**): run an aggregation on each drawer (`sum`, `count`, `mean`, or named `.agg(...)`).
  - Step 3 (**Combine**): hand back one clean summary table.
  - A **`pivot_table`** is simply two drawers at once: one on the rows (`region`), one on the columns (`category`), with values aggregated inside each cell.
- **Demo (run: agent):**
  ```bash
  python demos/demo4_groupby_pivot.py
  ```
  **Point out:** `groupby("region").agg(...)` produces one row per region with orders, units, total revenue, and average order; `pivot_table` turns the same data into a Region × Category matrix with `fill_value=0.0`.
- **Ask:**
  - Q: When would you pick `pivot_table` over a single-column `groupby`? — A: When comparing a metric across two categorical dimensions simultaneously (e.g., region on rows × category on columns).
  - Q: In `groupby("region").agg(total_rev=("net_revenue", "sum"))`, what are the "drawers" and what is the "count"? — A: Each unique `region` is a drawer; summing `net_revenue` inside each drawer is the count/summary.
- **Done when:** candidates can write a multi-metric `.groupby(...).agg(...)` and a `pivot_table`.

### Beat 3.3 — Missing Values: Find Them, Decide, Document the Decision
- **Slides:** `Data Analysis` (Missing Data) · Supplement: "Why Blind `dropna()` Destroys Signal"
- **Say:**
  - Beginners treat missing values (`NaN`/`NaT`) with one reflex: `df.dropna()` or `df.fillna(0)`. Both are dangerous!
  - Example from our sales data:
    - `discount_pct` is `NaN` on 7 orders — **why?** Because no promo code was used! Filling `0.0` is accurate. Blindly calling `dropna()` would delete ~40% of real revenue!
    - `unit_price` is `NaN` on `ORD-1007` — filling `0.0` would pretend we gave away 4 furniture items for free. Dropping (or flagging for upstream lookup) is honest.
  - The 3-step rule: **(1) Find them** (`isna().sum()`), **(2) Decide** based on *how many*, *why* they are missing, and *what the model/analysis needs*, and **(3) Document the decision** right in the pipeline/report.
- **Demo (run: agent):** run the deliberate `--policy drop-all` variation and compare against the documented pipeline.
  ```bash
  python demos/demo4_groupby_pivot.py --policy drop-all
  python demos/demo4_groupby_pivot.py
  ```
  **Point out:** `--policy drop-all` throws away half the dataset because `discount_pct` was `NaN`; the documented policy keeps every valid sale and explicitly explains each column's rule.
- **Ask:**
  - Q: Delete or impute missing values? — A: It depends on how many, why they are missing, and what the model/analysis will do — the decision must be deliberate and documented.
  - Q: In `sensor_logs.csv`, temperature has `-999.0`. Is that a real reading or a missing value? — A: A sentinel missing value; convert `-999.0` to `np.nan` first so it never skews `mean()` or `min()`.
- **Done when:** candidates can inspect `isna().sum()`, pick delete vs impute for two different columns, and justify both in writing.

---

## Exercise (candidates, ~15 min)
Complete `exercises/starter_customer_merge.py`:
1. Inspect `customers_acquired.csv` for duplicate `customer_id` rows.
2. Deduplicate keeping the most recent `updated_at` record, then merge cleanly with `validate="many_to_one"`.
3. Compute total revenue by `segment` using `groupby` and verify merged total revenue equals pre-merge revenue.

## Done-check (instructor asks the room; agent records the result)
1. Explain why a merge can silently double rows and how `validate=` prevents it.
2. Explain `groupby` in the "sorting mail into labelled drawers" story.
3. Explain why `df.dropna()` across the whole table is wrong for `discount_pct`.
4. Confirm `exercises/starter_customer_merge.py` passes locally.

## Clean-up
No raw files modified; proceed to `04-consolidation-clinic.md`.
