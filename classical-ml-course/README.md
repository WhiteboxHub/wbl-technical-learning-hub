# Classical ML — Regression, Classification, and Metrics (Week 2 AM — Thursday)

> **AI-Co-Piloted Course Module** inside `wbl-technical-learning-hub`.  
> Works cleanly with **Claude Code**, **Antigravity**, **Codex/ChatGPT**, or standalone terminal instruction.

**Story anchor throughout the session:**  
**"The apprentice chef: simple recipes, tasted properly, before any fancy cuisine."**

- *Tasting in the test kitchen* = evaluating on a held-out **validation / test split**, never on the batter you memorized (**training data**).
- *Peeking at the food critic's scorecard* = **data leakage** (fitting scalers/imputers before splitting).
- *Memorizing Tuesday's 5 quirky diners* = **overfitting** (high variance, fails on Wednesday); *serving plain boiled water to everyone* = **underfitting** (high bias).
- *Fooling yourself with a silent fire alarm* = **the accuracy trap** (99% quiet = 99% accurate, catches 0 fires/fraud).
- *Cooking a clean benchmark omelet before molecular gastronomy* = building a **baseline** first and making every model beat it under **cross-validation**.

---

## Approved Session Outline (~3 Hours + Break)

| Act / Module | Topic | Timing | Primary Demo / Activity |
|---|---|---|---|
| **Act 1** | [00-session-intro.md](course/modules/00-session-intro.md) — The Apprentice Chef & ML Landscape | ~15 min | Preview `demos/demo1_overfitting_polynomials.py` |
| **Topic 1** | [01-splitting-and-data-leakage.md](course/modules/01-splitting-and-data-leakage.md) — Train/Val/Test Split, Stratification & Leakage | ~25 min | `demos/demo0_leakage_trap.py` |
| **Topic 2** | [02-regression-and-regularization.md](course/modules/02-regression-and-regularization.md) — Linear/Polynomial Regression, Overfitting, Ridge/Lasso, MAE/RMSE/$R^2$ | ~35 min | `demos/demo1_overfitting_polynomials.py` (**Demo 1**) |
| **Topic 3** | [03-classification-and-trees.md](course/modules/03-classification-and-trees.md) — Logistic Regression, Decision Trees & Classical Model Family | ~35 min | Credit Scoring & Sensor Maintenance models |
| *Break* | *10-minute class break* | ~10 min | — |
| **Topic 4** | [04-metrics-and-imbalanced-data.md](course/modules/04-metrics-and-imbalanced-data.md) — Accuracy Trap, Confusion Matrix, Precision/Recall/F1, ROC-AUC, Cost | ~35 min | `demos/demo2_accuracy_trap_fraud.py` (**Demo 2**) |
| **Topic 5** | [05-cross-validation-and-baselines.md](course/modules/05-cross-validation-and-baselines.md) — K-Fold CV, Baseline-First & Hyperparameter Tuning | ~25 min | `demos/demo3_baseline_to_tuned.py` (**Demo 3**) |
| **Act 3** | [06-session-conclusion.md](course/modules/06-session-conclusion.md) — Story Retell, Oral Exit Check & Evening Rhythm | ~15 min | 3 Exit Check questions + Evening prompts |

---

## Guides & References

### Instructor Resources
- [Class-Day Quickstart](docs/class-day-quickstart.md) — 5-minute pre-flight checklist
- [Instructor Steps](instructor-steps.md) — live session commands (`next`, `back`, `repeat`, `answer`, `jump`)
- [Instructor Guide](docs/instructor-guide.md) — 5A–5D playbook, metaphors, common misconceptions, setup fixes
- [Course Table of Contents](docs/course-toc.md) — beat-by-beat map, timing, and slide alignment
- [Slide Map](course/slides/classical-ml-slide-map.md) — exact slide references to *ML Fundamentals* (pp. 145–397, 470)

### Candidate (Student) Resources
- [Student Guide](docs/student-guide.md) — Windows/Mac/Linux local setup, cheat sheet, real-world scenarios, study plan
- [Candidate Evening Prompts](course/candidate-prompts.md) — Tutor, Practice, Coding (hints-first), Quiz, and Daily Report prompts
- [Candidate State Template](docs/candidate-state-template.md) — progress tracker & end-of-day report format
- [Hands-On Exercises](exercises/README.md) — 3 local Python labs (`# TODO` starter tasks + reference solutions)

---

## Quick Start (Local Python — No Docker Required)

Requires **Python 3.10+** with `numpy`, `scikit-learn`, `scipy`, and `pytest`.

```bash
# 1. Verify environment, generate CSV datasets, and run end-to-end smoke test
python scripts/setup.py

# 2. Run the 3 required live classroom demos (< 2 seconds each)
python demos/demo1_overfitting_polynomials.py
python demos/demo2_accuracy_trap_fraud.py
python demos/demo3_baseline_to_tuned.py

# Bonus leakage demo for Topic 1
python demos/demo0_leakage_trap.py

# 3. Run the automated verification suite
pytest -q
```

Cross-platform wrappers (`scripts/setup.sh`, `scripts/setup.ps1`, `scripts/smoke.sh`, `scripts/smoke.ps1`) are also included.

---

## Real-World Scenarios Included
1. **Demand Forecasting (Regression):** Daily bakery & retail demand prediction (`data/raw/demand_forecasting.csv`).
2. **Credit Scoring (Binary Classification):** Loan default risk scoring with logistic regression & decision trees (`data/raw/credit_scoring.csv`).
3. **Predictive Maintenance (Classification on Machine Sensors):** Early failure detection from vibration, temperature, and torque telemetry (`data/raw/predictive_maintenance.csv`).
4. **Imbalanced Fraud Detection (Metrics & Thresholding):** Extreme class imbalance (~1.5% fraud) demonstrating why 98.5% accuracy can mean 0% fraud caught (`data/raw/fraud_transactions.csv`).

---

## Repository Layout
```text
classical-ml-course/
├── .claude/skills/          # setup-ml-basics-class, teach-ml-basics-class, setup-candidate, practice-classical-ml
├── course/
│   ├── candidate-prompts.md # Tutor, Practice, Coding, Quiz, Daily Report prompts
│   ├── modules/             # 00-session-intro.md .. 06-session-conclusion.md (beat-by-beat + 5A-5D)
│   └── slides/              # Slide map matching the ML presentation deck
├── data/
│   ├── generate_datasets.py # Deterministic CSV generator
│   └── raw/                 # Generated CSV datasets for exercises and demos
├── demos/                   # Demo 0..3 runnable scripts with live variation CLI flags
├── docs/                    # Quickstart, TOC, Instructor Guide, Student Guide, Candidate State template
├── exercises/               # 3 hands-on TODO exercises + solutions/
├── scripts/                 # setup.py (.sh/.ps1) and smoke.py (.sh/.ps1)
├── src/kitchen_ml/          # Reusable ML helpers (datasets, preprocessing, regression, classification, metrics)
├── tests/                   # Comprehensive pytest suite
├── AGENTS.md                # Shared assistant instructions across Claude Code / Antigravity / Codex
├── instructor-steps.md      # Day-of quick reference
├── pyproject.toml
└── requirements.txt
```
