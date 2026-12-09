# Module 0 — Act 1: The Apprentice Chef Hook & Course Promise

Teach-skill content file. Format defined in `.claude/skills/teach-ml-basics-class/SKILL.md`.  
Story anchor: **"The apprentice chef: simple recipes, tasted properly, before any fancy cuisine."**  
Deck: `ML Fundamentals` pages `145–155`.  
Time: **~15 minutes** (Act 1 opening).

## Objectives
Set the mental model for Classical ML: turning yesterday's statistics & data intuition into **generalizable predictions**, tasted honestly on unseen data before judging complexity.

---

### Beat 0.1 — Story Hook: The Kitchen & Yesterday's Bridge
- **Slides:** `145–150` · **Supplement:** *"The Apprentice Chef"*
- **Say:**
  - *Say first:* *"Imagine hiring an apprentice chef who proudly announces their soup is the best in town—because they only tasted it straight out of their own seasoning spoon, and only ever cooked for the same five friends."*
  - Yesterday morning (Statistics & Probability) we saw how numbers deceive when you ignore distributions, spread, and base rates. Today we teach machines to turn patterns into **predictions**—and learn how to catch models lying to us.
  - Anchor phrase for all morning: **"The apprentice chef: simple recipes, tasted properly, before any fancy cuisine."**
  - Three promises today:
    1. You will never trust a training score or a blind "99% accuracy" badge again.
    2. You will understand Regression, Logistic Regression, and Decision Trees in plain mechanics.
    3. You will build a simple benchmark **baseline** first and force every complex model to beat it honestly.
- **Demo (run: agent):** 20-second curiosity hook — run Demo 1 with a wild Degree-14 polynomial before explaining anything.
  ```bash
  python demos/demo1_overfitting_polynomials.py --degree 14
  ```
  **Point out:** Look at those two numbers at the bottom right away: Training RMSE looks almost perfect (`~0.08`), while Test RMSE explodes! Keep that puzzle in mind—we will solve *why* in Module 2.
- **Ask:**
  - Q: What is the chef equivalent of testing a model on the same data it trained on? — A: Tasting your own spoon in the prep kitchen and claiming the dining room will love it.
- **Done when:** candidates can repeat the Apprentice Chef anchor and state the difference between **Regression** (predicting a number, e.g. daily bakery demand) and **Classification** (predicting a category, e.g. loan default or sensor failure).

### Beat 0.2 — Supervised ML Map (Regression vs Classification)
- **Slides:** `151–155`
- **Say:**
  - Classical Supervised ML takes labeled examples `(X, y)` and learns a recipe `f(X) -> y_hat`.
  - **Regression:** `y` is continuous (dollars, units sold, delivery hours). Today's scenario: **Demand Forecasting**.
  - **Classification:** `y` is a class (`0/1` or categories). Today's scenarios: **Credit Scoring**, **Predictive Maintenance**, and **Fraud Detection**.
  - Wait—what is the difference between a kitchen **model** and a **rule if/else script**? Classic code writes explicit rules; ML discovers the weights or splits from data—and needs strict tasting rules so it doesn't memorize noise.
- **Ask:**
  - Q: Which task is predicting whether a turbine bearing fails within 24 hours—Regression or Classification? What about predicting how many hours until failure? — A: Failing within 24h (`yes/no`) is binary Classification; predicting continuous remaining hours is Regression.
- **Done when:** the room clearly maps Regression -> continuous number and Classification -> discrete label, and is ready for **Module 1 (Splitting & Leakage)**.
