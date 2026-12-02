---
name: setup-data-class
description: Instructor setup for the NumPy + Pandas (Working With Data) course. Use when an instructor wants to prepare their machine for teaching, says "set up the class", "get ready to teach", or datasets/demos are missing. Checks Python, NumPy, Pandas, generates deterministic raw CSVs, runs the smoke test, and reports readiness.
---

# Instructor setup

Gets the instructor's machine ready to teach Week 2 AM Tuesday (NumPy + Pandas). The work is done by `scripts/setup.py`; your job is to run it, interpret the result, and fix what you safely can.

## Steps

1. **Run the setup script** from the repo root:
   ```bash
   python scripts/setup.py
   ```
   (If `.venv` is not created and packages are missing, run `python scripts/setup.py --venv`.)
2. **Handle the exit code:**

| Exit | Meaning | What to do |
|---|---|---|
| 0 | Ready | Go to step 3 |
| 10 | Python < 3.10 | Ask the instructor to install Python 3.10+ (`python --version`). |
| 11 | `.venv` / `pip` failed | Inspect the pip error (offline cache, permissions) and guide them. |
| 12 | `numpy` / `pandas` missing | Run `python scripts/setup.py --venv` (or `pip install -r requirements.txt`). |
| 13 | Dataset generation failed | Run `python data/generate_data.py` and read the traceback. |
| 14 | Smoke test failed | Show the `FAIL` lines from `scripts/smoke.py`, investigate against `src/workshop_toolkit.py`, re-run. |

3. **Check the teaching environment** (report each as ready or missing):
   - `docs/course-toc.md` exists
   - Raw datasets exist in `data/raw/` (`sales_raw.csv`, `customers_main.csv`, `customers_acquired.csv`, `sensor_logs.csv`)
   - All 4 demos in `demos/` run cleanly (`python scripts/smoke.py`)
   - Tests pass (`python -m unittest discover -s tests -v` or `pytest -q`)
4. **Report a short readiness checklist**, with exact demo run commands and how to reset (`python scripts/fix_data.py` or `python scripts/setup.py --reset`).
5. **Point to the next step:** the instructor starts teaching with `"teach module 1"` (skill `teach-data-class`).

## Rules
- Idempotent: running again on a healthy setup is safe and quick.
- `--reset` regenerates `data/raw/*.csv` from scratch, clearing any injected faults.
- Do not modify `src/workshop_toolkit.py` or `demos/` silently just to pass setup; explain any fix first.
