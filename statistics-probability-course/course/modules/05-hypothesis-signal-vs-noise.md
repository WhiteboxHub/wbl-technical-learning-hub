# Module 05 — Topic 5: Hypothesis Thinking – Signal vs Noise

**Timing:** `2:30 – 2:45` (15 minutes: Beat 5.1 `7m`, Beat 5.2 `8m`)  
**Slides:** Slides 22–24 in [statistics-probability-slides.md](../slides/statistics-probability-slides.md) | `Essential Math for ML` (`ML_Fundamentals.pdf`): **pp. 255–257** (Noise/Overfitting backdrop; formal hypothesis tests excluded by scope -> `NEW slide` tags on Slides 22–24)  
**Primary Demo:** [demo_05_signal_vs_noise.py](../../demos/demo_05_signal_vs_noise.py)  
**Scope Note:** Focus strictly on **hypothesis thinking, signal vs. noise, observations vs. evidence, and random variation**. Do **not** introduce formal procedures (*p*-values, *t*-tests, ANOVA, chi-square).

> **Story Transition (Topic 4 -> Topic 5):** Back to our weather forecaster! Two Mondays in a row happen to drizzle while Tuesdays are dry. Is there a real calendar weather **signal**, or just random **noise**? Let's test that intuition on an A/B checkout page.

---

## Beat 5.1 — What Is a Hypothesis? Observations vs. Evidence

### 1. Beat Number and Title
Beat 5.1 — What Is a Hypothesis? Observations vs. Evidence (`~7 min`, `run: agent`)

### 2. Slide & PDF Cue
- **Slide 22** (`NEW slide`: Hypothesis, Observations vs. Evidence, and Random Variation | related backdrop: `ML_Fundamentals.pdf` **pp. 255–257** Noise vs. Signal in modeling).

### 2. Learning Objective
Define a **hypothesis** simply and distinguish a one-off **observation** (and **random noise**) from consistent **evidence** of a real **signal**.

### 3. Instructor Opening Statement
> "Human brains turn coincidences into fake patterns. Hypothesis thinking asks: **'If nothing actually changed at all, how wildly would pure luck bounce?'**"

### 4. Technical Definition
- **Hypothesis:** A testable expectation about reality (always weighed against *"what if there is zero real difference?"*).
- **Observation:** A single recorded snapshot (`one morning`).
- **Evidence:** Repeatable, stable results at larger scale.
- **Signal vs. Noise:** True underlying difference (**signal**) vs. unpredictable random scatter (**noise**).

### 5. Simple Explanation
Trying to hear a friend whispering (**signal**) across a loud cafeteria (**noise**): one plate clatter (`observation`) proves nothing; listening longer lets random clatters average away so a steady voice emerges.

### 6. Real-World Example
Three rainy Mondays in a row create a superstition (`observation`); checking years of weather logs tests whether Mondays truly differ (`evidence`).

### 7. AI/ML Engineering Relevance
Comparing `Prompt B` vs. `Prompt A` on `15` queries invites coin-flip noise; reliable gains require stable margins across larger fair test suites.

### 8. Instructor Talking Points
Run `demo_05_signal_vs_noise.py` first and let students gasp at `Morning 1: A=25.0% | B=15.0%` when both pages are literally identical `10%` clones!

### 9. Practical Demonstration (`run: agent`)
```bash
python3 demos/demo_05_signal_vs_noise.py
```

