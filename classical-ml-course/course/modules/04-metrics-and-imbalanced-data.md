# Module 4 — Metrics That Matter: Accuracy's Traps, Precision/Recall, F1 & ROC-AUC

Teach-skill content file. Topic 4 of Week 2 AM Thursday.  
Story anchor: *"A silent smoke alarm is 98.5% accurate — right up until the kitchen burns down."*  
Deck: `ML Fundamentals` pages `285–302` (Confusion Matrix, Type I/II Errors, Accuracy Trap, Precision/Recall/F1, ROC-AUC, Bayes Base Rate).  
Time: **~35 minutes**.

## Objectives
By the end of Module 4, candidates can expose why **accuracy fails on imbalanced classes**, read a **Confusion Matrix**, trade off **Precision vs Recall** via decision thresholds, interpret **$F_1$, ROC-AUC, and PR-AUC**, and align threshold selection with **business cost**.

---

### Beat 4.1 — Demo 2 (Required 5D): The Accuracy-Trap Fraud Model
- **Slides:** `285–292` · **Supplement:** *"The 98.5% Accurate Fraud Detector That Catches Zero Thieves"*
- **Say:**
  - *Say first:* *"Suppose only 1.5% of card charges are fraud. I built a 'genius' fraud detector in 1 line of Python: `return 0`. What accuracy does it get?"*
  - **Wrong intuition to expect:** *"1.5% accuracy!"* or *"50% accuracy!"* -> **Correction:** `98.5%` accuracy! And **0% Recall** on fraud — every single fraudster walks free! (Same trap as the slide deck's "Michael quitting" 98% accuracy example.)
- **Demo (run: agent):**
  ```bash
  python demos/demo2_accuracy_trap_fraud.py
  python demos/demo2_accuracy_trap_fraud.py --fraud-rate 0.005 --threshold 0.20
  ```
  **Point out:**
  - Look at the `DummyClassifier (most_frequent)` row: Accuracy `= 0.985`, **Recall = `0.000`**, **F1 = `0.000`**!
  - Now compare `LogisticRegression` at default `threshold=0.50` vs lowered `threshold=0.15` (and `--balanced` `class_weight='balanced'`): Recall jumps dramatically while total business cost (`$500 * FN + $10 * FP`) plunges!
- **Ask:**
  - Q: Why did `DummyClassifier` score 98.5% accuracy while catching zero fraud? — A: Because 98.5% of rows are legitimate (`y = 0`), so blindly predicting `0` gets 98.5% right without detecting a single positive case.
- **Done when:** everyone in the room can explain why Accuracy cannot be trusted alone on imbalanced datasets.

### Beat 4.2 — Confusion Matrix, Precision, Recall & $F_1$
- **Slides:** `293–298`
- **Say:**
  - **Four boxes of truth vs prediction:**
    - **TP:** Real fraud flagged as fraud (caught!)
    - **TN:** Safe transaction cleared (normal!)
    - **FP (Type I Error / False Alarm):** Good customer blocked (annoyed diner / review cost)
    - **FN (Type II Error / Missed Threat):** Real fraud missed / defective bearing breaks on line!
  - **Two questions every stakeholder asks:**
    - **Precision** `= TP / (TP + FP)`: *"When the alarm rings, how often is it actually positive?"* High cost for false alarms (spam filter, luxury marketing mailers) -> maximize **Precision**.
    - **Recall (Sensitivity)** `= TP / (TP + FN)`: *"Out of all real positives, what fraction did we catch?"* High cost for missed cases (fraud, cancer screening, machine failure) -> maximize **Recall**.
  - **$F_1$ Score:** `2 * Precision * Recall / (Precision + Recall)` — harmonic mean; collapses toward `0` if *either* Precision or Recall is tiny (unlike naive arithmetic average!).
- **Ask:**
  - Q: For **Predictive Maintenance** on a \$500,000 factory turbine (false check costs \$200, unplanned meltdown costs \$100,000), should you optimize Precision or Recall first? — A: **Recall** — missing a failing bearing (`FN`) is 500x costlier than an extra inspection (`FP`).
  - Q: For sending an annoying "Your account may be locked!" SMS to VIP shoppers, which error hurts customer trust most (`FP` or `FN`)? — A: `FP` (false alarm), meaning higher **Precision** matters before firing automated blocks.
- **Done when:** candidates compute Precision, Recall, and F1 from a 2x2 matrix and justify which one fits a given business cost.

### Beat 4.3 — Thresholds, ROC-AUC vs PR-AUC & Business Cost
- **Slides:** `299–302`
- **Say:**
  - Models output **probabilities**, not labels! Moving the **threshold** slides along the Precision-Recall tradeoff without retraining:
    - Lower threshold (`0.5 -> 0.15`) -> catch more fraud (**Recall up**), trigger more false alarms (**Precision down**).
  - **ROC Curve & ROC-AUC:** Plots `TPR` (Recall) vs `FPR = FP / (FP + TN)` across every threshold. `AUC = 0.5` is a random coin flip; `AUC = 1.0` means perfect ranking (every positive scores higher than every negative).
  - **Caveat on severe imbalance (`1%` positive):** Because `TN` is huge, `FPR = FP / (FP + TN)` stays tiny even with many false alarms! That is why **PR-AUC (Average Precision)** is even sharper than ROC-AUC on rare events (fraud, anomalies).
- **Demo (run: agent):** sweep thresholds live on our Fraud dataset to find the minimum business-cost threshold.
  ```bash
  python demos/demo2_accuracy_trap_fraud.py --sweep --cost-fn 500 --cost-fp 10
  ```
  **Point out:** Watch Precision fall, Recall rise, and Total Business Cost hit a U-shaped minimum far below threshold `0.50`.
- **Ask:**
  - Q: Does ROC-AUC depend on choosing threshold `0.50`? — A: No! ROC-AUC evaluates ranking quality across **all** thresholds `0..1`, which is why a model with great ROC-AUC (`0.92`) can still score low Recall at default `0.50` on imbalanced data until you tune the threshold!
- **Done when:** candidates distinguish threshold-independent ranking (`ROC-AUC` / `PR-AUC`) from threshold-dependent operating metrics (`Precision`, `Recall`, `F1`, Business Cost).
