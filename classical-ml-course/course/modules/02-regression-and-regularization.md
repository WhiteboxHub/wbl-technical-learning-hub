# Module 2 — Regression, Overfitting/Underfitting & Regularization

Teach-skill content file. Topics 2 & 3 of Week 2 AM Thursday.  
Story anchor: *"Boiled water (underfitting) vs memorizing Tuesday's 5 picky diners (overfitting) — and putting a spice budget (regularization) on the recipe."*  
Deck: `ML Fundamentals` pages `239–270` (Linear Model, OLS/GD, Polynomial Features, Bias-Variance, Ridge/Lasso/ElasticNet, Regression Metrics).  
Time: **~35 minutes**.

## Objectives
By the end of Module 2, candidates can explain Linear Regression mechanics (`coef_`, `intercept_`, residuals), diagnose **underfitting vs overfitting** visually on polynomial curves, apply Ridge/Lasso regularization, and pick among **MAE, RMSE, and $R^2$** on Demand Forecasting.

---

### Beat 2.1 — Demo 1 (Required 5D): Overfitting Visualised With Polynomial Curves
- **Slides:** `250–261` · **Supplement:** *"Memorizing Tuesday's Diners"*
- **Say:**
  - *Say first:* *"Watch what happens as we give our apprentice chef more and more freedom to bend the recipe curve to match every training crumb."*
  - **Wrong intuition to expect:** *"Lower training error always means a better model!"* -> **Correction:** A Degree-14 polynomial hits near-zero training error by zig-zagging violently between training points—and blows up on test points!
- **Demo (run: agent):** sweep polynomial degrees `1 -> 3 -> 14`, then apply Ridge regularization (`--ridge`).
  ```bash
  python demos/demo1_overfitting_polynomials.py
  python demos/demo1_overfitting_polynomials.py --degree 14 --ridge 1.0
  ```
  **Point out:**
  - **Degree 1 (Underfitting / High Bias):** Straight line misses the curved pattern — *both* Train RMSE and Test RMSE are high.
  - **Degree 3 (Sweet Spot):** Matches the true curve — Train and Test RMSE are both low and close together.
  - **Degree 14 (Overfitting / High Variance):** Huge weights (`|w|_max` explodes into millions/thousands!), Train RMSE drops near zero, Test RMSE skyrockets!
  - **`--ridge 1.0`:** Adds an L2 penalty shrinking those wild weights back down — rescuing Test RMSE without shrinking degree!
- **Ask:**
  - Q: If Train RMSE is `0.05` and Test RMSE is `4.80`, are you underfitting or overfitting? What is your first fix? — A: Overfitting (high variance). Simplify features/degree, add Ridge/Lasso regularization, or collect more training data.
  - Q: If Train RMSE is `3.90` and Test RMSE is `4.10`, are you underfitting or overfitting? — A: Underfitting (high bias) — the model is too simple to learn even the training pattern.
- **Done when:** candidates can diagnose Underfitting vs Overfitting vs Sweet Spot solely from `(Train Error, Test Error)`.

### Beat 2.2 — Linear Regression Mechanics: How It Works Under the Hood
- **Slides:** `239–250`
- **Say:**
  - **Plain mechanics (`5B`):** Linear Regression predicts a weighted sum plus a starting offset:
    `y_hat = w_1 * x_1 + w_2 * x_2 + ... + w_0` (`coef_` and `intercept_` in Scikit-Learn).
  - **Residual:** `e_i = y_i - y_hat_i` (how far our prediction missed).
  - **OLS (Ordinary Least Squares):** Finds weights minimizing the sum of squared residuals (`SSE = sum((y - y_hat)^2)`). Why squared? Smooth bowl shape with one global minimum, solvable by closed-form Normal Equation / QR decomposition or iterative **Gradient Descent** stepping downhill!
  - **Regularization (putting a budget on weights):**
    - **Ridge (L2):** Adds `alpha * sum(w_j^2)` — shrinks correlated weights smoothly toward zero (great default when many features matter).
    - **Lasso (L1):** Adds `alpha * sum(|w_j|)` — forces weak weights to **exact zero** (built-in feature selection!).
    - **ElasticNet:** Blends L1 + L2.
- **Ask:**
  - Q: When do you prefer Lasso (L1) over Ridge (L2)? — A: When you suspect many features are irrelevant and want sparse automatic feature selection (weights driven to exact 0).
- **Done when:** candidates explain `coef_`, `intercept_`, residuals, and Ridge vs Lasso in plain words.

### Beat 2.3 — Regression Metrics & Real Scenario: Demand Forecasting
- **Slides:** `262–270`
- **Say:**
  - **Scenario — Demand Forecasting (`data/raw/demand_forecasting.csv`):** A bakery chain forecasts daily pastry demand using temperature, promo flags, weekend indicator, and foot traffic.
  - **MAE (`mean_absolute_error`):** Average miss in original units (e.g., `±12 pastries/day`). Treats every miss linearly — outlier-resistant.
  - **RMSE (`root_mean_squared_error`):** Penalizes large misses quadratically before taking square root. Use RMSE when running out of stock by 80 pastries on a holiday hurts way more than missing by 5 pastries!
  - **$R^2$ (`r2_score`):** `1 - SS_res / SS_tot` — fraction of variance explained compared to a dumb baseline that always predicts the average `mean(y)`.
    - $R^2 = 1.0$: perfect fit; $R^2 = 0.0$: no better than guessing the average; **$R^2 < 0$**: actively *worse* than guessing the average (like our overfit polynomial)!
- **Demo (run: agent):** compare Demand Forecasting metrics with Ridge vs unregularized polynomial.
  ```bash
  python -c "import sys; sys.path.insert(0, 'src'); from kitchen_ml.regression import compare_demand_models; compare_demand_models()"
  ```
  **Point out:** Look at `MAE` vs `RMSE` on holiday demand spikes and watch how a simple `LinearRegression` / `Ridge` baseline earns positive $R^2$ while an unregularized high-degree polynomial degrades on test days.
- **Ask:**
  - Q: Can $R^2$ on a test set be negative? What does that mean? — A: Yes! It means your model makes larger squared errors than simply predicting `mean(y_train)` for every row.
  - Q: Why might RMSE be noticeably higher than MAE on daily store demand? — A: Because a few big error days (spikes/holidays) get squared inside RMSE, pulling it above MAE.
- **Done when:** candidates choose MAE vs RMSE based on outlier penalty and interpret $R^2 < 0$.
