# Statistics & Probability for ML — Presentation Slides

**Story Anchor:** *"The weather forecaster who is never certain, only honest about the odds."*  
**Flow:** Intro (`1–4`, 15m) -> Topic 1 (`5–8`, 30m) -> Topic 2 (`9–11`, 30m) -> Break (`12`, 10m) -> Topic 3 (`13–17`, 35m) -> Topic 4 (`18–21`, 30m) -> Topic 5 (`22–24`, 15m) -> Conclusion & Exit Check (`25–27`, 15m)  
**Deck Convention:** Each slide notes corresponding `Essential Math for ML` (`ML_Fundamentals.pdf`) pages and marks custom/extended visuals with **`[NEW slide]`**.

---

## Slide 1 — Statistics & Probability for ML (AI Engineering)
*Source Cue:* `ML_Fundamentals.pdf` pp. 2, 6–7 + **`[NEW slide]`** *(Session Title & Three-Act Framing)*

**Before `.fit()`, Think Like an Honest Forecaster**
- Focus on visual intuition, real counts, and ML impact—not memorizing formula walls.
- Three acts today: **1. Promise -> 2. Telling -> 3. Retelling**.

---

## Slide 2 — Act 1: The Weather Forecaster Story
*Source Cue:* `ML_Fundamentals.pdf` pp. 11, 45 (*Weather Forecasting example*) + **`[NEW slide]`** *(Story Anchor Contrast)*
```text
Forecaster A (False Certainty)       Forecaster B (Honest Odds)
-------------------------------       --------------------------
"Average rain = 2 mm. 100% dry!"      "70% sunny, 30% chance of heavy storm."
-> Ruined wedding in sudden storm     -> You pack a tent & decide smartly
```
Honest AI engineers report **shapes, spreads, base rates, fair samples, and real signals**.

---

## Slide 3 — Today's Three Core Questions
*Source Cue:* **`[NEW slide]`** *(Syllabus Curiosity Hooks)* | Background: `ML_Fundamentals.pdf` p. 6

1. **Can a single average hide disaster?** *(Topics 1 & 2)*
2. **If a test is 95% accurate, why can positives still be mostly false alarms?** *(Topic 3)*
3. **How do datasets lie—and how do we tell real progress from luck?** *(Topics 4 & 5)*

---

## Slide 4 — Five Expected Student Outcomes
*Source Cue:* **`[NEW slide]`** *(Session Outcomes & ML Map)* | Roadmaps: `ML_Fundamentals.pdf` pp. 7, 147–148
1. Read a distribution plot and explain what it implies for an ML model.
2. Explain **Bayes** using a worked `10,000`-case example—no formula reciting.
3. Name **three ways a sample can lie** and how each is caught.
4. Explain why two datasets with the **same mean** can behave totally differently.
5. Distinguish a meaningful **signal** from random **noise**.

---

## Slide 5 — Topic 1: What Is a Distribution?
*Source Cue:* `ML_Fundamentals.pdf` p. 108 (*Normal / Binomial shapes*) + **`[NEW slide]`** *(Live Skyline SVG Comparison)*

*A single average hides the skyline. A distribution plots **every value bucket** and how often it occurs.*

![Distributions Comparison — Normal, Right-Skewed, and Heavy-Tailed](../../demos/output/distributions_comparison.svg)

```text
API Latency (Normal, ms) — Demo 1 Live Output
  93-104 ms | #############                    (108)
 104-114 ms | #########################        (208)
 114-124 ms | ################################ (269)  <-- Mean = 119.7 | Median = 119.7
 125-135 ms | ##########################       (217)
 135-145 ms | ############                     (98)
```
**Demo:** `python3 demos/demo_01_distribution_plotter.py` (`demos/output/distributions_comparison.svg`)

---

## Slide 6 — Three Distribution Personalities
*Source Cue:* `ML_Fundamentals.pdf` pp. 184–186 (*Gaussian vs. Skewed, Outliers, IQR Box Plots*) + **`[NEW slide]`** *(Heavy-Tailed Personality)*
```text
1) NORMAL (Symmetric Bell)       2) RIGHT-SKEWED                3) HEAVY-TAILED
   Symmetric around center          Tail stretches right           Calm base + rare giant spikes
         .-"""-.                    ###                             #####
       .'       '.                  #######                         ##
     .'           '.                ############__                  #
   -'---------------'-              '----------------'____          #_____________________*
   Mean ≈ Median                    Mean > Median                  StdDev >> Mean; huge Max!
```

---

