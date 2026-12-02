# Instructor Guide

Week 2 AM — Tuesday: **NumPy + Pandas — Working With Data**, taught with an AI co-pilot and a shared **Workshop Retail & Operations** dataset.

**In a hurry? See the [Class-day quick start](class-day-quickstart.md).**

---

## 1. How the course works
- **You teach; the agent co-pilots.** It keeps the beat plan, runs or hands over demos, holds answers until you ask, and logs `.class/progress.md`.
- **Story anchor (use in Intro, every topic change, and Conclusion):**
  > *"The workshop: NumPy is the power tool, Pandas is the workbench with labelled drawers."*
- **Three-act structure (~3 hours total):**
  1. **Intro (15 min):** Hook with the workshop story, show the finished regional summary first (`demo4_groupby_pivot.py`), name the 3 questions.
  2. **Topics (~2 hrs 15, demo-first and concept-second):** Modules 1–3 plus Fault Clinic (Module 4).
  3. **Conclusion (15 min):** 1-minute workshop recap, 3 takeaways, loud Exit Check (3 questions), Wednesday EDA hook (*"the detective's walk through the crime scene"*).

| # | Module | Teach script | Live demos | Start / Reset |
|---|---|---|---|---|
| 1 | NumPy: The Power Tool | ready | `demo1_timing_race.py` | `python scripts/setup.py` |
| 2 | Pandas: The Workbench | ready | `demo2_dirty_csv_cleaning.py` | `python scripts/setup.py` |
| 3 | Joins, Group-By & Missing Values | ready | `demo3_broken_join.py`, `demo4_groupby_pivot.py` | `python scripts/setup.py` |
| 4 | Fault Clinic & Exit Check | ready | `break_data.py` + `fix_data.py` | `python scripts/fix_data.py` |

## 2. Two Places Candidates Most Often Get Lost (from Week 2 AM Guide)
1. **Broadcasting shape alignment (Beat 1.4):** Candidates assume `(2, 3)` + `(2,)` works because `2 == 2`. Use `demo1_timing_race.py --bad-shape` and remind them: NumPy compares shapes **right to left**; trailing dimensions must match or be `1`.
2. **Silent many-to-many join explosion (Beat 3.1):** Candidates trust `.merge()` whenever it doesn't crash. Always run `demo3_broken_join.py` first without `validate=` so they feel the fake revenue inflation, then show `validate="many_to_one"`.

## 3. Running the Class
Say **"teach module 1"** (skill `teach-data-class`).
- Ask/confirm screen-sharing mode so answers stay hidden until `answer`.
- Controls: `next`, `back`, `repeat`, `skip`, `answer [n]`, `more`, `status`, `take over`, `jump <beat>`, `end`.

## 4. Official PDF Exit Check (with Answers)
1. **Q: What does broadcasting do?**
   **A:** It lets NumPy apply operations across arrays of different shapes by stretching the smaller one along missing dimensions.
2. **Q: Your join doubled the row count. What happened?**
   **A:** Duplicate keys on one side — a many-to-many join; check key uniqueness before merging.
3. **Q: Delete or impute missing values?**
   **A:** It depends on how many, why they are missing, and what the model will do — the decision must be deliberate and documented.

## 5. Tutor Agent Prompt to Assign After Class
> `Tutor Agent: Today we covered NumPy + Pandas - Working With Data. Teach it back to me using the story anchor (The workshop: NumPy is the power tool, Pandas is the workbench with labelled drawers). Ask me one question at a time, wait for my answer, and correct me before moving on. Do not do my assignment. End by naming my two weakest points today.`

## 6. Troubleshooting (Windows, Mac, Linux)
| Symptom | Fix |
|---|---|
| `numpy` or `pandas` not found (exit 12) | `python scripts/setup.py --venv` |
| Windows `python` opens Microsoft Store | Install Python 3.10+ from python.org with "Add to PATH", or use `py -3 scripts/setup.py` |
| PowerShell blocks `.venv\Scripts\Activate.ps1` | Run `.venv\Scripts\python.exe ...` directly (no activation needed) or use Git Bash |
| Demo output looks weird after Module 4 | `python scripts/fix_data.py` restores deterministic `data/raw/*.csv` |
| Tests fail | Run `python -m unittest discover -s tests -v` to see which check failed |
