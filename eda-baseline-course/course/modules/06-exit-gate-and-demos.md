# Module 6 — Exit Gate & Live Demos

Teach-skill content file. Stack: `lab` (`:8000`) + `web` (`:3000`).
Time: about 60–75 minutes.

## Objectives
Diagnose 6 live EDA/baseline faults from evidence (`scripts/break.sh`) and pass the 5-point Exit Gate audit.

## Stack requirements
`scripts/setup.sh` READY, then `scripts/fix.sh` to start from a clean baseline.

---

### Beat 6.1 — Break It, Diagnose It (6 Classic EDA-to-Baseline Bugs)
- **Visual:** Terminal + Workbench UI (`http://localhost:3000`, Card 4: Exit Gate Auditor)
- **Say:** The instructor injects one bug at a time; candidates inspect the metrics, errors, and Exit Gate output to diagnose the root cause.
- **Demo (run: agent):** run one fault at a time, let candidates diagnose, then reveal and run `scripts/fix.sh`:
  ```bash
  scripts/break.sh target-leakage       # evidence: ROC-AUC jumps to ~0.99; Exit Gate FAILS on no_target_leakage
  scripts/break.sh data-leakage         # evidence: scaler mean shifted by unseen test distribution
  scripts/break.sh unstratified-split   # evidence: Exit Gate FAILS on stratified_split
  scripts/break.sh accuracy-trap        # evidence: ~76% accuracy, 0.50 ROC-AUC, 0.0 F1
  scripts/break.sh missing-imputer      # evidence: ValueError: Input X contains NaN
  scripts/break.sh missing-eval-metrics # evidence: accuracy hides 0% recall on minority class
  scripts/fix.sh                        # restores clean logreg baseline
  ```
  **Point out:** Every single fault maps directly to one of the 5 Exit Gate checks.
- **Ask:**
  - Q: Which fault produces the most deceptive "good" offline score? — A: `target-leakage` (~0.99 ROC-AUC) and `accuracy-trap` (~76% accuracy on Dummy).
- **Done when:** the room diagnoses at least 4 of 6 faults without hints.

### Beat 6.2 — Final Exit Gate Sign-Off
- **Visual:** Workbench UI (`http://localhost:3000`, Card 4: Run Exit Gate Check)
- **Say:** Every candidate runs the 5-point Exit Gate check and presents their EDA-to-Baseline findings.
- **Demo (run: instructor):** Click **Run Exit Gate Check** on `http://localhost:3000` (after `scripts/fix.sh`) and confirm `exit_gate_status: "PASS"` with all 5 checks `true`.
- **Done when:** all 5 Exit Gate checks pass.

---

## Exit Gate Rubric (5 Mandatory Checks)
1. `no_target_leakage`: Zero post-outcome features (`post_loan_collections_calls` excluded).
2. `stratified_split`: `stratify=y` used on imbalanced target.
3. `beats_dummy_baseline`: Model ROC-AUC > Dummy ROC-AUC + 0.10.
4. `minimum_roc_auc`: Model ROC-AUC >= 0.72.
5. `reproducible_pipeline`: Saved `sklearn.pipeline.Pipeline` with fixed `random_state`.

## Clean-up
`scripts/fix.sh` or `scripts/setup.sh --reset`.

