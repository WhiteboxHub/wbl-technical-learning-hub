# Module 3 — Classification: Logistic Regression, Decision Trees & Classical Landscape

Teach-skill content file. Topic 2 (part 2) of Week 2 AM Thursday.  
Story anchor: *"Scoring probabilities cleanly vs asking crisp kitchen yes/no checklist questions."*  
Deck: `ML Fundamentals` pages `271–284` (Logistic Regression), `303–397` (SVM, KNN, Naive Bayes, Decision Trees, Ensembles), `470` (Algorithm Comparison Matrix).  
Time: **~35 minutes** (10-minute class break immediately follows).

## Objectives
By the end of Module 3, candidates can explain **Logistic Regression** (Sigmoid, probability -> threshold, Log Loss) and **Decision Trees** (Gini/Entropy splits, axis-aligned boundaries, pruning) in plain mechanics, compare classical models across Credit Scoring and Predictive Maintenance, and recognize when ensembles beat single trees.

---

### Beat 3.1 — Logistic Regression: Predicting Probabilities, Not Straight Lines
- **Slides:** `271–284` · **Real Scenario:** *Credit Scoring (`data/raw/credit_scoring.csv`)*
- **Say:**
  - *Say first:* *"Why can't we use plain Linear Regression to predict `0 = repay` vs `1 = default`? Because a straight line shoots off to `+3.4` and `-1.2`—impossible probabilities!"*
  - **Plain mechanics (`5B`):**
    1. Start with a linear score `z = w_1 * x_1 + ... + w_0` (log-odds).
    2. Squash `z` through the **Sigmoid** function `sigma(z) = 1 / (1 + exp(-z))` -> guaranteed smoothly between `0.0` and `1.0`.
    3. Apply a **decision threshold** (default `0.5`, tunable in Module 4!) to output `0` or `1`.
  - **Training loss:** Trained via **Log Loss (Binary Cross-Entropy)**, NOT squared error — confident *wrong* predictions (`predict 0.99 when truth is 0`) get severely penalized!
  - **Multiclass (`K > 2`):** Uses **Softmax** probabilities across classes (`sum = 1.0`).
  - **Credit Scoring tie-in:** Banks love Logistic Regression because coefficients give clear directionality (e.g., higher `debt_to_income` -> higher default odds) and well-calibrated probabilities.
- **Demo (run: agent):** compare Logistic Regression vs Decision Tree on Credit Scoring & Predictive Maintenance.
  ```bash
  python -c "import sys; sys.path.insert(0, 'src'); from kitchen_ml.classification import compare_credit_and_maintenance; compare_credit_and_maintenance()"
  ```
  **Point out:** Logistic Regression outputs smooth probabilities (`predict_proba`) and needs feature scaling (`StandardScaler`); an unpruned Decision Tree can hit 100% training score and drop on test!
- **Ask:**
  - Q: Why does Logistic Regression pass the linear score through a Sigmoid curve? — A: To map any real-valued score `(-inf, +inf)` cleanly into a valid probability `(0, 1)`.
  - Q: What does Log Loss punish most harshly? — A: Being extremely confident (`p ~ 0.99`) and wrong (`y = 0`).
- **Done when:** candidates distinguish `predict_proba()` (raw probability) from `predict()` (thresholded decision).

### Beat 3.2 — Decision Trees: 20 Questions With Purity Checks
- **Slides:** `345–366` · **Real Scenario:** *Predictive Maintenance (`data/raw/predictive_maintenance.csv`)*
- **Say:**
  - **Plain mechanics (`5B`):** Instead of drawing one slanted line, a Decision Tree plays *"20 Questions"*: `is vibration > 4.2?` -> `is bearing_temp > 82?`
  - **How splits are chosen (CART):** Picks the feature and cutpoint that makes child groups as pure as possible using **Gini Impurity** (`1 - sum(p_k^2)`, fast default) or **Entropy / Information Gain**.
  - **Superpowers vs Traps:**
    - *Strengths:* Handles non-linear rules, mixed feature scales (no `StandardScaler` needed!), easy to draw and audit for sensor alerts.
    - *Trap:* Left unconstrained, a tree memorizes every single outlier until every leaf has 1 row (**massive overfitting**)!
  - **Pruning knobs:** Cap `max_depth` (e.g., `3–6`), raise `min_samples_leaf`, or apply cost-complexity pruning (`ccp_alpha`).
- **Ask:**
  - Q: Why doesn't a Decision Tree require `StandardScaler`, whereas Logistic Regression, SVM, and KNN do? — A: Trees only test single-feature thresholds (`x_j <= t`) one feature at a time, so multiplying a feature by 1000 only scales the split threshold; linear/distance models depend directly on feature magnitudes.
  - Q: What happens when a Decision Tree has `max_depth=None` and `min_samples_leaf=1`? — A: It can grow until every training sample sits in its own pure leaf — 100% train accuracy and severe overfitting.
- **Done when:** candidates explain Gini split choice and name 2 pruning hyperparameters.

### Beat 3.3 — Classical ML Landscape: When to Reach Beyond Linear & Tree
- **Slides:** `303–344`, `367–397`, `470`
- **Say:**
  - **KNN (Instance-based):** *"Tell me who your `K` nearest neighbors are (Euclidean/Manhattan distance)."* Lazy learner (slow prediction on huge datasets, very sensitive to feature scaling and irrelevant noisy columns).
  - **SVM (Support Vector Machine):** Finds the widest street (**maximum margin**) separating classes, using **support vectors** (edge points) and the **Kernel Trick (RBF)** for curved boundaries; controlled by regularization `C`.
  - **Naive Bayes:** Fast probabilistic baseline assuming conditional independence between features (`GaussianNB` / `MultinomialNB` for text).
  - **Ensembles (Preview of afternoon & Kaggle champions):**
    - **Random Forest (Bagging):** Trains many deep trees on bootstrap samples + random feature subsets and averages votes — slashes tree variance!
    - **Gradient Boosting:** Builds shallow trees *sequentially*, each tree correcting the previous residuals — high accuracy on tabular business data (requires tuning learning rate & `n_estimators`).
- **Ask:**
  - Q: Why does Random Forest usually beat a single deep Decision Tree on unseen test data? — A: Averaging many decorrelated trees trained on bootstrap samples drastically reduces variance without blowing up bias.
- **Done when:** candidates place Linear/Logistic, Tree, KNN, SVM, Naive Bayes, and Ensembles on the speed/interpretability/nonlinearity map -> **10-minute class break**.
