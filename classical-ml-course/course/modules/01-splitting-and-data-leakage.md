# Module 1 — Train/Test Split, Data Leakage & Scikit-Learn Pipelines

Teach-skill content file. Topic 1 of Week 2 AM Thursday.  
Story anchor: *"Tasting properly: keep the food critic's scorecard locked in a separate room until the dish is plated."*  
Deck: `ML Fundamentals` pages `156–238` (Cleaning, Imputation, Outliers, Splitting, Scikit-Learn API, Pipelines, Scaling/Encoding).  
Time: **~25 minutes**.

## Objectives
By the end of Module 1, candidates can split data cleanly (train / validation / test), spot and fix **data leakage**, explain **stratification** and **time-ordered splitting**, and wrap preprocessing inside a Scikit-Learn `Pipeline`.

---

### Beat 1.1 — Demo-First: The Data Leakage Illusion (`demo0`)
- **Slides:** `185–194` · **Supplement:** *"Peeking at the Critic's Scorecard"*
- **Say:**
  - *Say first:* *"Before defining train/test split, watch a model predict pure random coin-flip noise with 75%+ fake accuracy—just because we made one tiny ordering mistake."*
  - **Wrong intuition to expect:** *"If `train_test_split` ran, there can't be any leakage!"* -> **Correction:** Anything computed across all rows *before* splitting (scaling, mean imputation, target-aware feature selection) leaks test statistics into training!
- **Demo (run: agent):**
  ```bash
  python demos/demo0_leakage_trap.py --samples 200 --noise-cols 400
  ```
  **Point out:** Both models face **100% pure random noise** (true signal = 50% coin flip). Yet the **Leaky** workflow scores ~70–80%+ on the test set because feature selection peeked at `y_test`, whereas the **Honest `Pipeline`** scores ~50% as expected!
- **Ask:**
  - Q: Why did scaling or selecting features before `train_test_split` inflate test accuracy? — A: Statistics/rankings from the test rows leaked into training decisions, so the test set wasn't truly unseen.
- **Done when:** candidates identify *before* vs *inside `Pipeline` after splitting*.

### Beat 1.2 — Train / Validation / Test Split & Special Splits
- **Slides:** `185–200`
- **Say:**
  - **Three distinct bowls in the kitchen:**
    - **Train (~60–70%):** Where parameters (`w`, tree splits) are learned.
    - **Validation (~15–20% or Cross-Validation):** Where you taste, compare recipes, and tune knobs (`degree`, `alpha`, `max_depth`).
    - **Test (~15–20%):** Touched **once** at the very end for the critic's honest grade. Tuning on the test set turns it into a second training set!
  - **Stratified split (`stratify=y`):** Essential for imbalanced classification (e.g., 1.5% fraud or 8% machine failure) so train and test preserve the same class ratio.
  - **Time-ordered / Group split:** Never random-shuffle time-series demand or repeat customer logs! Otherwise Tuesday's future leaks into Monday's prediction.
- **Ask:**
  - Q: Why shouldn't you use random shuffling on daily bakery demand or sensor time logs? — A: Future days leak into predicting earlier days (`time leakage`); use time-ordered / blocked splits (`TimeSeriesSplit`).
  - Q: What happens if you tune hyperparameters 40 times by checking `test_score` each time? — A: You overfit to the test set — it stops measuring unseen generalization.
- **Done when:** candidates can justify Train vs Validation vs Test and name when random splitting breaks.

### Beat 1.3 — Scikit-Learn Mechanics & Leakage-Safe `Pipeline`
- **Slides:** `201–238`
- **Say:**
  - **Three Scikit-Learn interfaces (`5B` plain mechanics):**
    - **Transformer** (`SimpleImputer`, `StandardScaler`, `OneHotEncoder`): `.fit(X_train)` learns stats (`mean`, `std`, median); `.transform(X)` applies them.
    - **Estimator** (`LinearRegression`, `LogisticRegression`, `DecisionTreeClassifier`): `.fit(X_train, y_train)` learns parameters; `.predict(X)` outputs predictions.
    - **`Pipeline` / `ColumnTransformer`:** Chains transformers + estimator into one object so `.fit(X_train, y_train)` fits preprocessing **strictly on train**, and `.predict(X_test)` reuses train's exact means/scales on test!
  - **Key prep checklist from slides:** Impute missing values (`median` for skewed outliers, `KNNImputer` when features correlate), scale continuous features (`StandardScaler` vs `MinMaxScaler`) for linear/SVM/KNN models (trees don't need scaling), and encode categories (`OneHotEncoder(handle_unknown='ignore')`).
- **Demo (run: agent):** quick inspection of `ColumnTransformer` + `Pipeline` on our Credit Scoring dataset.
  ```bash
  python demos/demo0_leakage_trap.py --show-pipeline
  ```
  **Point out:** Calling `pipe.fit(X_train, y_train)` automatically prevents scaling/imputation leakage during both held-out testing and cross-validation.
- **Ask:**
  - Q: On the test set, do you call `scaler.fit_transform(X_test)` or `scaler.transform(X_test)`? Why? — A: `scaler.transform(X_test)` — test rows must be scaled using the *training* mean and standard deviation, never their own!
- **Done when:** every candidate explains `.fit_transform(X_train)` vs `.transform(X_test)`.

## Quick Exercise Tie-In
Preview `exercises/ex01_split_and_leakage.py` (done tonight in Coding block).
