# Instructor Guide — EDA + Data Visualization (Week 2 AM Wednesday)

## Session Blueprint (90–120 Minutes)

| Block | Time | Activity | Demo / Artifact |
| :--- | :--- | :--- | :--- |
| **1. Hook: Anscombe's Quartet** | 15 min | Show the identical summary stats first; ask students if the 4 datasets are the same. Then reveal `10_anscombe_quartet.png`. | `src/anscombe_demo.py` |
| **2. Crime Scene Walk (NumPy + Pandas)** | 25 min | Run `eda_inspector.py` live. Point out 3 duplicates, missing values in `region`/`unit_price`/`delivery_days`, and the `$95,000` + `29 days` outliers. | `src/eda_inspector.py` |
| **3. Cleaning & Grouping** | 20 min | Walk through `clean_and_group.py`. Contrast **imputing** vs. **dropping**, and **flagging** outliers vs. silent deletion. | `src/clean_and_group.py` |
| **4. Visual Storytelling (Matplotlib + Seaborn)** | 25 min | Generate all charts and open `web/index.html`. Compare histogram (mean vs. median), boxplot, violin plot, and correlation heatmap. | `src/visualize_matplotlib.py`, `src/visualize_seaborn.py`, `web/index.html` |
| **5. Student Hands-On & 5D Debrief** | 20 min | Students run `bash scripts/smoke.sh`, answer the 3-finding executive brief, and complete the Quiz Agent check. | `tests/test_eda.py` |

## Live Teaching Prompts (WBL 5A–5D)

- **5A (Before Class):** Verify environment and generate a 3-bullet warm-up hook from `agents/prompts-bank/instructor-prompts.md`.
- **5B (Live Concept):** Explain *Mean vs. Median* using the "Bill Gates walks into a coffee shop" story before showing `03_order_amount_hist.png`.
- **5C (Live Debugging):** Intentionally break a column name or skip `.drop_duplicates()` and have the class diagnose the symptom.
- **5D (End of Class):** Collect a 2-sentence takeaway from each student and update their `DAILY REPORT`.
