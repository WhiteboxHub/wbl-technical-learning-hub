---
name: setup-candidate
description: Candidate (student) environment setup for the Classical ML course. Use when a learner says "set up my environment", "my script won't run", or wants to verify Python, scikit-learn, datasets, and exercises before practice.
---

# Candidate Setup — Classical ML

Helps a learner go from a fresh laptop (Windows, macOS, or Linux) to passing their first local Classical ML setup check.

## Steps

1. **Explain first in one sentence**, then run:
   ```bash
   python scripts/setup.py --student
   ```
   (On Windows, if `python3` triggers Microsoft Store, use `python` or `py -3`.)
2. **Troubleshoot by exit code:**
   - **Exit 10:** Python < 3.10 — guide them to install Python 3.10+ from python.org (check "Add Python to PATH" on Windows).
   - **Exit 11:** Missing packages (`numpy`, `scikit-learn`, `scipy`) — guide them to create a virtual environment (`python scripts/setup.py --venv` or `python -m venv .venv` + `pip install -r requirements.txt`). Never global-pip-install without asking.
   - **Exit 12/13:** Re-generate clean CSVs with `python data/generate_datasets.py` and re-run `python scripts/smoke.py`.
3. **Run one quick taste check together:**
   ```bash
   python demos/demo1_overfitting_polynomials.py --degree 12
   ```
   Point out the gap between Training RMSE (near zero — memorized!) and Test RMSE (huge error — ruined dish!).
4. **Wrap up** with links to:
   - `exercises/README.md` (3 local coding tasks)
   - `course/candidate-prompts.md` (Tutor, Practice, Coding, Quiz, Daily Report prompts)
   - `docs/candidate-state-template.md` (`candidate-state.md`)

## Rules
- Never open or reveal `exercises/solutions/` during setup.
- Never solve exercises silently; explain every command clearly.
