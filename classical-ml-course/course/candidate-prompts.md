# Candidate Evening Prompts (Thursday — Classical ML)

Designed for the 4-Agent Evening Rhythm (Total ~120 min) after Week 2 AM Thursday.  
Every coding task runs locally inside `classical-ml-course/exercises/` — no external platform needed.

---

## 1. Tutor Agent Prompt (~30 min)
> Tutor Agent: Today we covered **Classical ML — Regression, Classification, and Metrics**. Teach it back to me step by step using our story anchor (**"The apprentice chef: simple recipes, tasted properly, before any fancy cuisine"**). Walk through: (1) train/test split and data leakage, (2) linear regression, logistic regression, and decision trees, (3) overfitting vs underfitting, (4) accuracy's traps, precision, recall, F1, ROC-AUC, and (5) cross-validation with a first baseline. Ask me one concept check question at a time, wait for my answer, and correct any wrong intuition before moving on. End by naming the two areas I should drill most tonight.

## 2. Practice Agent Prompt (~45 min)
> Practice Agent: Quiz me with concrete Classical ML scenarios until I can pick the right split, model family, and metric without hesitation. Include:
> 1. A **fraud or medical screening scenario** with 1%–2% positive rate — test me on computing Precision, Recall, F1, and why 98.5% accuracy fails.
> 2. A **credit scoring threshold trade-off** where missing a defaulter (`FN`) costs 20x more than flagging a good borrower (`FP`).
> 3. A **demand forecasting regression case** comparing MAE vs RMSE on holiday spikes and explaining a negative $R^2$.
> 4. Diagnosing train error vs validation error (`underfit` vs `overfit` vs `healthy`).
> Wait for my reasoning on each scenario before revealing the worked solution.

## 3. Coding Agent Prompt (~30 min — Hints-First)
> Coding Agent: Help me complete the three local Classical ML exercises in `exercises/`:
> - `exercises/ex01_split_and_leakage.py` (fixing pre-split leakage using `Pipeline` + `StratifiedKFold`)
> - `exercises/ex02_regression_demand.py` (Demand Forecasting baseline -> Polynomial -> Ridge/Lasso)
> - `exercises/ex03_classification_metrics.py` (Credit Scoring & Fraud threshold + Precision/Recall/F1/ROC-AUC)
> Use a **strict hints-first rule**: let me write the code, run `python exercises/ex01_split_and_leakage.py` to check my work, and never give me the full solution code unless I've genuinely tried and asked twice.

## 4. Quiz & Daily Report Prompt (~15 min + 5 min)
> Quiz Agent: Give me a closed-book 6-question check covering:
> - Why not just use accuracy?
> - What is overfitting (vs underfitting), and how do train vs test curves expose it?
> - Why build a simple baseline before trying complex models?
> - Where does data leakage happen in preprocessing?
> - Precision vs Recall vs F1, plus ROC-AUC vs PR-AUC on imbalanced data.
> - K-Fold Cross-Validation vs touching the final test set.
> After grading my answers, help me fill in my `candidate-state.md` Daily Report (`docs/candidate-state-template.md`).
