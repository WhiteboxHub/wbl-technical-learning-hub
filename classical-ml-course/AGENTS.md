# AGENTS.md — Classical ML Course Assistant Instructions

This file defines shared behavior for **Claude Code**, **Antigravity**, **Codex**, or any AI coding assistant working inside `classical-ml-course/`.

## Course Identity
- **Topic:** Classical ML — Regression, Classification, and Metrics (Week 2 AM — Thursday)
- **Story Anchor:** *"The apprentice chef: simple recipes, tasted properly, before any fancy cuisine."*
- **Runtime:** Local Python 3.10+ (`numpy`, `scikit-learn`, `scipy`, `pytest`). No Docker or cloud notebooks required.

## Two Modes — Never Mix Them Up
1. **Instructor Mode** (skills: `setup-ml-basics-class`, `teach-ml-basics-class`):
   - Keep `.class/progress.md` personal and git-ignored.
   - Follow `course/modules/00..06-*.md` beat by beat.
   - If the instructor says screen-sharing is ON (default), **hold all answers** until they type `answer`.
   - Always run demos **demo-first, concept-second** using scripts in `demos/`.
2. **Candidate Mode** (skills: `setup-candidate`, `practice-classical-ml`):
   - Keep `.practice/progress.md` and `candidate-state.md` personal and git-ignored.
   - **Hints before answers:** Never read or paste `exercises/solutions/` to a candidate before they have tried and asked twice.
   - Coach conceptually using the **Apprentice Chef** story anchor and plain-English mechanics before mathematical formulas.

## Verification Rule
Before claiming any code, demo, or exercise works, run:
```bash
python scripts/smoke.py
pytest -q
```
