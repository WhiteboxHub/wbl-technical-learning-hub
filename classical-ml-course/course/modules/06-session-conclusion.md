# Module 6 — Act 3: Conclusion, Oral Exit Check & Evening Rhythm

Teach-skill content file. Act 3 closing (~15 min) of Week 2 AM Thursday.  
Story anchor: *"The apprentice chef who tastes honestly earns the right to cook fancy cuisine."*  
Time: **~15 minutes**.

## Objectives
Consolidate the morning's 5 pillars through the story retell, verify mastery with the 3-question Oral Exit Check, and launch candidates cleanly into the Evening 4-Agent Rhythm and tomorrow's Deep Learning / MLOps modules.

---

### Beat 6.1 — 1-Minute Story Retell & 3 Things That Survive the Night
- **Say (let candidates fill in the blanks):**
  - *"Our apprentice chef started the morning tasting soup from their own spoon..."*
    - **Truth 1 (Splitting & Leakage):** Lock the critic's **Test** scorecard outside the prep kitchen, and never leak test stats into `fit()` (put scalers/imputers inside `Pipeline`).
    - **Truth 2 (Generalization & Metrics):** Low training error means nothing if Test RMSE spikes (**overfitting**); and 98.5% **accuracy** means zero caught fraud when classes are imbalanced (use **Precision, Recall, $F_1$, PR/ROC-AUC, MAE/RMSE/$R^2$** tied to business cost).
    - **Truth 3 (CV & Baseline First):** Measure stability across **Cross-Validation** folds, and cook a clean simple **baseline** before adding complexity.

---

### Beat 6.2 — Oral Exit Check (Hold Answers Until `answer` Is Typed!)

Read all 3 questions aloud to the room. Wait for candidates to answer in their own words before revealing keys.

1. **Q:** Why not just use accuracy?
   - **A:** On imbalanced datasets (like 1.5% fraud or 5% machine failure), a useless model that always predicts the majority class can score 95%–98.5% accuracy while catching **zero** positive cases (0% Recall). Accuracy also treats False Positives and False Negatives as equal, ignoring asymmetric business costs.
2. **Q:** What is overfitting?
   - **A:** When a model memorizes training data patterns *plus noise* (too complex, e.g., high-degree polynomial or unconstrained deep decision tree), achieving tiny training error but failing badly on unseen validation/test data (high variance).
3. **Q:** Why build a baseline first?
   - **A:** A simple baseline (e.g., `Dummy` floor followed by plain Linear/Logistic Regression in a `Pipeline`) verifies your split, preprocessing, and metric code work without bugs or leakage, sets the minimum score every complex model must beat, and often reveals whether complex models are even worth their cost.

---

### Beat 6.3 — Evening Rhythm & Next-Session Bridge
- **Say:**
  - **Tonight's Local Workflow (no external lab needed):**
    1. Run `python scripts/setup.py --student` if not yet verified.
    2. Complete `exercises/ex01_split_and_leakage.py`, `ex02_regression_demand.py`, and `ex03_classification_metrics.py` using `course/candidate-prompts.md` (hints-first!).
    3. Finish with the Quiz prompt and update `candidate-state.md`.
  - **Tomorrow's Hook (Deep Learning & Week 2 PM Production ML):** *"Neural networks and production ML pipelines look dramatic—but every single epoch, checkpoint, and drift monitor tomorrow still obeys the exact train/val/test, overfitting, and metric laws you mastered today."*
