# Class-Day Quick Start (5 Minutes)

For **Classical ML — Regression, Classification, and Metrics** (Week 2 AM — Thursday).  
Full reference: [Instructor Guide](instructor-guide.md).

## 1. Pre-Flight Check (5 min before room opens)

```bash
cd classical-ml-course
python scripts/setup.py
```

Wait until you see **`READY`**. Then smoke-check the 3 mandatory live demos in your terminal:

```bash
python demos/demo1_overfitting_polynomials.py
python demos/demo2_accuracy_trap_fraud.py
python demos/demo3_baseline_to_tuned.py
```

Each runs in **under 2 seconds**.

## 2. Open Your Slides

Open your *ML Fundamentals* presentation PDF alongside `course/slides/classical-ml-slide-map.md`:
- Pipeline, Cleaning, Imputation, Splitting & CV: slides `147–200`
- Scikit-Learn `Estimator`, `Transformer`, `Pipeline`, Scaling, `model_selection`: slides `201–238`
- Regression, Regularization, Bias-Variance, MAE/MSE/RMSE/$R^2$: slides `239–270`
- Logistic Regression, Confusion Matrix, Accuracy Trap, Precision/Recall/F1, ROC-AUC: slides `271–302`
- SVM, KNN, Naive Bayes, Decision Trees, Random Forest, Gradient Boosting & Model Selection Matrix: slides `303–397`, `470`

## 3. Start Teaching

In Claude Code / Antigravity (opened inside `classical-ml-course/`):
1. Type **"start class"** (or **"teach module 0"**).
2. Confirm **"yes"** when asked *"Is your screen shared?"* so answers stay hidden.
3. Run each demo **first** (`demo0` -> `demo1` -> `demo2` -> `demo3`), let the room react to the numbers, then walk the concept slides.
4. Keep the story anchor alive at every transition:  
   **"The apprentice chef: simple recipes, tasted properly, before any fancy cuisine."**

## 4. Live Session Pacing (~3 Hours + Break)

| Block | Module | Target Time |
|---|---|---|
| Act 1 | Module 0 — Story Hook & Preview | 15 min |
| Topic 1 | Module 1 — Train/Val/Test Split & Data Leakage | 25 min |
| Topic 2 | Module 2 — Linear/Poly Regression, Overfitting, Ridge/Lasso, Metrics | 35 min |
| Topic 3 | Module 3 — Logistic Regression, Decision Trees & Classical Models | 35 min |
| Break | 10-minute stretch break | 10 min |
| Topic 4 | Module 4 — Accuracy Trap, Confusion Matrix, Precision/Recall/F1, ROC/PR-AUC | 35 min |
| Topic 5 | Module 5 — Cross-Validation & First Baseline | 25 min |
| Act 3 | Module 6 — Retell, Exit Check & Evening Prompts | 15 min |

## 5. Close Out

At the end of Act 3:
1. Ask all 3 Exit Check questions out loud before hitting `answer`.
2. Direct candidates to `docs/student-guide.md`, `exercises/`, and `course/candidate-prompts.md`.
3. Hand off the **Friday hook**: *"Tomorrow morning (PyTorch/Deep Learning) and this afternoon (MLOps), we build on today's baselines and metrics — neural nets and production pipelines still obey the exact same split, leakage, and metric rules."*
