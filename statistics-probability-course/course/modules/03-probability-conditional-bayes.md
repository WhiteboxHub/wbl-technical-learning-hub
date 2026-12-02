# Module 03 — Topic 3: Probability, Conditional Probability, and Bayes

**Timing:** `1:25 – 2:00` (35 minutes: Beat 3.1 `10m`, Beat 3.2 `15m`, Beat 3.3 `10m`)  
**Slides:** Slides 13–17 in [statistics-probability-slides.md](../slides/statistics-probability-slides.md) | `Essential Math for ML` (`ML_Fundamentals.pdf`): **pp. 12–18, pp. 25–33, pp. 296–297** (+ `NEW slide` tags on Slides 15–17)  
**Primary Demo:** [demo_03_bayes_calculator.py](../../demos/demo_03_bayes_calculator.py)

> **Story Transition (Topic 2 -> Topic 3):** Back from break! Our weather forecaster works in Phoenix, where rain happens roughly **1 day out of 100**. Suddenly radar flashes a dark storm cloud (`95%` sensitive when rain is real, `~4%` false clutter on dry days). Do we cancel the outdoor event immediately, or update our starting odds honestly? That is **Bayes' Theorem**.

---

## Beat 3.1 — Basic and Conditional Probability: Narrowing the World

### 1. Beat Number and Title
Beat 3.1 — Basic and Conditional Probability: Narrowing the World (`~10 min`, `run: agent`)

### 2. Slide & PDF Cue
- **Slide 13** (`ML_Fundamentals.pdf` **pp. 12–17** Experiment, Sample Space, Event, **p. 18, pp. 25–26** Conditional `P(A|B)` & Joint Probability + `NEW slide`: Conditional Direction Swap).

### 2. Learning Objective
Explain basic vs. **conditional probability** $P(A \mid B)$ in plain English without swapping $P(A \mid B)$ and $P(B \mid A)$.

### 3. Instructor Opening Statement
> "Whenever you see the bar in `P(A | B)`, read it aloud as: **'Out of ONLY the cases where B already happened, how many are A?'** You ignore every world where B didn't happen."

### 4. Technical Definition
- **Basic Probability $P(A)$:** Fraction of all considered outcomes where event $A$ occurs.
- **Conditional Probability $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$:** Probability of $A$ restricted strictly to the subset where $B$ occurred.

### 5. Simple Explanation
Look at gray clouds outside: `P(Rain)` checks all 365 days; `P(Rain | Gray Clouds)` throws away sunny days and checks only cloudy days.

### 6. Real-World Example
If 10% of all inbox traffic is spam, `P(Spam) = 0.10`. Narrowing to messages mentioning *"urgent wire verification"* shrinks the universe so `P(Spam | Urgent Wire)` climbs sharply.

### 7. AI/ML Engineering Relevance
**Sensitivity / Recall** is $P(\text{Alert} \mid \text{Real Case})$, which is the reverse direction of **Precision** $P(\text{Real Case} \mid \text{Alert})$. Confusing those two directions ruins clinical and fraud models.

### 8. Instructor Talking Points
Put **Slide 13** up contrasting `P(Test+ | Sick)` vs `P(Sick | Test+)` and ask the NBA height check below.

### 9. Practical Demonstration (`run: agent`)
Set up the problem by showing the scenario prompt of `demo_03_bayes_calculator.py --scenario pdf` (`ML_Fundamentals.pdf` **pp. 28–33**), pausing right before looking at Step 3 so students work Beat 3.2 by hand first!
```bash
python3 demos/demo_03_bayes_calculator.py --scenario pdf
```

### 10. Expected Output
*(Revealed right after students complete the 10,000-patient count in Beat 3.2.)*

### 11. Common Misconceptions
- *"95% test sensitivity equals 95% probability of having the disease if positive."* -> Confuses $P(+ \mid \text{Disease})$ with $P(\text{Disease} \mid +)$.

### 12. Questions to Ask Students
1. Compare: *"Most NBA players are over 6'4\""* vs. *"Most people over 6'4\" are NBA players."* Which probability direction is huge, and which is tiny?

