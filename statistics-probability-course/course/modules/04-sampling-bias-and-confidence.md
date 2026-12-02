# Module 04 — Topic 4: Sampling, Bias, and Confidence

**Timing:** `2:00 – 2:30` (30 minutes: Beat 4.1 `10m`, Beat 4.2 `10m`, Beat 4.3 `10m`)  
**Slides:** Slides 18–21 in [statistics-probability-slides.md](../slides/statistics-probability-slides.md) | `Essential Math for ML` (`ML_Fundamentals.pdf`): **p. 40, pp. 46–53** (+ `NEW slide` tags on Slides 18–21)  
**Primary Demo:** [demo_04_sampling_bias.py](../../demos/demo_04_sampling_bias.py)

> **Story Transition (Topic 3 -> Topic 4):** Our weather forecaster now knows Bayes—except every weather thermometer they bought sits on a sunny concrete rooftop, never in shaded valleys! Fancy math can't rescue a biased thermometer. Let's see how polling only the front row—or training a churn model predominantly on one region—tricks everyone.

---

## Beat 4.1 — Population, Sample, Random Sampling & The Front-Row Poll

### 1. Beat Number and Title
Beat 4.1 — Population, Sample, Random Sampling & The Front-Row Poll (`~10 min`, `run: agent`)

### 2. Slide & PDF Cue
- **Slide 18** (`ML_Fundamentals.pdf` **p. 46** Population vs. Sample fish diagram, **pp. 47–53** Random, Systematic, Stratified & Convenience Sampling + `NEW slide`: Classroom Front Row vs. Whole Room SVG).

### 2. Learning Objective
Contrast **population**, **random sample**, and **convenience sampling bias** using the classroom front-row vs. whole-room simulation.

### 3. Instructor Opening Statement
> "Suppose I ask only the 20 students in Row 1 whether everyone mastered today's lesson—and skip Rows 2 through 6. Does talking to `20` people tell me about the whole classroom?"

### 4. Technical Definition
- **Population:** Complete set of individuals or records you want to understand or predict for.
- **Sample:** Subset drawn from that population.
- **Random Sampling:** Giving every population member an equal, fair chance of selection.
- **Sampling Bias:** Systematic distortion created when your collection method favors certain sub-groups over others.

### 5. Simple Explanation
Tasting soup: stir the whole pot first (**random sample**) vs. skimming foam off the top (**biased front-row sample**). Same spoon size (`n = 20`), totally opposite answers (`100% Ready` vs. `31.7%` actual!).

### 6. Real-World Example
In our 120-student simulation across 6 rows (`demo_04_sampling_bias.py`), Row 1 looks `100.0% Ready` (`87.1%` score), while the whole room is `31.7% Ready` (`69.3%`). A random sample of `n=20` across all rows lands near truth (`45.0% Ready`, `75.0%` score).

### 7. AI/ML Engineering Relevance
Training data is always a **sample** of future production users. If logging pipelines miss offline users, mobile variants, or newer cohorts, your validation dashboard lies before launch.

### 8. Instructor Talking Points
Run `python3 demos/demo_04_sampling_bias.py` first, then open `demos/output/sampling_bias_comparison.svg`. Point out both samples had exact equal size (`n=20`).

### 9. Practical Demonstration (`run: agent`)
```bash
python3 demos/demo_04_sampling_bias.py
```

### 10. Expected Output
```text
=== Demo 3: Sampling Bias (Classroom Poll) ===
Question: Did the class master today's statistics lesson?

  True Whole Classroom (Rows 1-6)  | n=120 | Mean Score= 69.3% | Ready= 31.7%
  Biased Sample (Front Row Only)   | n= 20 | Mean Score= 87.1% | Ready=100.0%
  Random Sample (Whole Room)       | n= 20 | Mean Score= 75.0% | Ready= 45.0%

  Front-row bias error : +17.8 percentage points (misleads the instructor!)
  Random sample error  : +5.7 percentage points (representative of the room)

[Saved visual SVG plot] .../demos/output/sampling_bias_comparison.svg

=== ML Scenario: Churn Model Regional Sampling Bias ===
  True National Population (50% Urban / 50% Rural): 15.0% churn
  Biased Training Sample   (90% Urban / 10% Rural): 7.0% churn  <-- UNDERESTIMATES RISK!
  Random Balanced Sample   (n=200)                : 13.5% churn  <-- ACCURATE!
  Result: The biased churn model predicts 'almost nobody churns' and fails badly in rural regions.
```

