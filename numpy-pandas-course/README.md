# NumPy + Pandas — Working With Data (Course Repo)

Week 2 AM (Tuesday) of the Whitebox Learning Agentic AI Engineering Program.
Running example: **Workshop Retail & Operations** (messy sales CSVs, post-acquisition customer tables, and warehouse sensor logs).
Story anchor: **The workshop — NumPy is the power tool, Pandas is the workbench with labelled drawers.**

## Guides
- [Complete Code & Data Walkthrough](docs/walkthrough-guide.md) — plain-English explanation of every file, raw dataset, cleaning step, and command
- [Class-day quick start](docs/class-day-quickstart.md) — 5-minute instructor checklist
- [Instructor Guide](docs/instructor-guide.md) — setup, running a class with the co-pilot, 3-act story script, troubleshooting
- [Student Guide](docs/student-guide.md) — laptop setup (Win/Mac/Linux), NumPy + Pandas cheat sheet, evening 4-agent prompts, exercises
- [Course Table of Contents](docs/course-toc.md) — modules, beats, demos, and `Data Analysis` slide alignment

## Start and Verify Locally
Requires Python 3.10+ (runs locally — no Docker or Colab needed).

```bash
python scripts/setup.py          # checks Python/packages, generates data/raw/*.csv, runs smoke test
```

If `numpy` or `pandas` are not installed yet:

```bash
python scripts/setup.py --venv   # creates .venv, installs requirements.txt, generates data, runs smoke test
```

Run the 4 live classroom demos (each runs in < 2 seconds):
```bash
python demos/demo1_timing_race.py        # Loop vs Vectorised race + broadcasting (--size, --bad-shape)
python demos/demo2_dirty_csv_cleaning.py # Live dirty CSV cleaning (--raw-only, --show-bug)
python demos/demo3_broken_join.py        # Duplicate-key row explosion -> fixed (--strict, --fix-only)
python demos/demo4_groupby_pivot.py      # GroupBy ("sorting mail"), pivot_table, missingness (--policy drop-all)
```

Run the test suite:
```bash
python -m unittest discover -s tests -v
# or if pytest is installed:
pytest -q
```

Reset raw datasets back to baseline: `python scripts/fix_data.py` (or `python scripts/setup.py --reset`).

## Layout
```text
requirements.txt             numpy, pandas, pytest
data/generate_data.py        deterministic generator for messy CSVs
data/raw/                    sales_raw.csv, customers_main.csv, customers_acquired.csv, sensor_logs.csv
src/workshop_toolkit.py      reference cleaning, broadcasting, safe merge, and aggregation helpers
demos/                       4 runnable classroom demos with live --variation flags
exercises/                   candidate starter scripts + solutions/
scripts/setup.py (.sh)       prerequisite checks + venv + data generation + smoke test
scripts/smoke.py (.sh)       end-to-end verification of imports, datasets, pipeline, and demos
scripts/break_data.py        Module 4 fault injector (duplicate-keys, string-prices, nan-spike)
scripts/fix_data.py          restores deterministic clean raw datasets
tests/                       unit + integration tests (unittest & pytest compatible)
course/modules/              01-numpy-power-tool.md .. 04-consolidation-clinic.md
docs/                        TOC, instructor/student guides, Candidate State & Daily Report templates
.claude/skills/              setup-data-class, teach-data-class (instructors); setup-candidate, practice-data (candidates)
```