### 10. Expected Output
```text
=== Topic 5 Demo: Hypothesis Thinking — Signal vs. Noise ===

1. A/B Checkout Page Trap (True Reality: Version A = 10%, Version B = 10% -> NO difference!)
   Small sample (n=20 visitors each) — 5 separate mornings:
     Morning 1: A= 25.0% | B= 15.0% | Diff=-10.0 pts  [Looks like a huge winner!]
     Morning 2: A=  5.0% | B= 10.0% | Diff= +5.0 pts  [Close]
     Morning 3: A= 10.0% | B= 10.0% | Diff= +0.0 pts  [Close]
     Morning 4: A= 25.0% | B= 15.0% | Diff=-10.0 pts  [Looks like a huge winner!]
     Morning 5: A=  5.0% | B=  5.0% | Diff= +0.0 pts  [Close]

   Larger sample (n=1,000 visitors each) — same EQUAL reality:
     Week 1   : A= 10.5% | B=  9.3% | Diff= -1.2 pts  [Noise shrinks!]
     Week 2   : A= 10.3% | B= 10.2% | Diff= -0.1 pts  [Noise shrinks!]
     Week 3   : A=  9.1% | B=  8.3% | Diff= -0.8 pts  [Noise shrinks!]

2. Real Signal (True Reality: Version A = 10%, Version B = 16% -> B is genuinely better)
     Week 1   : A=  9.7% | B= 16.6% | Diff= +6.9 pts  [Consistent signal!]
     Week 2   : A= 10.1% | B= 15.0% | Diff= +4.9 pts  [Consistent signal!]
     Week 3   : A=  9.9% | B= 15.6% | Diff= +5.7 pts  [Consistent signal!]

Takeaway:
  - One lucky morning (n=20) is an OBSERVATION, not EVIDENCE.
  - Noise swings wildly at small sample sizes; true signal stays consistent as evidence grows.
```

### 11. Common Misconceptions
- *"A 10-percentage-point lead (`25% vs 15%`) must be real!"* -> At `n=20`, that entire lead is just `5 clicks vs 3 clicks`!

### 12. Questions to Ask Students
1. In Morning 1 (`25.0%` vs `15.0%` out of `n=20`), how many visitors apart were A and B?

### 13. Expected Answers
*[Instructor Only — withhold while screen-sharing]*
1. Only **2 clicks** (`5` vs `3`)! Just two shoppers swinging creates a fake 10-point headline.

### 14. Short Recap & Done Criterion
Small-sample spikes are observations full of noise. Next: applying that discipline to checkout A/B tests.  
**Done when:** Students explain why `25% vs 15%` at `n=20` is literally `2 clicks` of random jitter rather than a repeatable signal.

---

## Beat 5.2 — Real-World ML Scenario: A/B Testing a Checkout Page Without Fooling Yourself

### 1. Beat Number and Title
Beat 5.2 — Real-World ML Scenario: A/B Testing a Checkout Page Without Fooling Yourself (`~8 min`, `run: instructor`)

### 2. Slide & PDF Cue
- **Slides 23–24** (`NEW slide`: Checkout A/B Noise Shrinkage vs. Consistent Signal & 3 Experiment Hygiene Rules).

### 2. Learning Objective
Separate small-sample illusions from repeatable evidence in an **A/B checkout page test** (**Outcome 5**).

### 3. Instructor Opening Statement
> "A teammate sees Morning 1 (`A=25%, B=15%`) and wants to ship Version A at 10:30 AM. Why do we wait until larger evidence rolls in?"

### 4. Technical Definition
**A/B testing hygiene** prevents acting prematurely on high-variance small samples by tracking larger balanced groups over multiple periods to confirm noise shrinkage and directional consistency.

### 5. Simple Explanation
At `n=1,000` per bucket, equal pages (`10% vs 10%`) shrink cleanly inside `~1 pt` (`-1.2, -0.1, -0.8`). Meanwhile, when B truly improves conversion (`10% vs 16%`), all three weeks deliver steady gains (`+6.9, +4.9, +5.7` pts).

### 6. Real-World Example — Checkout A/B Testing (4-Part Breakdown)
- **Real-world problem:** Product team wants to launch a new ML-ranked checkout layout without acting on noisy streaks.
- **Statistical / probability concept:** **Signal vs. Noise**, **Random Variation**, and **Observations vs. Evidence**.
- **How the concept helps:** Shows why `n=20` morning swings are meaningless luck, whereas persistent positive margins at `n=1,000` prove genuine lift.
- **What happens if misunderstood:** Teams ship random regressions or delete genuinely helpful improvements based on one unlucky morning.

