# Module 1 — Consolidation & Problem Framing

Teach-skill content file. Stack: `lab` (`:8000`) + `web` Workbench (`:3000`).
Time: about 45–60 minutes.

## Objectives
Frame a business problem as an ML task, pick metrics that survive class imbalance, and establish a `DummyClassifier` floor before building real models.

## Stack requirements
`scripts/setup.sh` READY.

---

### Beat 1.1 — Business Question → ML Target & Prediction Time
- **Visual:** NEW slide: "What do we actually know at prediction time?"
- **Say:**
  - FinPulse wants to flag risky loan applications **before** approving the loan.
  - Every feature must exist *at application time*; anything recorded afterward is **target leakage**.
- **Demo (run: agent):**
  ```bash
  curl -s http://localhost:8000/eda/summary | python3 -m json.tool
  ```
  **Point out:** `target_balance` shows ~75–78% non-default (`0`) vs ~22–25% default (`1`), and `leakage_suspects` flags `post_loan_collections_calls`.
- **Ask:**
  - Q: If a model always predicts `0` (no default), what accuracy does it get? — A: ~76%, even though it catches zero defaults!
- **Done when:** candidates can state why prediction-time availability matters.

### Beat 1.2 — The Dummy Baseline (`DummyClassifier`)
- **Visual:** Workbench UI (`http://localhost:3000`, Card 2: Baseline Model Trainer)
- **Say:**
  - Never celebrate `76% accuracy` until you beat a `DummyClassifier(strategy="most_frequent")`.
  - Use **ROC-AUC** (ranking quality across thresholds) and **F1 / Recall** on the minority class.
- **Demo (run: agent):**
  ```bash
  curl -s -X POST http://localhost:8000/baseline/train -H 'Content-Type: application/json' \
    -d '{"model_kind":"dummy","include_leakage":false,"stratify":true,"save":false}' | python3 -m json.tool
  ```
  **Point out:** `accuracy` is ~0.76, `roc_auc` is `0.5`, and `f1` is `0.0`.
- **Ask:**
  - Q: What does `roc_auc = 0.5` mean? — A: Random guessing; the model has zero ability to separate defaults from non-defaults.
- **Done when:** candidates can explain why Dummy is the mandatory starting floor.

---

## Exercise (10 minutes)
Run `DummyClassifier` in `http://localhost:3000` (Card 2) and write down its `accuracy`, `f1`, `roc_auc`, and `confusion_matrix`.

## Done-check
1. Define prediction-time boundary.
2. Explain why accuracy misleads on imbalanced targets.
3. Read a `DummyClassifier` confusion matrix.