## Slide 7 — Demo 1 Numbers: Shapes Change ML Behavior
*Source Cue:* `ML_Fundamentals.pdf` pp. 187, 189 (*Z-Score Scaling & Log Transform*) + **`[NEW slide]`** *(Real Feature Benchmarks)*

| Dataset | Shape | Mean | Median | P99 | Max | ML Implication |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| API Latency (ms) | Normal | `119.7` | `119.7` | `154.3` | `176.3` | Z-score scaling behaves cleanly |
| Order Value ($) | Right-Skewed | `$49.6` | `$42.2` | `$154.5` | `$211.6` | Tail pulls Mean > Median; inspect log transform |
| Error Spike Size | Heavy-Tailed | `16.3` | `9.6` | `98.4` | `828.8` | Standard Gaussian assumptions break on tail risk! |

---

## Slide 8 — ML Plot-Reading Checklist
*Source Cue:* **`[NEW slide]`** *(3-Minute Student Feature Classification Activity)* | Reference: `ML_Fundamentals.pdf` pp. 184–189
1. Compare **`Mean` vs `Median`** -> Large gap signals skew.
2. Check **`P99` & `Max` vs `Median`** -> Huge jump signals heavy-tail spikes.
3. Ask before dropping points: *Sensor glitch, or real high-risk events?*

---

## Slide 9 — Topic 2: Same Mean, Different Spread (`20` vs `20`)
*Source Cue:* `ML_Fundamentals.pdf` pp. 54–66 (*Central Tendency, Dispersion, House Price Spread "Why We Care"*) + **`[NEW slide]`** *(Equal Mean, `129x` Variance Visual)*

**Weather Anchor:** Two forecasts both average `20°C`.

![Same Mean, Different Spread Comparison](../../demos/output/same_mean_different_spread.svg)

```text
  Model A (Steady)  0 |..................**#**..................| 40   [18, 19, 20, 20, 20, 21, 22]
  Model B (Erratic) 0 |..*..*....*.........#.........*....*..*..| 40   [ 2,  5, 10, 20, 30, 35, 38]
```
| Model | Mean | Median | Range | Variance | StdDev |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Model A (Steady)** | `20.00` | `20.00` | `4.0` | `1.43` | `1.20` |
| **Model B (Erratic)** | `20.00` | `20.00` | `36.0` | `185.43` | `13.62` |

**Demo:** `python3 demos/demo_02_mean_variance_spread.py` (`demos/output/same_mean_different_spread.svg`)

---

## Slide 10 — Variance & Standard Deviation Simply
*Source Cue:* `ML_Fundamentals.pdf` pp. 21–23, 61–65 (*Deviation, Variance, Standard Deviation Intuition*)
- Why square distances from the mean? Because `(18 - 20) = -2` and `(22 - 20) = +2` cancel to zero!
- **Standard Deviation** takes the square root of Variance back to original units (minutes, dollars, degrees).

---

## Slide 11 — Outlier Trap: How One Number Makes the Mean Lie
*Source Cue:* `ML_Fundamentals.pdf` pp. 58–59, 185 (*Mean vs. Median Sensitivity*) + **`[NEW slide]`** *(`$650k` Executive Outlier Trap)*

| Group | Mean Salary | Median Salary | Lesson |
| :--- | :---: | :---: | :--- |
| **5 Engineers** | `$54.0k` | `$54.0k` | Fair center |
| **+1 Executive (`$650k`)** | `$153.3k` | `$55.0k` | Mean tripled; Median moved `$1k`! |

---

## Slide 12 — Mid-Session Break (10 Minutes)
*Source Cue:* **`[NEW slide]`** *(Reset & Pre-Bayes Intuition Anchor)*
Lock in your whiteboard guess before Bayes:
> *"If a test catches 95% of rare-disease cases and flashes POSITIVE... what are the real odds?"*

---

## Slide 13 — Topic 3: Conditional Probability (`P(A | B)`)
*Source Cue:* `ML_Fundamentals.pdf` pp. 12–18, 25–26 (*Probability Basics, Sample Space, Conditional & Joint Probability*)

Read `P(A | B)` as: **"Zoom strictly into cases where B happened."**
- `P(Positive Test | Sick)` (`95%`) != `P(Sick | Positive Test)`!
- Most NBA players are over 6'4" != Most people over 6'4" play in the NBA.

---

## Slide 14 — Bayes in Plain Words: Count Out of 10,000
*Source Cue:* `ML_Fundamentals.pdf` pp. 28–33 (*Medical Example `P(A)=0.01, P(B|A)=0.95, P(B)=0.05`*) & pp. 296–297 (*10,000-Tested Rare Screening Confusion Matrix*)

