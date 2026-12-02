# Statistics & Probability for ML (AI Engineering) — Course Repo

Story anchor throughout the session:
**"The weather forecaster who is never certain, only honest about the odds."**

A ~3-hour, instructor-oriented teaching module inside `wbl-technical-learning-hub` designed for teaching AI Engineering students how to reason with data shapes, spread, Bayes, sampling bias, and signal vs. noise—**demo-first, concept-second**.

Works out of the box with **Python 3.10+ (standard library only)** and is compatible with **Claude Code, Antigravity, ChatGPT, Codex**, or standalone terminal teaching without any AI tool.

---

## Approved Course Topics

| Order | Module | Title | Timing | Primary Demo |
|---|---|---|---|---|
| Intro | [00-session-intro.md](course/modules/00-session-intro.md) | Act 1: Promise & Weather Anchor | ~15 min | Preview `demos/demo_01_distribution_plotter.py --brief` |
| Topic 1 | [01-distributions-and-shapes.md](course/modules/01-distributions-and-shapes.md) | Distributions and Their Shapes | ~30 min | `demos/demo_01_distribution_plotter.py` |
| Topic 2 | [02-mean-variance-and-spread.md](course/modules/02-mean-variance-and-spread.md) | Mean, Variance, and Spread | ~30 min | `demos/demo_02_mean_variance_spread.py` |
| *Break* | — | *10-minute class break* | ~10 min | — |
| Topic 3 | [03-probability-conditional-bayes.md](course/modules/03-probability-conditional-bayes.md) | Probability, Conditional Probability, and Bayes | ~35 min | `demos/demo_03_bayes_calculator.py` |
| Topic 4 | [04-sampling-bias-and-confidence.md](course/modules/04-sampling-bias-and-confidence.md) | Sampling, Bias, and Confidence | ~30 min | `demos/demo_04_sampling_bias.py` |
| Topic 5 | [05-hypothesis-signal-vs-noise.md](course/modules/05-hypothesis-signal-vs-noise.md) | Hypothesis Thinking – Signal vs Noise | ~15 min | `demos/demo_05_signal_vs_noise.py` |
| Outro | [06-session-conclusion.md](course/modules/06-session-conclusion.md) | Act 3: Retelling & Exit Check | ~15 min | Oral exit check + next-session hook |

---

## Guides (Instructor vs. Student)

### Instructor Mode (Scripts, Expected Answers, Slides, Progress Tracking)
- [Class-day quick start](docs/class-day-quickstart.md) — 5-minute instructor checklist
- [Instructor Steps](instructor-steps.md) — day-of commands for starting, teaching, and wrapping up
- [Instructor Guide](docs/instructor-guide.md) — full facilitation guide, scenarios, troubleshooting
- [Course Table of Contents](docs/course-toc.md) — syllabus, beat map, and timing
- [Teaching Slides](course/slides/statistics-probability-slides.md) — visual slides, plots, and exit checks

### Student Mode (Learning Notes, Exercises, Quizzes — No Answer Keys)
- [Student Guide](docs/student-guide.md) — laptop setup, learning outcomes, and study workflow
- [Student Learning Guide](students/learning-guide.md) — plain-English topic summaries and key takeaways
- [Scenarios & Cheat Sheet](students/scenarios-and-cheat-sheet.md) — 5 real-world ML scenarios and quick reference
- [Self-Check Quiz](students/self-check-quiz.md) — self-test questions for all 5 topics (no answer keys)
- [Student Practice Bank](students/practice-bank.md) — 5-question mixed recap bank & 4-step hint rubrics
- [Student Exercises](exercises/README.md) — hands-on `# TODO` Python labs (`python3 exercises/exercise_01_distributions.py`, etc.)

### Multi-AI Tool Support
- [AGENTS.md](AGENTS.md) — shared instructions for any AI assistant
- [AI Tool Compatibility Guide](docs/ai-tool-compatibility.md) — setup for Claude Code, Antigravity, ChatGPT, and Codex

---

## Quick Start

Requires **Python 3.10+** installed (no external pip installs required for core execution). Run inside `statistics-probability-course/`:

```bash
# Instructor workstation (initializes .class/progress.md, checks demos + solutions + unit tests)
bash scripts/setup.sh --instructor

# Student workstation (initializes .practice/progress.md only, verifies demos + starter TODO labs)
bash scripts/setup.sh --student
```

Verify a single topic (`1`–`5`):
```bash
bash scripts/setup.sh --instructor --topic 1
```

Reset progress safely (requires an explicit target and confirmation):
```bash
bash scripts/setup.sh --reset --instructor
bash scripts/setup.sh --reset --student
```

Run automated verification tests (Instructor Mode):
```bash
python3 -m unittest discover -s exercises/tests -v
```

