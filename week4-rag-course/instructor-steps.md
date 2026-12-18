# Instructor steps: how to start and run Week 4

Course: **Agentic AI Engineering — Week 4 (Monday–Friday)**, combining **AM Production AI Engineering Clinics** and **PM RAG Project Delivery** on one consistent track (**EV**, **Recruiting**, **Healthcare**, or **Enterprise Knowledge**).

Project folder: `week4-rag-course/` (inside `wbl-technical-learning-hub/`). More detail: [Instructor Guide](docs/instructor-guide.md) and [Class-day quick start](docs/class-day-quickstart.md).

## Before class

1. **Open the right folder.** Open `wbl-technical-learning-hub/week4-rag-course` in your AI coding workspace and start a **new session** so `.claude/skills/` load at session start.
2. **Verify local setup.** Run `./scripts/setup.sh` (macOS/Linux/Git Bash) or `.\scripts\setup.ps1` (Windows PowerShell) — or say **"set up the week 4 class"**.
3. **Confirm track alignment.** Check each team's selected track (`ev`, `recruiting`, `healthcare`, or `enterprise_knowledge`) and verify safe sample docs and expected passages are ready.
4. **Have a known-good fallback.** Keep `scripts/run_all_demos.py` verified so every AM demo runs in under two minutes with zero external API key dependencies.
5. **Prepare templates.** Copy [Daily Project Report](docs/templates/daily-project-report.md) and [Instructor Observation Record](docs/templates/instructor-observation-record.md) for checkpoints.

## Starting a session

1. Say **"set up the week 4 class"** (`setup-week4-class` skill). It checks Python/uv, runs `pytest`, and confirms **READY**.
2. Say **"teach week 4 monday"** (or `tuesday`, `wednesday`, `thursday`, `friday`, `exit gate` via `teach-week4-class`).
3. Tell the agent whether you are running the **AM Clinic** or **PM Project Lab**, and whether your screen is shared with candidates (so oral exit-check answers stay hidden until you ask for them).

## Daily schedule & demo commands

| Day | AM Clinic (2h) | PM Project Lab (2h) | AM Runnable Demos (`uv run python ...`) |
|---|---|---|---|
| **Mon** | AI Architecture for the Project | Milestone 1 — Ingestion and Index | `mon_demo1_architecture_walkthrough.py`, `mon_demo2_empty_retrieval_failure.py`, `mon_demo3_blueprint_review.py` |
| **Tue** | Security, PII and Guardrails | Milestone 2 — Retrieval Quality | `tue_demo1_prompt_injection.py`, `tue_demo2_pii_redaction.py`, `tue_demo3_tenant_isolation.py` |
| **Wed** | Observability + Tracing | Milestone 3 — Grounded Generation | `wed_demo1_end_to_end_tracing.py`, `wed_demo2_trace_failure_diagnosis.py`, `wed_demo3_cost_latency_report.py` |
| **Thu** | Scalability + Cost | Milestone 4 — Service, Observability, Scale | `thu_demo1_bottleneck_evidence.py`, `thu_demo2_cost_lever_cache_tier.py`, `thu_demo3_capacity_honesty.py` |
| **Fri** | End-to-End Deployment | Milestone 5 — Evaluation & Deployment + **Exit Gate** | `fri_demo1_deploy_clean_env.py`, `fri_demo2_eval_gate.py`, `fri_demo3_rollback.py` |

Add `--variation` to any demo for the deliberate live variation showing cause and effect!

## During class (instructor controls)

| You say | What happens |
|---|---|
| `next` / `back` | Move between beats or facilitation stages |
| `demo` / `variation` | Run the baseline demo, then re-run with `--variation` |
| `answer` | Reveal the oral exit-check answer |
| `skip` / `status` | Skip a beat (logged) or check progress & timing |
| `pm lab` | Switch to the day's PM Milestone briefing, checkpoint rubric, and agent prompt handoffs |
| `end` | Run the oral exit check, assign the Tutor Agent prompt, and log notes to `.class/progress.md` |

## Candidate evening rhythm (125 min)

Candidates work locally (no candidate-facing CoderPad entry point) and update **one Candidate State file** (`.candidate-state.md`) after every session:
1. **Tutor Agent (30 min)** — `tutor-week4`: teach back the AM clinic using the day's story anchor; ends with 2 weakest points.
2. **Practice Agent (45 min)** — `practice-week4`: one-at-a-time hands-on tasks with evidence check.
3. **Coding Agent (30 min)** — `coding-week4`: review candidate's own code (`question -> hint -> outline -> code`).
4. **Quiz & Assessment Agent (15 min)** — `quiz-week4`: closed-book client-review quiz; closes with Daily Project Report.
5. **Daily Project Report (5 min)** — send tonight.

## Weekend

No classes, demos, or gates on Saturday or Sunday. Review Daily Reports and Friday Weekly Rollups and send follow-up notes.
