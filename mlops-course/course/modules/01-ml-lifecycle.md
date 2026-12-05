# Module 1 — The ML Lifecycle

- **Story Anchor:** *The Car Factory & Maintenance* — Building a car is only half the story; quality checks, road monitoring, and servicing keep it safe for years.
- **Slides (`MLOPs(1).pdf`):** pp. 1–3, 16, 23–30, 150.
- **Time:** ~75 minutes with demos and questions.

## Objectives
By the end, candidates can name the 8 stages of the ML lifecycle in order, run the Hyderabad House-Price pipeline manually, and explain why deployment is not the finish line.

---

### Beat 1.1 — The 8 Stages of the ML Lifecycle
- **Say:**
  - A model doesn't start and end in a Jupyter notebook. It travels through 8 stages:
    1. **Data Collection** (`data/raw/houses.csv`)
    2. **Data Preparation** (`src/preprocess.py` — remove duplicates, fill missing values)
    3. **Feature Engineering** (`src/features.py` — encode location, `sqft_per_bedroom`)
    4. **Model Training** (`src/train.py` — learn patterns -> `models/model.pkl`)
    5. **Model Evaluation** (`src/evaluate.py` — test on unseen data -> `metrics.json`)
    6. **Model Deployment** (`api/app.py` + `web/index.html`)
    7. **Model Monitoring** (`src/monitor.py` — watch real-world accuracy & drift)
    8. **Retraining** (loop back when data or prices shift)
- **Demo (run: agent or instructor):**
  ```bash
  python3 src/preprocess.py
  python3 src/train.py
  python3 src/evaluate.py
  cat metrics.json
  ```
  **Point out:** Notice we had to run 3 scripts manually in the exact right order.
- **Ask:**
  - Q: Why do we evaluate on a held-out test split instead of the training data? — A: Testing on training data only measures memorization; unseen test data shows how it performs on new houses.
  - Q: Does the lifecycle stop after Model Deployment? — A: No. Real-world prices change, so monitoring and retraining keep the loop going.
- **Done when:** Candidates can walk a house-price request from raw CSV to prediction and back to retraining.

---

### Beat 1.2 — Why Manual Pipelines Break
- **Say:**
  - Imagine running `preprocess.py`, `train.py`, `evaluate.py` by hand every month.
  - What if you forget `preprocess.py` after updating `houses.csv`? Your model trains on stale data.
  - What if you skip `evaluate.py`? You ship a broken model without knowing.
- **Ask:**
  - Q: If `src/features.py` is used during training, why must `api/app.py` import the exact same `features.py`? — A: To prevent training/serving skew (Feature Pipeline Mismatch).
- **Done when:** Candidates can name two risks of running ML scripts manually.

## Exercise
1. Run `preprocess.py`, `train.py`, and `evaluate.py` on the January dataset.
2. Start the API (`python3 api/app.py`) and send a prediction for a 1,500 sq. ft., 3-bedroom, 5-year-old house in `Gachibowli`.
3. Record the predicted price in ₹ Lakhs and the `r2_score` from `metrics.json`.

## Done-Check
- Can you name all 8 stages of the ML lifecycle without notes?
- Did your local `/predict` call return a valid ₹ price?
