# Student Learning Guide — 5 Core Topics in Plain English

**Anchor Habit:** *"Never fake certainty—check shape, spread, base rate, sampling fairness, and repeatability honestly."*

---

## Topic 1: Distributions and Their Shapes
- **Distribution:** Skyline showing how often values fall into each bucket across a dataset.
- **Normal (Bell-Shaped):** Symmetric around the middle (`Mean ≈ Median`); standard scaling behaves cleanly.
- **Right-Skewed:** Bulk sits left, high tail stretches right (`Mean > Median`); high orders pull averages upward.
- **Heavy-Tailed:** Calm majority hiding occasional extreme spikes (`StdDev >> Mean`); Gaussian safety assumptions break on tail risk.

## Topic 2: Mean, Variance, and Spread
- **Mean:** Arithmetic sum divided by count; sensitive to single outliers.
- **Median:** Middle sorted value; resists outlier jumps.
- **Variance & Standard Deviation:** Measure how tightly values stay near the mean (Model A `StdDev=1.20` vs. Model B `StdDev=13.62` at the exact same `20.00` mean and median!).

## Topic 3: Probability, Conditional Probability, and Bayes
- **Conditional Probability `P(A | B)`:** Shrink your world strictly to cases where `B` happened (`P(Test+ | Sick)` != `P(Sick | Test+)`).
- **Bayes via `10,000` Natural Counts:** Split by Base Rate -> count True Positives vs. False Positives -> divide `TP / (TP + FP)`. Rare events drown high-sensitivity tests in false alarms (`19.0%` medical, `8.27%` fraud).

## Topic 4: Sampling, Bias, and Confidence
- **Random Sampling:** Gives every sub-group fair probability of selection.
- **Three Ways a Sample Lies (& How Caught):**
  1. *Selection / Coverage Bias* (`Front Row` / `90% Urban`) -> compare sample shares against population demographics.
  2. *Survivorship Bias* (`only measuring active survivors`) -> audit dropouts and missing pre-filter logs.
  3. *Self-Selection Bias* (`voluntary ratings only`) -> check response rates vs. passive usage metrics.
- **Confidence to say `"We do not know yet"`:** Bias isn't fixed by size, and small random samples bounce noisily.

## Topic 5: Hypothesis Thinking — Signal vs. Noise
- **Hypothesis:** Testable expectation compared against *"nothing actually changed."*
- **Observation (`n=20`) vs. Evidence (`n=1,000+`):** One lucky morning bounces wildly (`±10 pts`); true signal shrinks noise and stays consistent across repeated periods.