```text
                       10,000 Clinic Visitors
                     /                        \
     1% Sick (100 people)                  99% Healthy (9,900 people)
             |                                       |
   95% Sensitivity                          ~4.09% False-Alarm Rate
             v                                       v
    95 True Positives (+)                   405 False Positives (+)
```
**Total Positive Tests = `95 + 405 = 500`** -> **`95 / 500 = 19.0%`!** *(5-minute student hand-calc BEFORE running Demo 3)*

---

## Slide 15 — Formula Matches Natural Counts (Exact Even for Fractional Priors)
*Source Cue:* `ML_Fundamentals.pdf` pp. 31–32 (*Note typo `0.5` on p. 32 -> true denominator is `0.05`*) + **`[NEW slide]`** *(Fractional Prior Exact Scaling)*

```text
P(Disease | Positive) = (0.95 * 0.01) / 0.05 = 0.0095 / 0.05 = 0.1900 (19.00%)
```
**Demo:**
- `python3 demos/demo_03_bayes_calculator.py --scenario medical`
- `python3 demos/demo_03_bayes_calculator.py --prior 0.00125 --sensitivity 0.95 --fpr 0.05` *(scales `10,000 -> 100,000` so `125` cases stay whole and `118.75 / 5112.50 = 2.32%` matches `posterior` exactly)*

---

## Slide 16 — Real ML Scenario: Fraud Screening Alerts
*Source Cue:* `ML_Fundamentals.pdf` p. 296 (*Imbalanced Rare Event Screening*) + **`[NEW slide]`** *(Fintech ML Fraud & Tiered Action)*

- Fraud Base Rate = `0.2%` (`20` frauds in `10,000` swipes). Recall = `90%`, False-Alarm Rate = `2%`.
- True Fraud Caught = `18`; Honest Shoppers Flagged = `199.6` -> **`18 / 217.6 = 8.27%`!**
- **Action:** Trigger quick `2FA SMS`, **not** automatic permanent card freezes.

**Demo:** `python3 demos/demo_03_bayes_calculator.py --scenario fraud`

---

## Slide 17 — Base Rates Decide What Alerts Mean
*Source Cue:* **`[NEW slide]`** *(Prior Sensitivity Comparison Table)*

| Scenario | Base Rate | Recall | False-Positive Rate | Real Odds Given Alert |
| :--- | :---: | :---: | :---: | :---: |
| Rare Disease Screen | `1.0%` | `95.0%` | `~4.09%` | **`19.00%`** |
| Fractional Screen (`100k` pop.) | `0.125%` | `95.0%` | `5.00%` | **`2.32%`** |
| Card Fraud Filter | `0.2%` | `90.0%` | `2.00%` | **`8.27%`** |
| High-Risk Clinic (`--prior 0.30`) | `30.0%` | `95.0%` | `4.09%` | **`90.87%`** |

---

## Slide 18 — Topic 4: Sampling Bias (Classroom Poll Demo)
*Source Cue:* `ML_Fundamentals.pdf` pp. 46–53 (*Population vs. Sample & Sampling Methods*) + **`[NEW slide]`** *(Front Row vs. Whole Room SVG)*

![Sampling Bias Classroom Poll Comparison](../../demos/output/sampling_bias_comparison.svg)

```text
  True Classroom (Rows 1-6) | n=120 | Mean Score= 69.3% | Ready= 31.7%
  Biased Front Row Only     | n= 20 | Mean Score= 87.1% | Ready=100.0%  (+17.8 pt lie!)
  Random Whole Room         | n= 20 | Mean Score= 75.0% | Ready= 45.0%  (Representative)
```
**Demo:** `python3 demos/demo_04_sampling_bias.py` (`demos/output/sampling_bias_comparison.svg`)

---

## Slide 19 — Three Ways a Sample Can Lie (& Detection)
*Source Cue:* `ML_Fundamentals.pdf` p. 53 (*Non-Probability Convenience Trap*) + **`[NEW slide]`** *(3-Minute Lie-Detector Card Activity)*

| Lie | Example | How to Catch It |
| :--- | :--- | :--- |
| **1. Selection / Coverage** | Polling Front Row; `90% Urban` churn sample | Compare sample group shares vs population demographics |
| **2. Survivorship** | Surveying Week-8 active users only | Check early dropouts and pre-filter missingness |
| **3. Self-Selection** | Reading only voluntary 1-star / 5-star reviews | Check response rates vs passive behavioral logs |

---

