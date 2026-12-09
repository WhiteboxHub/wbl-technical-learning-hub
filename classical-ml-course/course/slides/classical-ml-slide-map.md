# Classical ML — Slide Deck Mapping

Maps every module and beat in `classical-ml-course` to the attached **ML Fundamentals** presentation PDF (*Machine Learning: Math, Algorithms, Sympy, Scikit Learn, Deep Learning*).

> Note: Instructor notes marked **Supplement** cover story-anchor framing or extra intuition not printed verbatim on a slide.

| Module | Topic | ML Fundamentals Slide Pages | Key Visuals / Terms in Deck | Demo Tie-In |
|---|---|---|---|---|
| **Act 1 (`00`)** | Hook & Overview | `145–155` | Supervised vs Unsupervised, Batch vs Online, Instance-based vs Model-based, Typical ML workflow | Preview `demo1` |
| **Module 1 (`01`)** | Splitting, Preprocessing & Leakage | `156–238` | Cleaning, `SimpleImputer`/`KNNImputer`/`IterativeImputer`, Outliers (IQR, Z-score), Train/Val/Test split, Data leakage, Scikit-Learn `Estimator`/`Transformer`/`Pipeline`, One-Hot vs Ordinal encoding, `MinMaxScaler` vs `StandardScaler` | `demos/demo0_leakage_trap.py` |
| **Module 2 (`02`)** | Regression, Overfitting & Regularization | `239–270` | Linear model ($w$=`coef_`, $w_0$=`intercept_`), Residuals, OLS / Gradient Descent, Polynomial Regression, Bias-Variance tradeoff, Ridge (L2), Lasso (L1), ElasticNet, MAE, MSE, RMSE, $R^2$, Pearson $r$, Housing regression | `demos/demo1_overfitting_polynomials.py` (**Demo 1**) |
| **Module 3 (`03`)** | Classification, Logistic Regression, Decision Trees & Model Family | `271–284`, `303–397`, `470` | Logistic Regression (Sigmoid, 0.5 boundary, Log Loss / Cross-Entropy, Multinomial Softmax); Decision Trees (CART, Gini vs Entropy, `max_depth`, `min_samples_leaf`, `ccp_alpha`); SVM/Margin/Kernels; KNN; Naive Bayes; Bagging/Random Forest/AdaBoost/Gradient Boosting; Algorithm Comparison Table (`470`) | Credit Scoring & Sensor Maintenance runners |
| **Module 4 (`04`)** | Metrics That Matter & Imbalanced Data | `285–302` | Confusion Matrix (`TP, TN, FP, FN`), Type I vs Type II Error, Accuracy & the "Michael quitting" Accuracy Trap, Precision, Recall/Sensitivity, Specificity, $F_1$ Score, ROC Curve & AUC, Bayes 1% prevalence trap | `demos/demo2_accuracy_trap_fraud.py` (**Demo 2**) |
| **Module 5 (`05`)** | Cross-Validation & First Baseline | `189–200`, `232–238` | K-Fold CV, Stratified K-Fold, Rolling/Blocked CV for time series, LOOCV, `cross_val_score`, `GridSearchCV`, `RandomizedSearchCV`, Dummy baselines vs tuned pipelines | `demos/demo3_baseline_to_tuned.py` (**Demo 3**) |
| **Act 3 (`06`)** | Conclusion & Exit Check | — (Recap) | Apprentice Chef retell, 3 Exit Check questions, Friday Deep Learning / Week 2 PM MLOps handoff | Oral Exit Check |
