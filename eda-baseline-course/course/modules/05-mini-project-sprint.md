# Module 5 — Mini-Project Sprint

Teach-skill content file. Stack: `lab` (`:8000`) + `web` (`:3000`).
Time: about 90 minutes.

## Objectives
Complete an end-to-end EDA-to-Baseline workflow independently inside `lab`, producing a clean, reproducible `baseline.joblib` ready for the Exit Gate.

---

### Beat 5.1 — Mini-Project Brief & Milestones
- **Visual:** NEW slide: "90-Minute Sprint: Raw CSV → EDA Findings → Clean Pipeline → Saved Baseline"
- **Say:**
  - Candidates work individually or in pairs to:
    1. Run EDA on `finpulse_raw.csv` and document 3+ data issues + 1 leakage column.
    2. Build a leak-free `train_test_split` + `ColumnTransformer` + `Pipeline`.
    3. Compare `DummyClassifier` vs `LogisticRegression` vs `RandomForestClassifier`.
    4. Save the winning pipeline and pass all 5 checks in `POST /exit-gate/check`.
- **Demo (run: agent):**
  ```bash
  docker compose run --rm lab pytest -q
  ```
  **Point out:** Automated tests verify EDA, no-leakage, and serving contracts.
- **Ask:**
  - Q: What 3 things must your saved `baseline.joblib` payload prove to pass the Exit Gate? — A: No leakage columns, stratified split + seed, and ROC-AUC beating Dummy (>= 0.72).
- **Done when:** candidates start their sprint with clear milestones.

---

## Exercise (Mini-Project Deliverable)
1. Train your chosen baseline via `POST /baseline/train` (or Python script in `lab`) with `include_leakage: false` and `stratify: true`.
2. Verify `POST /exit-gate/check` returns `exit_gate_status: "PASS"`.
3. Write a 5-bullet summary of your EDA findings, chosen metric, and baseline vs Dummy comparison.

## Done-check
1. Clean `baseline.joblib` saved.
2. `pytest -q` passes.
3. Written 5-bullet EDA & baseline summary complete.

