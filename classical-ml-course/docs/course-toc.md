# Course Table of Contents — Classical ML (Week 2 AM — Thursday)

**Story Anchor:** *"The apprentice chef: simple recipes, tasted properly, before any fancy cuisine."*  
**Format:** Demo-first, concept-second (~3 hours morning block + 10 min break).  
**Slide Deck Reference:** `ML_Fundamentals` PDF (pages `145–397` and `470`).

| Module | File | Timing | Core Concepts Covered | Primary Demo |
|---|---|---|---|---|
| **Act 1** | [00-session-intro.md](../course/modules/00-session-intro.md) | 15 min | Bridge from Stats/Probability; Apprentice Chef metaphor; Supervised learning (Regression vs Classification); 3 questions of the day | Preview `demo1_overfitting_polynomials.py` |
| **1** | [01-splitting-and-data-leakage.md](../course/modules/01-splitting-and-data-leakage.md) | 25 min | Train / Validation / Test split; Why testing on training data lies; Data leakage (fitting scalers/imputers before split); Stratification & time-ordered splits; Scikit-Learn `Estimator` / `Transformer` / `Pipeline` | `demos/demo0_leakage_trap.py` |
| **2** | [02-regression-and-regularization.md](../course/modules/02-regression-and-regularization.md) | 35 min | Linear Regression (`coef_`, `intercept_`, OLS residuals, Gradient Descent intuition); Polynomial features; Underfitting vs Overfitting & Bias-Variance tradeoff; Ridge (L2), Lasso (L1), ElasticNet; Regression metrics (MAE, MSE, RMSE, $R^2$, Pearson $r$) | **Demo 1:** `demos/demo1_overfitting_polynomials.py` |
| **3** | [03-classification-and-trees.md](../course/modules/03-classification-and-trees.md) | 35 min | Logistic Regression (Sigmoid, decision boundary, log-odds, Log Loss / Cross-Entropy, Softmax multiclass); Decision Trees (CART, Gini impurity vs Entropy, axis-aligned splits, `max_depth` / `min_samples_leaf` / `ccp_alpha` pruning); Model Landscape comparison (KNN, SVM/Margin/Kernels, Naive Bayes, Random Forest & Boosting) | Credit Scoring & Sensor Maintenance models |
| *Break* | — | 10 min | *Mid-session break* | — |
| **4** | [04-metrics-and-imbalanced-data.md](../course/modules/04-metrics-and-imbalanced-data.md) | 35 min | Accuracy's trap on imbalanced classes; Confusion matrix (`TP`, `FP`, `FN`, `TN`); Precision vs Recall vs Specificity; Precision-Recall tradeoff & decision threshold tuning; $F_1$ & $F_\beta$; ROC curve, ROC-AUC vs PR-AUC; Business Cost Matrix | **Demo 2:** `demos/demo2_accuracy_trap_fraud.py` |
| **5** | [05-cross-validation-and-baselines.md](../course/modules/05-cross-validation-and-baselines.md) | 25 min | Why single splits lie; $K$-Fold, Stratified $K$-Fold, Blocked/TimeSeriesSplit, LOOCV; `GridSearchCV` / `RandomizedSearchCV` strictly inside CV; First Baseline rule (`Dummy` -> simple linear/logistic -> regularized/tree/ensemble) | **Demo 3:** `demos/demo3_baseline_to_tuned.py` |
| **Act 3** | [06-session-conclusion.md](../course/modules/06-session-conclusion.md) | 15 min | Retell Apprentice Chef story; 3 takeaways that survive the night; Oral Exit Check (3 questions); Candidate Evening Prompts & Friday bridge | Exit Check Q&A |

## Alignment With Program Study Guide
- **5 Core Topics:** Every topic from Week 2 AM Thursday (`Train/test split & self-deception`, `Linear/logistic regression & decision trees`, `Overfitting/underfitting shown`, `Accuracy traps, Precision/Recall/F1, ROC/AUC`, `Cross-validation & first baseline`) maps 1-to-1 to Modules 1–5.
- **3 Live Demos (5D):** `demo1` (overfitting polynomial curves), `demo2` (accuracy-trap fraud model), `demo3` (baseline to tuned metrics compared live).
- **3 Real Scenarios:** Credit scoring (logistic regression), Demand forecasting (regression), Predictive maintenance (machine sensor classification) + Imbalanced fraud detection.
- **3 Exit Check Questions:** Covered verbatim in Act 3 ([06-session-conclusion.md](../course/modules/06-session-conclusion.md)).