### 11. Common Misconceptions
- *"Collecting 10,000 more front-row responses fixes the bias."* -> Wrong! Larger biased samples just become noisily overconfident around the wrong answer.

### 12. Questions to Ask Students
1. Both samples asked `20` people. Why was one off by `+17.8` points (`100% Ready`) while the random poll stayed close?

### 13. Expected Answers
*[Instructor Only — withhold while screen-sharing]*
1. Because random sampling gave Rows 2–6 a fair shot at being heard, whereas Row 1 systematically excluded struggling back rows.

### 14. Short Recap & Done Criterion
Randomness builds fairness into small samples. Next: three specific ways samples lie and how regional bias broke a production churn model.  
**Done when:** Students explain why `n=20` from Row 1 scored `100% Ready` (`+17.8 pts` error) while `n=20` across the whole room tracked population truth cleanly.

---

## Beat 4.2 — Three Ways a Sample Can Mislead & The Regional Churn Failure

### 1. Beat Number and Title
Beat 4.2 — Three Ways a Sample Can Mislead & The Regional Churn Failure (`~10 min`, `run: instructor`)

### 2. Slide & PDF Cue
- **Slide 19** (`ML_Fundamentals.pdf` **p. 53** Non-Probability Convenience Pitfall + `NEW slide`: Three Ways a Sample Lies & Churn Regional Bias `90/10`).

### 2. Learning Objective
Name **three ways a sample can lie** (and how each is caught) and diagnose a regional **ML churn failure** (**Outcome 3**).

### 3. Instructor Opening Statement
> "Whenever someone presents a glowing chart, pause and run a 3-point lie-detector test on the data collection itself."

### 4. Technical Definition
Three canonical sample distortion patterns:
1. **Selection / Coverage Bias:** Certain sub-groups are absent or over-weighted.
2. **Survivorship Bias:** Only cases remaining visible / active are measured; silent dropouts disappear.
3. **Self-Selection / Non-Response Bias:** Voluntary participants differ sharply from silent majority behavior.

### 5. Simple Explanation
How to spot all **3 lies**:
1. **Coverage Lie:** Compare sample shares (`90% Urban`) against billing/population demographics (`50% Urban`).
2. **Survivorship Lie:** Check who uninstalled or dropped out *before* your survey ran.
3. **Loudest-Voice Lie:** Check response rates and compare voluntary ratings against passive product logs.

### 6. Real-World Example — Regional Churn Model Failure (4-Part Breakdown)
- **Real-world problem:** An ML churn model trained predominantly on urban users (`90% Urban / 10% Rural`) fails disastrously after launching in rural markets.
- **Statistical / probability concept:** **Sampling / Coverage Bias** (`7.0%` biased churn estimate vs. `15.0%` true national churn).
- **How the concept helps:** Auditing dataset regional shares against total customer demographics spots the `90/10` vs `50/50` mismatch before weeks of wasted tuning.
- **What happens if misunderstood:** Engineering tunes algorithms endlessly while predictions fail on half the country.

### 7. AI/ML Engineering Relevance
Directly satisfies **Outcome 3** (*Name three ways a sample can be misleading and explain how each is detected*).

### 8. Instructor Talking Points
Share **Slide 19** (`Coverage`, `Survivorship`, `Self-Selection`) and focus on the churn scenario printed by `--scenario churn`.

### 9. Practical Demonstration & 3-Minute Student Lie-Detector Activity (`run: instructor`)
After displaying Slide 19, read 3 quick cases aloud and give groups **3 minutes** to classify each lie (*Selection/Coverage*, *Survivorship*, or *Self-Selection*) and name the catch check:
1. Survey sent only to Week-8 active students (`"96% love the pace!"`).
2. Model trained `90% Urban / 10% Rural` deployed nationwide (`50/50`).
3. Optional 1-click website review widget (`92%` 1-star or 5-star).

Then inspect the churn breakdown live:
```bash
python3 demos/demo_04_sampling_bias.py --scenario churn
```

### 10. Expected Output
```text
=== ML Scenario: Churn Model Regional Sampling Bias ===
  True National Population (50% Urban / 50% Rural): 15.0% churn
  Biased Training Sample   (90% Urban / 10% Rural): 7.0% churn  <-- UNDERESTIMATES RISK!
  Random Balanced Sample   (n=200)                : 13.5% churn  <-- ACCURATE!
  Result: The biased churn model predicts 'almost nobody churns' and fails badly in rural regions.
```