### 13. Expected Answers
*[Instructor Only — withhold while screen-sharing]*
1. `P(Over 6'4" | NBA)` is huge; `P(NBA | Over 6'4")` is tiny because non-NBA tall people massively outnumber NBA players!

### 14. Short Recap & Done Criterion
Conditioning shrinks your world to `B`. Never reverse the bar direction—now let's trace Bayes on `10,000` patients by hand.  
**Done when:** Students articulate why `P(Over 6'4" | NBA)` and `P(NBA | Over 6'4")` point in opposite directions.

---

## Beat 3.2 — Bayes' Theorem in Plain English, Base Rates & The Medical Test

### 1. Beat Number and Title
Beat 3.2 — Bayes' Theorem in Plain English, Base Rates & The Medical Test (`~15 min`, `run: agent`)

### 2. Slide & PDF Cue
- **Slides 14–15** (`ML_Fundamentals.pdf` **pp. 28–33** Bayes' Theorem Derivation & Medical Test `P(A)=0.01, P(B|A)=0.95, P(B)=0.05 -> 0.1900` — note p. 32 slide typo `0.5` -> `0.05`; **pp. 296–297** Rare Disease `10,000` Confusion Matrix + `NEW slide`: Exact & Fractional Natural-Frequency Breakdown).

### 2. Learning Objective
Calculate and explain **Bayes' Theorem** via a worked `10,000`-person **medical-test example (`1%` base rate -> `19.00%`)** rather than reciting a dry formula (**Outcome 2**).

### 3. Instructor Opening Statement
> "Put formulas aside and draw `10,000` clinic visitors on scratch paper. Only **1% (`100`)** have the rare illness; **`9,900`** are healthy. Test sensitivity is **`95%`** and **`5%` (`500`)** of everyone overall tests positive. If you just tested positive, what % of positives are actually sick?"

### 4. Technical Definition
$$P(A \mid B) = \frac{P(B \mid A) \cdot P(A)}{P(B)} \quad \Longleftrightarrow \quad P(\text{Event} \mid \text{Signal}) = \frac{\text{True Positives}}{\text{True Positives} + \text{False Positives}}$$

### 5. Simple Explanation
1. **Base Rate (Prior):** `100` sick vs. `9,900` healthy out of `10,000`.
2. **Apply test accuracy:** `95% × 100 = 95` True Positives; total positives `5% × 10,000 = 500`, leaving `500 - 95 = 405` False Positives among healthy visitors (`~4.09%` of `9,900`).
3. **Update belief:** `95 / 500 = 0.1900 = 19.00%`!

### 6. Real-World Example — Medical Test False Alarms (4-Part Breakdown)
- **Real-world problem:** Patient tests positive on a 95%-sensitive rare-disease test and panics.
- **Statistical / probability concept:** Bayes' Theorem & **Base-Rate Neglect**.
- **How the concept helps:** Natural counting shows the `9,900` healthy majority creates `~405` false positives dwarfing the `95` true positives (`19%` posterior).
- **What happens if misunderstood:** Unnecessary invasive procedures or panic over initial screens before confirmation testing.

### 7. AI/ML Engineering Relevance
Directly satisfies **Outcome 2**. In rare-event ML tasks, `95%` Recall still yields low Precision whenever negative instances outnumber positives `99-to-1`.

### 8. Instructor Talking Points
Wait until students call out `95`, `405`, and `19%` on paper, **then** run `demo_03_bayes_calculator.py` to match their math and compare against Beat 0.2's whiteboard guess (`95%`)!

### 9. Practical Demonstration & 5-Minute Hand-Calculation Exercise (`run: agent`)
**Student Hand Calculation (5 minutes BEFORE running the code):**
Have students fill in a 4-box scratchpad out of **`10,000` cases**:
- Sick (`1%`): `_____` -> True Positives (`95%` of sick): `_____`
- Healthy (`99%`): `_____` -> False Positives (`~4.09%` of healthy, giving `500` total alerts): `_____`
- Posterior (`TP / (TP + FP)`): `_____ / _____ = _____ %`

Then verify their paper calculation live, AND demonstrate how `demo_03_bayes_calculator.py` handles rare fractional priors cleanly without rounding loss (`0.00125` scales `10,000 -> 100,000` cases so `125` cases stay whole and natural frequencies match exact `posterior`):
```bash
python3 demos/demo_03_bayes_calculator.py --scenario medical
python3 demos/demo_03_bayes_calculator.py --scenario pdf
python3 demos/demo_03_bayes_calculator.py --prior 0.00125 --sensitivity 0.95 --fpr 0.05
```

### 10. Expected Output
```text
=== Demo 2: Step-by-Step Bayes Calculator — Medical Screening Test (Rare Disease) ===
Question: Given 'Tests Positive', what is the true chance of 'Has Disease'?

Step 1 — Starting Odds (Prior / Base Rate):
  Out of 10,000 cases, only 1.00% (100) are 'Has Disease'.
  The remaining 99.00% (9,900) are NOT 'Has Disease'.

Step 2 — Apply Test / Model Accuracy to Both Groups:
  True Positives  (caught real cases) :    95.00  (95.00% of 100)
  False Positives (false alarms)      :   404.91  (4.09% of 9,900)
  Total Positive Signals              :   499.91  (P(Signal) = 0.049991)

Step 3 — Update Your Belief (Bayes' Theorem):
  P(Event | Signal) = True Positives / Total Positive Signals
                    = 95.00 / 499.91
                    = 0.1900  (19.0034%)
```
*(Note for instructor: On `--prior 0.00125`, naive `round(10_000 * 0.00125)` would round `12.5 -> 12` and diverge from Bayes' formula. Instead, `demo_03_bayes_calculator.py` scales population dynamically to `100,000` (`125` real cases) and multiplies exact proportions so `118.75 / 5112.50 = 0.0232 (2.3227%)` matches exact `posterior`.)*

### 11. Common Misconceptions
- *"19% means the screening test was useless."* -> No! Odds jumped **19-fold** (`1% -> 19%`), signaling clearly: *"run a confirmatory test."*

### 12. Questions to Ask Students
1. What happens if we test patients arriving with symptoms (`--prior 0.30`) instead of random healthy crowds?

### 13. Expected Answers
*[Instructor Only — withhold while screen-sharing]*
1. Posterior skyrockets past `90%` (`~90.87%`) because the starting base rate changed dramatically (`python3 demos/demo_03_bayes_calculator.py --prior 0.30 --sensitivity 0.95 --fpr 0.0409`).

### 14. Short Recap & Done Criterion
Base rates anchor reality; counting out of `10,000` reveals false alarms immediately. Now apply the exact lesson to fintech ML fraud alerts!  
**Done when:** Every student calculates `95 / 500 ≈ 19%` on paper before seeing the demo and explains why fractional priors scale population cleanly rather than rounding whole-person counts blindly.

---

## Beat 3.3 — Real-World ML Scenario: Fraud Screening & Base Rates

### 1. Beat Number and Title
Beat 3.3 — Real-World ML Scenario: Fraud Screening & Base Rates (`~10 min`, `run: agent`)

### 2. Slide & PDF Cue
- **Slides 16–17** (`ML_Fundamentals.pdf` **p. 296** Imbalanced Rare Screening Confusion Matrix + `NEW slide`: Fintech Fraud Alert `0.2%` -> `8.27%` Risk-Tiered Action).

### 2. Learning Objective
Analyze an imbalanced AI **fraud-screening pipeline (`0.2%` fraud rate)** using Bayes to explain why base rates govern what production alerts mean.

### 3. Instructor Opening Statement
> "Your bank fraud model catches 90% of criminals and misflags only 2% of good cards. If it flags a customer at the airport gate, should you freeze their card permanently?"

### 4. Technical Definition
Under extreme class imbalance ($P(\text{Fraud}) \ll 1\%$), Precision ($P(\text{Fraud} \mid \text{Alert})$) is dominated by false alarms from the negative class.

### 5. Simple Explanation
In `10,000` swipes, only `20` are fraud (`0.2%`), while `9,980` are honest shoppers. Catching `18` frauds (`90%`) while falsely flagging `2%` of `9,980` honest swipes (`199.6`) produces `217.6` alerts—only **`8.27%`** are real fraud!

### 6. Real-World Example — Fraud Screening (4-Part Breakdown)
- **Real-world problem:** Fraud analysts drown in alerts and angry real customers get blocked despite `"90% recall / 2% false alarm rate"`.
- **Statistical / probability concept:** Bayes' Theorem & Base Rates (`P(Fraud) = 0.002`).
- **How the concept helps:** Shows an alert carries `8.27%` real fraud probability—right-sized for a lightweight `2FA SMS` step-up check, not an instant account freeze.
- **What happens if misunderstood:** Engineering auto-bans `~200` paying users to stop `18` fraudsters, tanking customer retention.

### 7. AI/ML Engineering Relevance
Directly explains **Precision/Recall tradeoffs**, **alert fatigue**, and **risk-tiered UX actions** across fraud, cybersecurity, and medical AI.

### 8. Instructor Talking Points
Have students predict the % out loud *before* executing `--scenario fraud`. Reconnect to weather sirens: crying wolf `7` times for every `1` real storm teaches everyone to mute alerts.

### 9. Practical Demonstration (`run: agent`)
```bash
python3 demos/demo_03_bayes_calculator.py --scenario fraud
```

### 10. Expected Output
```text
=== Demo 2: Step-by-Step Bayes Calculator — ML Fraud Screening (Imbalanced Transactions) ===
Question: Given 'Fraud Alert Triggered', what is the true chance of 'Actual Fraud'?

Step 1 — Starting Odds (Prior / Base Rate):
  Out of 10,000 cases, only 0.20% (20) are 'Actual Fraud'.
  The remaining 99.80% (9,980) are NOT 'Actual Fraud'.

Step 2 — Apply Test / Model Accuracy to Both Groups:
  True Positives  (caught real cases) :    18.00  (90.00% of 20)
  False Positives (false alarms)      :   199.60  (2.00% of 9,980)
  Total Positive Signals              :   217.60  (P(Signal) = 0.021760)

Step 3 — Update Your Belief (Bayes' Theorem):
  P(Event | Signal) = True Positives / Total Positive Signals
                    = 18.00 / 217.60
                    = 0.0827  (8.2721%)
```

### 11. Common Misconceptions
- *"98% accuracy means the fraud detector is awesome!"* -> Always saying `"NOT FRAUD"` scores `99.8%` accuracy at `0.2%` prevalence while catching zero fraud!

### 12. Questions to Ask Students
1. With `8.27%` posterior probability per alert, what product action matches the odds instead of an auto-ban?

### 13. Expected Answers
*[Instructor Only — withhold while screen-sharing]*
1. Step-up SMS/app biometric confirmation (low friction for the ~92% honest customers, effective friction for fraud), reserving hard blocks for stacked high-risk evidence.

### 14. Short Recap & Done Criterion
Base rates decide what every positive alert actually means. Next, back to our weather forecaster: what if our thermometers only sit on sunny rooftops? -> **Topic 4**.  
**Done when:** Students contrast the `19%` medical alert and `8.27%` fraud alert and propose an appropriate low-friction step-up UX check instead of an instant freeze.

---

## Module Closing — Exercise, Done-Check & Clean-Up

### Exercise
After class, students implement `bayes_posterior_out_of_10k` in `# TODO` starter lab [exercise_02_spread_and_bayes.py](../../exercises/exercise_02_spread_and_bayes.py) (`python3 exercises/exercise_02_spread_and_bayes.py`). *(Instructor reference: `course/solutions/solution_02_spread_and_bayes.py` — do not display while screen-sharing.)*

### Done-check
Record `yes` / `partial` / `no` in `.class/progress.md` for Beats `3.1`–`3.3` (Outcome 2: worked natural-frequency Bayes explanation). Compare today's `19%` / `8.27%` result against the whiteboard guess from Beat 0.2!

### Clean-up
Erase sensitive calculation hints if quizzing later; move to Topic 4 (`demos/demo_04_sampling_bias.py`).

