---
name: setup-candidate
description: Candidate (student) local setup for the NumPy + Pandas course. Use when a candidate wants to get their laptop ready for class, says "set up my environment", "numpy or pandas won't import", or needs to reset their datasets. Walks them through Python, venv, packages, datasets, and their first demo run locally.
---

# Candidate setup

Get a learner from a fresh laptop (Windows, macOS, or Linux) to their first successful local NumPy + Pandas run. Be friendly and concrete; explain what each step does in one short sentence before running it.

## Steps

1. **Check Python and run setup** from the `numpy-pandas-course` folder:
   ```bash
   python scripts/setup.py
   ```
   (On macOS/Linux, `python3 scripts/setup.py` or `bash scripts/setup.sh`.)
2. **If packages are missing (exit 12)**, create the local virtual environment and install dependencies:
   ```bash
   python scripts/setup.py --venv
   ```
   On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1` (if blocked by execution policy, run `.venv\Scripts\python.exe ...` directly or use Git Bash `source .venv/Scripts/activate`). On macOS/Linux: `source .venv/bin/activate`.
3. **Handle exit codes:**
   - `10`: Python 3.10+ missing — direct them to python.org (do not install globally for them without consent).
   - `11`: `.venv` or `pip` failed — inspect error (network/proxy/disk) and explain plainly.
   - `13`: Dataset generation failed — inspect `data/generate_data.py` output.
   - `14`: Smoke test failed — inspect `FAIL` lines from `scripts/smoke.py`.
4. **First run, together.** Once `READY` prints, have them run:
   ```bash
   python demos/demo1_timing_race.py
   ```
   Point out the loop vs. vectorised speedup and the broadcasting output.
5. **Confirm and wrap up** with how to reset datasets (`python scripts/fix_data.py`) and how to run tests (`python -m unittest discover -s tests -v` or `pytest -q`).

## Rules
- Never edit course files, answer keys, or exercise solutions during setup.
- Never solve issues silently: say what broke and what changed.
- Keep everything local — no cloud notebooks required.
