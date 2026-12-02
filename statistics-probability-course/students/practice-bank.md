# Student Practice Bank — Hints & 5-Question Mixed Recap

Use this bank alongside [self-check-quiz.md](self-check-quiz.md) and `/practice-statistics` to test all five topics. It is **student-safe**: it never shows copied instructor answer scripts or completed lab code.

---

## 4-Step Practice Protocol (When Stuck on a Lab or Problem)

Work through one level at a time instead of jumping ahead:
1. **Level 1 — Spot the Concept:** Name which of the 5 topics applies (shape, spread vs. center, base-rate Bayes, sampling bias, or noise vs. signal).
2. **Level 2 — Set Up Concrete Numbers:** Write down `mean` vs `median`, sketch a `10,000`-case table, or compare the sample subgroup ratio against the full population.
3. **Level 3 — Check One Calculation / Condition:** Verify the order of `if` checks (`heavy_tailed` before `right_skewed`), confirm the Bayes denominator includes **both** `True Positives` and `False Positives`, or check `abs(sample_share - pop_share) > tolerance`.
4. **Level 4 — Verify by Running & Explaining:** Run the matching `demos/demo_0X_*.py` or `python3 exercises/exercise_0X_*.py` script and explain *in plain English* why the result makes sense.

---

## Mixed Question Bank (Select 1 per Topic for a 5-Question Recap)

### Topic 1 — Distributions & Their Shapes
- **Q1A:** Daily checkout latency logs show `Median = 12 ms`, `Mean = 24 ms`, `P99 = 140 ms`, `Max = 1,950 ms`. Which personality is this (`normal`, `right_skewed`, or `heavy_tailed`), and what happens if an engineer standardizes it assuming Gaussian limits?
- **Q1B:** Customer ages center around `Mean = 34.1`, `Median = 34.0`, `Max = 63`. What does that tell you about skew and feature scaling?
- **Check-Your-Reasoning Rubric:** Did you compare `Max` to `Median`/`P99` first for extreme spikes (`heavy_tailed`), then `Mean > Median` (`right_skewed`), and connect the shape to outlier sensitivity / log transforms / tail risk?

### Topic 2 — Mean, Variance & Spread
- **Q2A:** Two weather sensors both average `20°C` over 7 days. Sensor A ranges `18°C–22°C`; Sensor B ranges `2°C–38°C`. Why does the same mean hide different risk?
- **Q2B:** Five junior engineers earn `$54k–$58k`, and one VP joins at `$650k`. Compute mentally whether Mean or Median jumps dramatically, and explain which metric reflects a typical team salary.
- **Check-Your-Reasoning Rubric:** Did you name spread (`Variance`, `Standard Deviation`, `Range`) as what separates equal means, and verify that `Mean` gets pulled toward one outlier while `Median` resists?

### Topic 3 — Probability, Conditional Probability & Bayes
- **Q3A:** In plain words, what is the difference between `P(Alert | Fraud)` and `P(Fraud | Alert)`?
- **Q3B (Hand Calculation):** Suppose a credit-card system flags anomalies among `10,000` transactions. Only `20` transactions are real fraud (`0.2%` base rate). The model has `90%` sensitivity (`P(Alert | Fraud)`) and a `2%` false positive rate (`P(Alert | Normal)`). Compute by hand:
  1. True Positives out of `20` real frauds,
  2. False Positives out of `9,980` normal transactions,
  3. Total Alerts, and
  4. Approximate `P(Fraud | Alert)`.
- **Q3C (Base-Rate Intuition):** You re-run the same test with a rarer base rate (`0.125%`). Why must total alerts mostly come from the negative majority, and how does scaling to `100,000` keep case counts whole?
- **Check-Your-Reasoning Rubric:** Did you keep the false positives (`~200` in Q3B) in the denominator (`18 / 217.6 ≈ 8.27%`) instead of confusing sensitivity (`90%`) with posterior odds?

### Topic 4 — Sampling, Bias & Confidence
- **Q4A:** Classify the bias type and cure for each scenario:
  1. Training an admissions predictor only on past *admitted* applicants.
  2. Polling only Friday morning VIP customers and claiming it reflects all weekly shoppers.
  3. Sending a voluntary feedback link and assuming the loud 1-star and 5-star replies represent average users.
- **Q4B:** An ML dashboard trains `50,000` rows collected `90%` from low-churn urban users when the national user base is `50% Urban / 50% Rural`. Does increasing sample size from `200` to `50,000` fix the model? Why or why not?
- **Check-Your-Reasoning Rubric:** Did you distinguish **Selection/Coverage**, **Survivorship**, and **Self-Selection** bias, explain why more biased rows stay biased, and know when to say `"we do not know yet"`?

### Topic 5 — Hypothesis Thinking: Signal vs. Noise
- **Q5A:** Day 1 of an A/B checkout test (`n = 20` per arm) shows `25%` vs `15%`. Why should the team say *"we do not know yet"* instead of shipping Variant B?
- **Q5B:** Week 1 shows `+0.6%` diff, Week 2 shows `-0.3%` diff, Week 3 shows `+0.4%` diff across `1,000` users per group. Is that signal or noise? Contrast with `(+6.9%, +4.9%, +5.7%)`.
- **Check-Your-Reasoning Rubric:** Did you separate noisy one-off flips or tiny near-zero swings from a **repeated, directional** gap measured at healthy sample size?

