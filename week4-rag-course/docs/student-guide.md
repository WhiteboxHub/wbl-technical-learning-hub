# Week 4 Candidate (Student) Guide

**Agentic AI Engineering • Week 4 • Monday–Friday**
Build a working, evaluated, and deployed RAG system across **AM Clinics** (production AI engineering) and **PM Project Labs** (Milestones 1–5) on one domain track: **EV**, **Recruiting**, **Healthcare**, or **Enterprise Knowledge** (healthcare claims and prior authorization). See [../course/tracks/README.md](../course/tracks/README.md) for each track's Week 4 RAG study guide and Week 5 bridge.

## 1. Ground rules
- Keep the **same domain track and project repository** all week.
- **Work locally.** Every coding task must run on your machine.
- **Save evidence:** diagrams, source files, command output, test sets, measurements, traces, screenshots, and deployment/rollback proof.
- **Agents coach:** they do not write your assignment, code submission, or quiz answers.
- Update **one Candidate State file** (`.candidate-state.md`, copied from [candidate-state-template.md](templates/candidate-state-template.md)) after every agent session.
- **No invented pass percentages:** exit is based on what you can demonstrate and explain.

## 2. Get your laptop ready (before Monday)
1. See [Local Setup Guide](local-setup-guide.md) for Python 3.11+ / `uv` setup on Windows, macOS, and Linux.
2. Open `week4-rag-course` in a new session and say **"set up my week 4 environment"**, or run:
   - macOS / Linux / Git Bash: `./scripts/setup.sh`
   - Windows PowerShell: `.\scripts\setup.ps1`
3. Explore the reference RAG Chatbot & start your mini-project workspace:
   - Browser Console + Live PDF Upload: `uv run uvicorn rag_app.main:app --port 8010` → open `http://localhost:8010/` (and `/docs` for Swagger)
   - Terminal Chatbot CLI: `uv run python scripts/chat.py --track recruiting`
   - Candidate Mini-Project Starter + Copy-Paste Agent Prompts: [candidate_workspace/README.md](../candidate_workspace/README.md) & [Recruiting Mini-Project Guide](mini-project-recruiting-chatbot.md)

## 3. Daily evening rhythm (125 min)
| Activity | Time | Your responsibility | Skill / Agent |
|---|---|---|---|
| **Tutor Agent** | 30 min | Retell the story and repair understanding gaps | `tutor-week4` |
| **Practice Agent** | 45 min | Complete hands-on tasks one at a time and submit evidence | `practice-week4` |
| **Coding Agent** | 30 min | Build/review your own code; ask for hints first | `coding-week4` |
| **Quiz Agent** | 15 min | Closed-book quiz; record weak areas | `quiz-week4` |
| **Daily Project Report** | 5 min | Send report to instructor tonight | [daily-project-report.md](templates/daily-project-report.md) |

**Nightly checklist:** Tutor done · Practice evidence saved · Code runs locally · Quiz completed · Candidate State updated · Daily Project Report sent.

## 4. Monday–Friday Milestones at a glance
| Day | AM Clinic | PM Milestone | Evidence to save |
|---|---|---|---|
| **Mon** | AI Architecture for the Project | **M1: Ingestion and Index** | End-to-end ingestion pipeline; chunking decision note (size, overlap, rationale); smoke-test retrieval log |
| **Tue** | Security, PII and Guardrails | **M2: Retrieval Quality** | Retrieval test set (questions + expected passages); before/after measurement note; top failure class + fix |
| **Wed** | Observability + Tracing | **M3: Grounded Generation** | Cited-answer path working; abstention on out-of-scope input; guardrail test log |
| **Thu** | Scalability + Cost | **M4: Service, Observability, Scale** | API serving full RAG path; trace of one diagnosed bad answer; cost/scale lever + measurement |
| **Fri** | End-to-End Deployment | **M5: Evaluation & Deployment** | Evaluation results record; deployed system with rollback demonstrated; 5-minute demo script |

## 5. Exact Agent Prompts (also wired into `.claude/skills/`)
Replace `<MILESTONE>` and `<GOAL>` from the day's module file (`course/modules/01–05`):
- **Tutor Agent:** `"Tutor Agent: Today we covered <TOPIC>. Teach it back using <STORY_ANCHOR>. Ask one question at a time and wait for my answer. If I am unclear, explain differently and ask me to try again. Do not complete my project task. End with my two weakest points and Updated Candidate State."`
- **Project Mentor Agent:** `"Project Mentor Agent: My milestone is <MILESTONE>. Goal: <GOAL>. Review my plan, challenge my weakest assumption and check deliverables. Coach me; do not build it for me."`
- **Practice Agent:** `"Practice Agent: Turn <MILESTONE> into one-at-a-time hands-on tasks. Tell me what to do, what done looks like and what evidence to show. Check evidence before the next task."`
- **Coding Agent:** `"Coding Agent: Review my own code for <MILESTONE>. Check runtime, correctness and edge cases, readability and production shape. Use question -> hint -> outline -> code. I must explain every line."`
- **Quiz & Assessment Agent:** `"Quiz Agent: Quiz me one question at a time as in a client review on <MILESTONE>. Do not reveal answers until the end. Identify weak areas, update Candidate State and prepare my Daily Project Report."`

## 6. Friday PM Extended Demo — Week 4 Exit Gate
Demonstrate a working deployed RAG system on your chosen track in **five minutes**, then answer questions about design choices and evidence:
1. Walk through architecture and failure flow.
2. Show retrieval measurements before and after tuning.
3. Demonstrate a cited answer and abstention when evidence is missing.
4. Diagnose one bad answer using its trace.
5. Demonstrate deployment and rollback.
6. State cost per request and your first bottleneck.

Send your [Friday Weekly Rollup](templates/friday-weekly-rollup.md) after the extended demo. **Weekend:** no classes, demos, or gates; optional catch-up with Tutor/Practice/Quiz agents.