### 11. Common Misconceptions
- *"High validation score proves no bias!"* -> Not if validation came from the same `90% Urban` biased table.

### 12. Questions to Ask Students
1. An app surveys only Week-8 active students (`"96% love the pace!"`). Which lie is this, and how do you catch it?

### 13. Expected Answers
*[Instructor Only — withhold while screen-sharing]*
1. **Survivorship bias.** Catch it by checking Week 1 enrollment counts and analyzing why early dropouts left.

### 14. Short Recap & Done Criterion
Always check who didn't show up in your sample. Next: knowing when you simply don't have enough data yet.  
**Done when:** Students name all 3 sampling lies (**Selection/Coverage**, **Survivorship**, **Self-Selection**) and match the check for each (**Outcome 3**).

---

## Beat 4.3 — Knowing When You Do Not Know Yet (Evidence Confidence)

### 1. Beat Number and Title
Beat 4.3 — Knowing When You Do Not Know Yet (Evidence Confidence) (`~10 min`, `run: instructor`)

### 2. Slide & PDF Cue
- **Slides 20–21** (`ML_Fundamentals.pdf` **p. 40** Inferential Statistics agenda placeholder without slide depth -> `NEW slide`: Bias vs. Volume & Saying `"We Do Not Know Yet"`).

### 2. Learning Objective
Explain why tiny samples create wide natural wiggle even when unbiased, building the confidence to say **"we do not know yet."**

### 3. Instructor Opening Statement
> "Sometimes the smartest sentence an AI engineer speaks all week is: **'Early numbers look interesting, but we do not have enough evidence yet.'**"

### 4. Technical Definition
**Sampling uncertainty** means estimates from small samples carry wide natural variability; confident conclusions require both fair representation and sufficient volume.

### 5. Simple Explanation
Flip a fair coin `3` times -> `H, H, H` happens easily by luck! Even in Demo 4's completely fair random sample (`n=20`), scores still bounced `+5.7` pts away from population truth (`75.0%` vs `69.3%`).

### 6. Real-World Example
With only `2` hours of spotty weather readings, an honest forecaster widens the rain range instead of promising fake precision.

### 7. AI/ML Engineering Relevance
Prevents engineering teams from reacting noisily to tiny canary logs (`n=8` errors) or low-volume user cohorts.

### 8. Instructor Talking Points
Draw the line clearly between **Bias** (*wrong thermometer location*) and **Insufficient Evidence** (*right location, too few readings*).

### 9. Practical Demonstration
Review the `+5.7` point random sample error already visible in Demo 4 output as the bridge into Demo 5.

### 10. Expected Output
```text
  True Whole Classroom (Rows 1-6)  | n=120 | Mean Score= 69.3% | Ready= 31.7%
  Random Sample (Whole Room)       | n= 20 | Mean Score= 75.0% | Ready= 45.0%
```

### 11. Common Misconceptions
- *"Saying 'I don't know yet' makes you look unprepared."* -> It prevents costly, embarrassing rollbacks.

### 12. Questions to Ask Students
1. You test a new button on `n=10` random users (`7` clicks vs `5` clicks on old). Should you email `"40% conversion win!"`?

### 13. Expected Answers
*[Instructor Only — withhold while screen-sharing]*
1. No—a 2-click gap out of 10 easily happens by coin-flip luck. Wait for more evidence!

### 14. Short Recap & Done Criterion
Fair sampling prevents systematic bias; volume shrinks random wiggle. Let's watch noise vs. signal live in **Topic 5**.  
**Done when:** Students explain why multiplying a biased sample (`10,000` front-row responses) still misleads, whereas tiny fair samples require saying `"we do not know yet"`.

---

## Module Closing — Exercise, Done-Check & Clean-Up

### Exercise
After class, students complete Part 1 (`check_sampling_representativeness`) in `# TODO` starter lab [exercise_03_sampling_and_signal.py](../../exercises/exercise_03_sampling_and_signal.py). *(Instructor reference: `course/solutions/solution_03_sampling_and_signal.py` — do not display while screen-sharing.)*

### Done-check
Log `yes` / `partial` / `no` in `.class/progress.md` for Beats `4.1`–`4.3` (Outcome 3: naming 3 ways a sample lies and detecting each).

### Clean-up
Confirm `demos/output/sampling_bias_comparison.svg` rendered cleanly and transition verbally back to the weather story (*two rainy Mondays -> Topic 5*).

