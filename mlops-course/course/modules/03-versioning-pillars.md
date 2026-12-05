# Module 3 — Versioning: Code vs Data vs Model

- **Story Anchor:** *Three Filing Cabinets* — Git remembers the recipe (code), DVC remembers the ingredients (data), and MLflow remembers the dish and how it tasted (model + metrics).
- **Slides (`MLOPs(1).pdf`):** pp. 67–68, 102–106, 218–219.
- **Time:** ~60 minutes.

## Objectives
By the end, candidates can explain why ML requires three kinds of versioning and map each to its tool (Git, DVC, MLflow).

---

### Beat 3.1 — The V1 / V2 / V3 Mystery
- **Say:**
  - Imagine three training runs:
    - **V1 (Jan data):** 82% accuracy
    - **V2 (Feb data):** 88% accuracy
    - **V3 (Mar data):** 76% accuracy (worse!)
  - If you deployed V3 and want to roll back to V2, you need to know:
    1. Which Python code & `params.yaml` built V2? (**Git**)
    2. Which `houses.csv` snapshot trained V2? (**DVC**)
    3. Which `model.pkl` and metrics belonged to V2? (**MLflow**)
- **Demo (run: agent or instructor):**
  Compare `houses_jan.csv`, `houses_feb.csv`, and `houses_mar_bad.csv` metrics:
  ```bash
  bash scripts/switch-data.sh feb && python3 src/preprocess.py && python3 src/train.py && python3 src/evaluate.py
  bash scripts/switch-data.sh mar && python3 src/preprocess.py && python3 src/train.py && python3 src/evaluate.py
  ```
  **Point out:** February improves metrics; March (with 18% corrupted prices) tanks R² and inflates MAE/RMSE.
- **Ask:**
  - Q: If you only versioned code in Git, could you reproduce V2? — A: No. If `houses.csv` was overwritten by March's bad data, running V2's code gives V3's bad model.
- **Done when:** Candidates can state what Git, DVC, and MLflow each own.

## Exercise
Run the pipeline on `jan`, `feb`, and `mar` using `scripts/switch-data.sh` and record a 3-row table of `R2`, `MAE`, and `RMSE` for each month.

## Done-Check
- Can you explain the 3-way split (Git / DVC / MLflow) without notes?
