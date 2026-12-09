---
name: setup-ml-basics-class
description: Instructor setup for the Classical ML (Regression, Classification, Metrics) course. Use when an instructor says "set up the class", "get ready to teach", or needs to verify Python, scikit-learn, datasets, and demos before class.
---

# Instructor Setup — Classical ML (Week 2 AM — Thursday)

Prepares the instructor's local Python environment and verifies every classroom demo, dataset, and test runs cleanly in under 5 seconds.

## Steps

1. **Run the setup script** from `classical-ml-course/`:
   ```bash
   python scripts/setup.py
   ```
   (On Windows, if `python3` opens the Microsoft Store, use `python` or `py -3`.)
2. **Interpret the exit code:**

| Exit | Meaning | Action |
|---|---|---|
| 0 | `READY` | Proceed to Step 3 |
| 10 | Python < 3.10 | Ask the instructor to install Python 3.10+ (do not alter global Python silently) |
| 11 | Missing `numpy`, `scikit-learn`, `scipy`, or `pytest` | Offer `python scripts/setup.py --venv` or `pip install -r requirements.txt` inside a virtual environment |
| 12 | Dataset generation failed | Inspect `data/generate_datasets.py` permissions and retry |
| 13 | Smoke check failed | Show the `[FAIL]` line from `python scripts/smoke.py`, inspect, fix, and re-run |

3. **Verify teaching readiness checklist:**
   - `course/slides/classical-ml-slide-map.md` exists (slide deck pages `145–397`, `470`)
   - All 4 CSV files exist under `data/raw/`
   - `python demos/demo1_overfitting_polynomials.py` prints training vs test RMSE curve cleanly
   - `python demos/demo2_accuracy_trap_fraud.py` shows ~98.5% accuracy / 0% recall trap clearly
   - `python demos/demo3_baseline_to_tuned.py` compares Dummy baseline -> Linear/Logistic -> Tuned CV
   - `pytest -q` passes 100%
4. **Report READY** with the 3 quick commands to start teaching (`teach module 0` .. `teach module 6`).

## Rules
- Idempotent: safe to re-run at any time.
- Never alter `exercises/` or `src/kitchen_ml/` without telling the instructor.
