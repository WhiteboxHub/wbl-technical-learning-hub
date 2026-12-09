# Instructor Guide — Classical ML (Week 2 AM — Thursday)

**Course:** Classical ML — Regression, Classification, and Metrics  
**Story Anchor:** *"The apprentice chef: simple recipes, tasted properly, before any fancy cuisine."*  
**Quick Checklist:** See [Class-Day Quick Start](class-day-quickstart.md).

---

## 1. How This Course Is Taught (Demo-First, Story-Anchored)

You present and guide the conversation; the AI co-pilot runs the terminal demos, tracks beats in `.class/progress.md`, and withholds answers while your screen is shared.

### The Apprentice Chef Metaphor Across Every Topic
| ML Concept | Apprentice Chef Translation |
|---|---|
| **Train / Test Split** | Practicing recipes in your prep kitchen (**train**) vs letting unfamiliar diners taste the final dish (**test**). Tasting your own batter in the pot is **testing on training data**. |
| **Data Leakage** | Peeking at tonight's secret critic scorecard while adjusting salt levels, or sharing the dining room's average seasoning with your prep bowl (`fit` before `split`). |
| **Underfitting vs Overfitting** | *Underfitting*: serving plain boiled water to every customer (fails both prep and critic). *Overfitting*: memorizing Tuesday's 5 eccentric customers (zero error Tuesday, disaster Wednesday). |
| **Regularization (Ridge / Lasso)** | Putting a strict budget on exotic spices (`alpha` penalty) so the recipe keeps only flavors that generalize. |
| **The Accuracy Trap** | Judging a kitchen fire alarm by "percent of minutes silent" (98.5% silent sounds impressive while the kitchen burns down during the 1.5% real fires). |
| **Baseline First** | Serving a clean benchmark omelet before attempting 12-step sous-vide cuisine — every fancy recipe must earn its complexity by beating the baseline on honest tasting. |

---

## 2. The 3-Act Class Structure (~3 Hours + 10-Min Break)

- **Act 1 (`00-session-intro.md`, ~15 min):** Open with the Apprentice Chef hook. Connect Wednesday's Stats & Probability (*"data shapes, spread, Bayes, signal vs noise"*) to Thursday (*"turning signal into predictions, evaluated honestly"*). Show a 30-second preview of `demo1_overfitting_polynomials.py --degree 12`.
- **Act 2 (`01`–`05`, ~150 min + 10 min break):**
  - Run each module **Demo-First -> Concept-Second**: show shocking numbers -> ask the room what happened -> reveal the wrong intuition -> unpack the mechanics + slides.
- **Act 3 (`06-session-conclusion.md`, ~15 min):** Retell the Apprentice Chef story with candidates filling in the blanks, run the 3-question **Oral Exit Check**, and assign the **Evening 4-Agent Rhythm**.

---

## 3. Live Demo Programs (`demos/`) — Prompt 5D Playbook

Every script executes cleanly in **< 2 seconds** using deterministic datasets (`random_state=42`) and prints readable tables + ASCII curves directly in the terminal.

| Demo | Command | Live Variation Flags to Show |
|---|---|---|
| **Demo 0 (Bonus, Mod 1)** | `python demos/demo0_leakage_trap.py` | `--noise-cols 400`, `--samples 300` (proves leaky feature selection/scaling fabricates fake accuracy on pure noise!) |
| **Demo 1 (Required, Mod 2)** | `python demos/demo1_overfitting_polynomials.py` | `--degree 1` (underfit), `--degree 3` (sweet spot), `--degree 14` (memorized train, explodes test), `--ridge 1.0` (regularization rescues!) |
| **Demo 2 (Required, Mod 4)** | `python demos/demo2_accuracy_trap_fraud.py` | `--fraud-rate 0.015`, `--threshold 0.50` vs `--threshold 0.15`, `--balanced`, `--cost-fn 500 --cost-fp 10` |
| **Demo 3 (Required, Mod 5)** | `python demos/demo3_baseline_to_tuned.py` | `--dataset credit` / `--dataset maintenance`, `--cv 5`, `--model all` (Dummy -> Logistic/Linear -> Tuned CV) |

---

## 4. Common Wrong Intuitions (And How to Handle Them Live)

1. **"My model got 99% accuracy, so it's ready for production!"**  
   Ask: *"In a 1% fraud dataset, what accuracy does `return 0` get?"* Run `demo2_accuracy_trap_fraud.py` immediately to break the illusion.
2. **"Degree 12 polynomial has 0.02 training RMSE vs 0.45 for Degree 3 — Degree 12 is better!"**  
   Run `demo1_overfitting_polynomials.py --degree 12` and point at the Test RMSE jumping 10x while Train RMSE nears zero.
3. **"Scaling before `train_test_split` saves typing."**  
   Run `demo0_leakage_trap.py` on pure random noise + target selection to show how pre-split leakage hallucinates signal.
4. **"Decision Trees / Random Forests always beat Logistic Regression."**  
   Run `demo3_baseline_to_tuned.py --dataset credit` and show how a scaled Logistic Regression baseline can match or beat an untuned deep tree while staying calibrated and interpretable.

---

## 5. Setup & Troubleshooting (Windows / Mac / Linux)

| Symptom | Cause | Fix |
|---|---|---|
| `python3` opens Microsoft Store on Windows | Windows app alias | Use `python` or `py -3` |
| `ModuleNotFoundError: sklearn` | Dependencies not installed | Run `python scripts/setup.py --venv` or activate `.venv` and `pip install -r requirements.txt` |
| `data/raw/*.csv` missing | Setup hasn't run yet | Run `python data/generate_datasets.py` (or `python scripts/setup.py`) |
| `No module named kitchen_ml` when running a script | Running from outside `classical-ml-course/` or without `PYTHONPATH=src` | Scripts add `src/` automatically; always run from inside `classical-ml-course/` or run `pytest -q` (uses `pyproject.toml`) |

---

## 6. Candidate Expected Outcomes & Exit Check

By the end of the morning, every candidate should be able to:
1. Split data cleanly (train/val/test) and explain **data leakage** using a real preprocessing bug.
2. Train both a **regression** and a **classification** model end-to-end using Scikit-Learn `Pipeline`.
3. Select the **right metric** for an asymmetric business cost (credit default, fraud, sensor failure, demand spikes) and justify why.

**Oral Exit Check (keep answers hidden until requested):**
1. *Why not just use accuracy?*
2. *What is overfitting?*
3. *Why build a baseline first?*
