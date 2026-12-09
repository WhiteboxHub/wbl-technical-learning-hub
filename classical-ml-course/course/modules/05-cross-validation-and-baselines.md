# Module 5 — Cross-Validation & The First Baseline Principle

Teach-skill content file. Topic 5 of Week 2 AM Thursday.  
Story anchor: *"Don't taste one spoonful from one corner of the pot — taste five blind bowls, and always beat the simple benchmark omelet first."*  
Deck: `ML Fundamentals` pages `189–200`, `232–238`.  
Time: **~25 minutes**.

## Objectives
By the end of Module 5, candidates can explain why single train/val splits mislead, run **$K$-Fold / Stratified $K$-Fold** CV inside a `Pipeline`, explain **Blocked/TimeSeries CV**, and follow the **Baseline-First workflow** before touching complex ensembles or hyperparameter search.

---

### Beat 5.1 — Why One Split Can Lie & How Cross-Validation Works
- **Slides:** `189–200`
- **Say:**
  - *Say first:* *"Suppose we only have 400 rows. A lucky random seed puts easy customers in `val`, giving `0.91`. Another seed puts hard ones in `val`, giving `0.79`. Which number is real?"*
  - **$K$-Fold CV (`K=5` or `10`):** Split `train` into `K` equal slices. Train on `K-1`, validate on the `1` left out, rotate `K` times, and report `mean ± std`!
  - **Variants you must pick intentionally:**
    - **`StratifiedKFold`:** Keeps class proportions identical in every fold (mandatory for Fraud / Credit / Maintenance!).
    - **`TimeSeriesSplit` / Blocked CV:** Always trains on past slices and validates on future slices — never leaks tomorrow into yesterday (`Demand Forecasting`).
    - **`GroupKFold`:** Keeps all rows from the same patient/customer/machine inside either train or val, never split across both.
  - **Golden Rule:** Keep the final **`test` set completely outside CV!** Use CV for tuning (`GridSearchCV` / `RandomizedSearchCV`), then evaluate once on `test`.
- **Ask:**
  - Q: Why report both CV `mean` and CV `std` across folds? — A: Mean shows expected performance; high `std` warns that your model/dataset is unstable across subsets.
  - Q: If `GridSearchCV` wraps a `Pipeline([('scaler', StandardScaler()), ('clf', LogisticRegression())])`, how many times is `StandardScaler.fit()` called in 5-fold CV? — A: At least once per fold-parameter combo (strictly inside each fold's 4 training slices — zero leakage from the 5th validation slice!).
- **Done when:** candidates choose `StratifiedKFold` vs `TimeSeriesSplit` vs `GroupKFold` appropriately.

### Beat 5.2 — Demo 3 (Required 5D): Baseline to Tuned Model, Metrics Compared Live
- **Slides:** `232–238` · **Supplement:** *"The Benchmark Omelet Must Be Beaten"*
- **Say:**
  - *Say first:* *"Before tuning a Random Forest or Gradient Boosting model for 2 hours, build two simple baselines in 30 seconds: a `Dummy` predictor and a clean simple `Pipeline`."*
  - **Why Baseline First (`3` reasons):**
    1. **Sanity check on your pipeline & leakage:** If your `Linear/Logistic` baseline gets 0.999 on noisy data, suspect a bug/leak!
    2. **Reference floor:** If a `RandomForest` only beats `LogisticRegression` by `0.002` AUC while costing 20x latency and losing explainability, ship the simple model!
    3. **Fast debug cycle:** Proves targets, shapes, metrics, and business cost calculation work end-to-end immediately.
- **Demo (run: agent):** compare `Dummy` -> `LogisticRegression` -> `DecisionTree` -> `Tuned RandomForest / GridSearchCV` on Credit Scoring and Predictive Maintenance!
  ```bash
  python demos/demo3_baseline_to_tuned.py --dataset credit --cv 5
  python demos/demo3_baseline_to_tuned.py --dataset maintenance --cv 5
  ```
  **Point out:**
  - Every model sits on one clean leaderboard: CV `ROC-AUC`, CV `PR-AUC`, CV `F1`, and Final Held-Out `Test` metrics!
  - Notice that `Dummy` establishes the floor (`ROC-AUC = 0.50`, `F1 = 0.00`), simple `LogisticRegression` jumps way ahead immediately, an unconstrained `DecisionTree` shows high train-vs-CV variance gap, and CV-tuned regularization/ensemble earns its complexity cleanly on unseen test rows.
- **Ask:**
  - Q: Your Gradient Boosting model hits `F1 = 0.78`, and your Logistic Regression baseline hits `F1 = 0.775`. Which one do you ship first, and why? — A: Often the Logistic Regression baseline! It is simpler, faster, easier to explain/debug, less prone to drift, and essentially tied on CV/test performance.
- **Done when:** candidates embrace the ladder: `Dummy floor -> Simple Linear/Logistic Pipeline -> Regularized / Tree / Tuned CV`.
