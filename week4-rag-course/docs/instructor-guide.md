# Week 4 Instructor Guide

**Agentic AI Engineering • Week 4 • Monday–Friday**
AM Production AI Engineering Clinics + PM RAG Project Delivery.

## 1. How to run Week 4
Week 4 is **Project Week 1**: candidates build a production-shaped RAG system in the afternoon (**PM Project Labs**) while morning clinics (**AM Clinics**) teach the production engineering needed to make that same system reliable.
- **Schedule:** Monday–Friday. Classes are structured with **2-hour** core facilitation timings and scale cleanly to **~3-hour blocks** if Whitebox runs a longer cohort slot. Friday PM concludes with an **extended exit-gate session** (`Demo Session — Week 4 Exit Gate`).
- **Fixed Instructor Day Order (every AM Clinic day in `course/modules/01–05`):**
  1. Topics list
  2. Intro – Topics – Conclusion with expected coverage
  3. What the candidate must know
  4. Slides or the generation prompt
  5. The four prompts (`5A` material, `5B` explanation guide, `5C` local setup, `5D` demos)
  6. Real scenarios
  7. Oral exit check with answers
  8. The Tutor prompt to assign
- **Story pattern:** Every class follows: *tell them what you will tell them; teach; tell them what you told them*. Use one named story anchor per day.
- **Suggested AM timing (2 hours):**
  - `0:00–0:10` Intro (story anchor, destination, finished output/demo first)
  - `0:10–0:35` Teach + Demo 1 (demo first, concept second; ask for predictions before running)
  - `0:35–0:40` Break (keep demo state available; note open questions)
  - `0:40–1:05` Teach + Demo 2 (track-specific example; surface and correct misconceptions)
  - `1:05–1:40` Demo 3 + exercise (change one variable live; ask candidates to predict cause and effect)
  - `1:40–1:50` Project mapping (each team names one design decision, one risk, and the evidence they will create in PM)
  - `1:50–2:00` Conclusion (retell anchor, three things that must survive the night, oral exit check, plant tomorrow's hook)
  *(Middle-block timings are facilitation guidance, not new program requirements.)*
- **Suggested PM timing (2 hours):**
  - `0:00–0:15` Connect AM clinic to milestone; state goal and show expected evidence
  - `0:15–0:35` Candidate plan review; challenge the weakest assumption and ask how completion will be proved
  - `0:35–1:35` Candidate build time; inspect work, ask questions, record blockers (do not write candidate code)
  - `1:35–1:55` Instructor checkpoint; require live demonstration and inspect artefacts; record only what was demonstrated
  - `1:55–2:00` Candidate updates Candidate State and sends Daily Project Report
- **Coaching boundary:** Agents coach; they do not produce candidate submissions. Coding tasks run locally; do not rely on a candidate-facing CoderPad entry point.
- **No invented pass percentages:** Each checkpoint is a demonstrable outcome supported by evidence.
- **Weekend:** No class, demo, or gate. Instructor reviews Daily Reports / Weekly Rollups and sends follow-up notes only.

## 2. Track alignment and source discipline
Keep one domain track consistent all week: **EV**, **Recruiting**, **Healthcare**, or **Enterprise Knowledge** (healthcare claims and prior authorization).
- **EV, Recruiting, Healthcare:** Use the selected track's Week 4 RAG study guide for domain-specific documents, entities, questions, and expected behaviour (safe starter corpora are in `data/tracks/`).
- **Enterprise Knowledge:** This track is a **milestone skeleton pending full study-guide details; do not invent missing requirements**. Use its stated knowledge representation plan, source inventory, working knowledge store, retrieval demonstration, and Friday platform/workflow demo.

## 3. Daily preparation checklist
- [ ] Confirm candidate repo and selected track.
- [ ] Prepare safe sample documents, known-answer questions, and expected passages (`data/tracks/`).
- [ ] Verify runtime, dependencies, and environment variables (`scripts/setup.sh` or `scripts/setup.ps1`); never expose raw secrets.
- [ ] Verify known-good fallback for live demos (`scripts/run_all_demos.py`).
- [ ] Prepare [Instructor Observation Record](templates/instructor-observation-record.md) and [Daily Project Report](templates/daily-project-report.md).

## 4. Checkpoints & Exit Gate at a glance
| Day | PM Milestone | What instructor inspects |
|---|---|---|
| Mon | Milestone 1 — Ingestion and Index | Index + three live retrievals per team; candidate defends chunking strategy |
| Tue | Milestone 2 — Retrieval Quality | Before/after retrieval measurements; unmeasured tuning does not satisfy checkpoint |
| Wed | Milestone 3 — Grounded Generation | Three hostile questions per team; system must stay grounded or abstain |
| Thu | Milestone 4 — Service, Observability, Scale | Bad answer selected at random; team explains it from the trace live |
| Fri | Milestone 5 — Evaluation & Deployment | Signed evaluation record, live timed rollback, and 5-minute demo run-through |
| Fri PM | **Week 4 Exit Gate** | 6-item exit-gate checklist + 5-minute system story + Q&A on design choices and evidence |
