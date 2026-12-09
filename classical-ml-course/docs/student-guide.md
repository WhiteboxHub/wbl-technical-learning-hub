# Student Guide — Classical ML (Week 2 AM — Thursday)

Welcome to **Classical ML — Regression, Classification, and Metrics**.  
Today's guiding story: **"The apprentice chef: simple recipes, tasted properly, before any fancy cuisine."**

---

## 1. What You Will Be Able to Do Today
1. **Split data honestly** into train / validation / test sets and catch **data leakage** (never fit scalers/imputers on test data).
2. **Train & explain core models** from first principles: Linear Regression, Polynomial Regression (with Ridge/Lasso regularization), Logistic Regression, Decision Trees (plus when to reach for KNN, SVM, Naive Bayes, or Random Forest / Gradient Boosting).
3. **Spot overfitting & underfitting** from train vs validation/test error curves.
4. **Choose metrics that match business reality**: Confusion Matrix, Precision, Recall, $F_1$, ROC-AUC, PR-AUC, MAE, RMSE, and $R^2$ — without falling into the **99% accuracy trap**.
5. **Use Cross-Validation & a First Baseline** so every fancy model has to prove it actually beats a simple starting recipe.

---

## 2. Laptop Setup (Windows / macOS / Linux)

You need **Python 3.10+** (no Docker or paid cloud notebooks needed).

1. Open your terminal inside `classical-ml-course/`.
2. Run the setup helper:
   - **Windows PowerShell:** `python scripts/setup.py` (use `python`, not `python3`, if Windows opens the Store)
   - **macOS / Linux:** `python3 scripts/setup.py`
   - *Need an isolated virtual environment?* Run `python scripts/setup.py --venv`
3. Wait until you see **`READY`**.
4. Try your first live kitchen taste test:
   ```bash
   python demos/demo1_overfitting_polynomials.py
   python demos/demo2_accuracy_trap_fraud.py
   ```

---

## 3. Cheat Sheet: Core Mechanics & Metrics

### A. Honest Workflow Order (Anti-Leakage Checklist)
```text
Raw Data
  └─> Split FIRST (train_test_split / StratifiedKFold / TimeSeriesSplit)
        ├─> Fit Pipeline ONLY on X_train (Imputer -> Scaler/Encoder -> Model)
        ├─> Tune hyperparameters using Validation / Cross-Validation ONLY
        └─> Touch X_test ONCE at the very end for the honest grade
```

### B. Regression vs Classification Quick Reference
| Task | Models Covered | Error / Cost | Core Metrics |
|---|---|---|---|
| **Regression** *(Predict a number: demand, price)* | Linear Regression, Polynomial + Ridge (L2) / Lasso (L1) / ElasticNet, Decision Tree Regressor | Residual $y - \hat{y}$, Squared Loss (OLS), Absolute Loss | **MAE** (typical error, outlier-tolerant), **RMSE** (punishes big misses), **$R^2$** (variance explained vs predicting the mean) |
| **Classification** *(Predict a category: default, failure, fraud)* | Logistic Regression (Sigmoid + Log Loss), Decision Tree (Gini / Entropy), KNN, SVM, Naive Bayes, Random Forest, Gradient Boosting | Log Loss / Cross-Entropy, Gini Impurity | **Confusion Matrix** (`TP, FP, FN, TN`), **Precision**, **Recall**, **$F_1$**, **ROC-AUC**, **PR-AUC** (imbalanced data) |

### C. Metrics Formula Card (No Guessing!)
- **Accuracy** $= \frac{TP + TN}{TP + TN + FP + FN}$ *(DANGEROUS when one class is rare!)*
- **Precision** $= \frac{TP}{TP + FP}$ *(When the alarm rings, how often is it real?)*
- **Recall (Sensitivity)** $= \frac{TP}{TP + FN}$ *(Of all real positives, how many did we catch?)*
- **$F_1$ Score** $= \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$ *(Harmonic mean — punishes extreme imbalance)*
- **RMSE** $= \sqrt{\frac{1}{n}\sum (y_i - \hat{y}_i)^2}$ vs **MAE** $= \frac{1}{n}\sum |y_i - \hat{y}_i|$
- **$R^2$** $= 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$ *(If $R^2 < 0$, your model is worse than guessing the average!)*

---

## 4. Real-World Scenarios in This Repo
- **Credit Scoring (`data/raw/credit_scoring.csv`):** Logistic regression scores loan risk (`PD`). Missing a defaulter (`FN`) costs far more than reviewing a safe applicant (`FP`).
- **Demand Forecasting (`data/raw/demand_forecasting.csv`):** Predicting daily unit demand. Notice how holiday outlier spikes affect RMSE vs MAE!
- **Predictive Maintenance (`data/raw/predictive_maintenance.csv`):** Machine sensor temperature, vibration, and pressure classify impending failure before a breakdown halts the line.
- **Imbalanced Fraud Detection (`data/raw/fraud_transactions.csv`):** Only ~1.5% fraud — watch a `DummyClassifier` score 98.5% accuracy while catching zero fraudsters.

---

## 5. Evening Study Routine (~2 Hours)

Follow the 4-Agent evening prompts in [course/candidate-prompts.md](../course/candidate-prompts.md) and update your tracker (`docs/candidate-state-template.md`):
1. **Tutor Agent (30 min):** Re-explain the day via the Apprentice Chef anchor until gaps surface.
2. **Practice Agent (45 min):** Work through business scenarios and confusion-matrix math.
3. **Coding Agent (30 min, hints-first):** Complete `exercises/ex01_*.py`, `ex02_*.py`, `ex03_*.py` locally.
4. **Quiz & Daily Report (20 min):** Test yourself cold, log weak areas, and paste your Daily Report.