### 7. AI/ML Engineering Relevance
Directly achieves **Outcome 5** (*Recognize meaningful signal vs random noise*). Critical for evaluating models, prompts, rankings, and pricing tests.

### 8. Instructor Talking Points
Put **Slide 24** (`3 Rules for Honest Experiments`) on screen comparing Part 1 (`n=1,000` equal) vs. Part 2 (`n=1,000` signal).

### 9. Practical Demonstration & 3-Minute Signal-vs-Noise Classification Activity (`run: instructor`)
Before pointing at Part 2 in `demo_05_signal_vs_noise.py`, give students **3 minutes** to judge 3 A/B logs on paper:
1. `n=20`: `[-10.0, +5.0, +0.0]` pts
2. `n=1,000`: `[-1.2, -0.1, -0.8]` pts
3. `n=1,000`: `[+6.9, +4.9, +5.7]` pts

Which is `"not enough evidence"`, which is `"noise"`, and which is `"signal"`? Then verify against Parts 1 & 2 of `python3 demos/demo_05_signal_vs_noise.py` already on screen!

### 10. Expected Output
```text
   Larger sample (n=1,000 visitors each) — same EQUAL reality:
     Week 1   : A= 10.5% | B=  9.3% | Diff= -1.2 pts  [Noise shrinks!]
     Week 2   : A= 10.3% | B= 10.2% | Diff= -0.1 pts  [Noise shrinks!]
     Week 3   : A=  9.1% | B=  8.3% | Diff= -0.8 pts  [Noise shrinks!]

2. Real Signal (True Reality: Version A = 10%, Version B = 16% -> B is genuinely better)
     Week 1   : A=  9.7% | B= 16.6% | Diff= +6.9 pts  [Consistent signal!]
     Week 2   : A= 10.1% | B= 15.0% | Diff= +4.9 pts  [Consistent signal!]
     Week 3   : A=  9.9% | B= 15.6% | Diff= +5.7 pts  [Consistent signal!]
```

### 11. Common Misconceptions
- *"Noise vanishes completely at `n=1,000`."* -> Noise **shrinks** (`-1.2, -0.1, -0.8`), never drops cleanly to `0.0`.

### 12. Questions to Ask Students
1. Look at Part 1 vs. Part 2 at `n=1,000`: name two clues proving Part 2 is real signal.

### 13. Expected Answers
*[Instructor Only — withhold while screen-sharing]*
1. (a) Magnitude (`+4.9` to `+6.9` pts) sits well outside the `~1 pt` noise range seen at `n=1,000`; and (b) consistency across all 3 weeks in the same positive direction.

### 14. Short Recap & Done Criterion
Observations happen fast; evidence takes size and repeatability. Now return to **Act 3: The Retelling**!  
**Done when:** Students classify small-sample flips (`n=20`), collapsed equal-truth variance (`n=1,000` around `±1 pt`), and multi-week directional signal (**Outcome 5**).

---

## Module Closing — Exercise, Done-Check & Clean-Up

### Exercise
After class, students complete Part 2 (`evaluate_ab_observations`) in `# TODO` starter lab [exercise_03_sampling_and_signal.py](../../exercises/exercise_03_sampling_and_signal.py). *(Instructor reference: `course/solutions/solution_03_sampling_and_signal.py` — do not display while screen-sharing.)*

### Done-check
Log `yes` / `partial` / `no` in `.class/progress.md` for Beats `5.1`–`5.2` (Outcome 5: Signal vs. Noise without premature *p*-value complexity).

### Clean-up
Note any unexpected demo fluctuations (`demo_05` seeded runs) and open Act 3 (`Module 06`) for student retelling and exit checks.

