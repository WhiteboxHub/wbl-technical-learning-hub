# Instructor Steps: How to Start and Teach the Class

Course: **Statistics & Probability for ML (AI Engineering)**, taught with an AI co-pilot (or standalone from the Markdown scripts) and runnable Python terminal demonstrations.  
Story anchor: **"The weather forecaster who is never certain, only honest about the odds."**  
Total session time: **~3 hours** (15 min Intro + ~2.5 hours Main Session with a 10-min break + 15 min Conclusion).

More detail: [docs/instructor-guide.md](docs/instructor-guide.md) and [docs/class-day-quickstart.md](docs/class-day-quickstart.md).

---

## Before Class

1. **Open the right folder.** Open `wbl-technical-learning-hub/statistics-probability-course/` in your AI tool and start a **new session** (Claude Code loads `.claude/skills/` at session start; other tools read `AGENTS.md`).
2. **Verify Python 3.10+** (`python3 --version`). No third-party packages are required; `matplotlib` is optional for GUI popups in Demo 1 (SVG plots are always saved under `demos/output/`).
3. **Open your slides:** [course/slides/statistics-probability-slides.md](course/slides/statistics-probability-slides.md) alongside `Essential Math for ML` (`ML_Fundamentals.pdf`) page mappings and `NEW slide` cues noted in each module.

---

## Starting the Class

1. Say **"set up the class"** (or run `bash scripts/setup.sh --instructor`). It verifies Python 3.10+, checks all modules, demos, SVGs, reference solutions (`course/solutions/`), initializes `.class/progress.md` ONLY, and runs `scripts/smoke.sh --instructor` + `unittest`.
2. Say **"teach session"** (to run Intro -> Topics 1–5 -> Conclusion) or **"teach topic N"** (e.g., `teach topic 3` for Bayes).
3. The agent checks `.class/progress.md` and offers to **resume**, **restart** (`bash scripts/setup.sh --reset --instructor`), or **jump** if you paused mid-session.
4. It asks **"Is your screen shared with students?"** If yes, `Expected answers` and `course/solutions/` stay hidden until you type `answer`.

---

## Start & Verification Commands by Topic

| Phase / Topic | Module Script | Run Demo Directly |
|---|---|---|
| Intro (15 min) | `course/modules/00-session-intro.md` | Preview `python3 demos/demo_01_distribution_plotter.py --brief` |
| Topic 1: Distributions | `course/modules/01-distributions-and-shapes.md` | `python3 demos/demo_01_distribution_plotter.py` |
| Topic 2: Mean, Variance, Spread | `course/modules/02-mean-variance-and-spread.md` | `python3 demos/demo_02_mean_variance_spread.py` |
| Topic 3: Probability & Bayes | `course/modules/03-probability-conditional-bayes.md` | `python3 demos/demo_03_bayes_calculator.py` |
| Topic 4: Sampling & Bias | `course/modules/04-sampling-bias-and-confidence.md` | `python3 demos/demo_04_sampling_bias.py` |
| Topic 5: Signal vs Noise | `course/modules/05-hypothesis-signal-vs-noise.md` | `python3 demos/demo_05_signal_vs_noise.py` |
| Conclusion (15 min) | `course/modules/06-session-conclusion.md` | Oral exit check + student retelling |

To verify a single topic before class: `bash scripts/setup.sh --instructor --topic 3`.  
To reset `.class/progress.md` cleanly for a new cohort (requires target + confirmation): `bash scripts/setup.sh --reset --instructor`.

---

## During Class (Co-Pilot Controls)

The agent delivers **one beat at a time**: slide cue -> opening statement & story anchor -> demo first (`run: agent` or `run: instructor`) -> simple explanation & ML relevance -> questions (answers held).

| You say | What happens |
|---|---|
| `next` / `back` | Move to the next or previous beat |
| `repeat` | Re-run the current demonstration |
| `skip` | Skip this beat and log it in `.class/progress.md` |
| `answer` | Reveal the expected answer(s) to the question(s) just asked |
| `more` | Ask an extra question or show an additional real-world example |
| `status` | Show completed beats and elapsed session pacing |
| `take over` | You run the demo yourself; the agent waits |
| `jump 3.2` | Jump directly to a specific beat |
| `end` | Wrap up the current topic or conclude the session |

---

## After Class

1. Run `end` (or open `.class/progress.md`) to log completed beats and topics flagged during the Exit Check for tomorrow's 5-minute warm-up.
2. Direct students to [docs/student-guide.md](docs/student-guide.md) and [exercises/README.md](exercises/README.md).