## Slide 20 — Real ML Scenario: Regional Churn Model Failure
*Source Cue:* **`[NEW slide]`** *(ML Production Case Study — Coverage Mismatch)*

- **True National (`50% Urban / 50% Rural`):** `15.0%` churn
- **Biased Sample (`90% Urban / 10% Rural`):** `7.0%` churn *(underestimates risk badly!)*
- **Balanced Random Sample (`n=200`):** `13.5%` churn *(accurate!)*

---

## Slide 21 — Confidence to Say `"We Do Not Know Yet"`
*Source Cue:* `ML_Fundamentals.pdf` p. 40 (*Inferential agenda placeholder*) + **`[NEW slide]`** *(Bias vs. Small-Sample Variability)*
- Bigger *biased* datasets never erase bias.
- Tiny *unbiased* samples still bounce (`+5.7` pts at `n=20` in Demo 4).
- Saying **"We don't have enough evidence yet"** stops costly bad decisions.

---

## Slide 22 — Topic 5: Hypothesis Thinking — Signal vs. Noise
*Source Cue:* `ML_Fundamentals.pdf` pp. 255–257 (*Noise vs. Signal Backdrop*) + **`[NEW slide]`** *(Hypothesis Thinking Without Formal p-Values)*

- **Hypothesis:** Testable expectation weighed against *"what if nothing changed?"*
- **Observation (`n=20`):** Single noisy reading.
- **Evidence (`n=1,000+`):** Repeatable pattern surviving across larger scale.

---

## Slide 23 — Checkout A/B Testing Without Fooling Yourself
*Source Cue:* **`[NEW slide]`** *(Noise Shrinkage vs. Directional Signal — 3-Min Verdict Activity)*

From `demo_05_signal_vs_noise.py`:
```text
1. Reality EQUAL (A = 10%, B = 10%):
   Small n=20  -> Morning 1: A=25.0% vs B=15.0% (-10.0 pts -> Fake Winner!)
   Large n=1000-> Week 1: -1.2 pts | Week 2: -0.1 pts | Week 3: -0.8 pts (Noise shrinks!)

2. Real Signal (A = 10%, B = 16%):
   Large n=1000-> Week 1: +6.9 pts | Week 2: +4.9 pts | Week 3: +5.7 pts (Consistent signal!)
```
**Demo:** `python3 demos/demo_05_signal_vs_noise.py`

---

## Slide 24 — Three Rules for Honest Experiments
*Source Cue:* **`[NEW slide]`** *(Practical Experiment Hygiene)*

1. State the skeptical baseline first (*"could this just be luck?"*).
2. Never ship or kill changes on Morning 1 (`5` vs `3` clicks).
3. Demand **both noise shrinkage and directional consistency**.

---

## Slide 25 — Act 3: Retelling & Three Things That Survive the Night
*Source Cue:* Callback to `ML_Fundamentals.pdf` p. 45 + **`[NEW slide]`** *(Student Story Retelling)*

1. **Averages without shape & spread lie** (check histograms, median, `StdDev`, `P99`/`Max`).
2. **Alerts without base rates lie** (count out of `10,000` with Bayes).
3. **Biased & tiny samples lie** (check *who's missing* and separate signal from noise).

---

## Slide 26 — Exit Check (Questions Only!)
*Source Cue:* `ML_Fundamentals.pdf` pp. 38, 68 (*Sample Question Format*) + **`[NEW slide]`** *(5-Outcome Oral Assessment)*

1. Plot shows `Median=110 ms`, `Mean=340 ms`, `Max=14,000 ms`. What shape is it & what ML risk exists?
2. `1%` (`100 / 10,000`) spoil; sensor catches `90` bad crates and false-alarms `396` healthy crates. Rough % true spoilage among alarms?
3. Name **3 ways a sample can lie** and how to catch each.
4. Both vendors average `20 min`. Why can switching to Vendor B break half your SLAs?
5. New prompt scores `80% vs 60%` on **5 queries**. Proven signal, or what do you say?

---

## Slide 27 — Bridge to Next Session
*Source Cue:* `ML_Fundamentals.pdf` pp. 69–77, 147–148 (*Next-Step ML Roadmap*) + **`[NEW slide]`** *(Homework & Setup Cue)*

Now that you read shapes, spreads, Bayes odds, sampling traps, and signals honestly:
- **Tonight (Students):** Run `bash scripts/setup.sh --student`, finish the `# TODO` starter labs (`exercises/exercise_01..03.py`), and try `"quiz me"` with `/practice-statistics`.
- **Next session -> How ML algorithms turn clean features into geometric patterns and predictions!**

