# Cheat Sheet & Real-World AI/ML Scenarios

## 1. Quick Reference

| Question | What to Inspect | Warning Sign |
| :--- | :--- | :--- |
| What shape is this feature? | Histogram + `Mean`, `Median`, `P99`, `Max` | `Mean > Median` (skew) or `Max >> P99` (heavy tail) |
| Does the mean represent everyone? | `StdDev`, `Range`, `Median` vs `Mean` | Equal means with huge variance gap; extreme outlier |
| What does a positive alert mean? | Base rate + `10,000`-case `TP / (TP + FP)` | Rare event (`< 2%`) + non-zero false-alarm rate |
| Will this dataset generalize? | Group shares vs population + silent dropouts | Front-row / `90% Urban` demographic imbalance |
| Is this metric improvement real? | Sample size `n` + repeatability over days | Acting on `n=20` Morning 1 spikes |

---

## 2. Five Real-World Scenarios

1. **Weather Forecasting & Uncertainty:** Average rain (`2 mm/day`) hides heavy-tailed floods; honest forecasters share distribution odds so events prepare smartly instead of trusting false `100%` promises.
2. **Medical-Test False Alarms:** `1%` prevalence, `95%` sensitivity, `~4.09%` false-alarm rate -> out of `10,000` people, `95` true positives sit inside `~500` alerts (**`19%`**), explaining confirmation tests before invasive action.
3. **Fraud Screening Alerts:** `0.2%` fraud prevalence (`20 / 10,000`), `90%` recall, `2%` false alarms -> `18` frauds caught vs `199.6` honest users flagged (**`8.27%`**). Trigger lightweight `2FA SMS`, not hard account bans.
4. **Regional Churn Failure:** `90% Urban / 10% Rural` training sample learns `~7%–9%` churn vs `15.0%` national reality (`50/50`), failing silently across rural markets until demographic proportions are balanced.
5. **A/B Checkout Testing:** `n=20` visitors per variant creates fake `±10 pt` swings when pages are equal (`10% vs 10%`); scaling to `n=1,000` across multiple weeks shrinks noise (`~1 pt`) so real `+6 pt` gains show consistently.

