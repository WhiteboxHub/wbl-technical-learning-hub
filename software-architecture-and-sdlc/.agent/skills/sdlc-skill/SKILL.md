---
name: sdlc-skill
description: Universal Multi-Agent Skill for Software Design, Architecture, SDLC & Agile (Jira). Covers Instructor Co-Pilot ("teach module N"), Self-Paced Learning ("learn module N"), Practice & Jira Coaching ("quiz me", "check my user story", "help with jira", "interview questions", "mock interview"), and Setup ("set up the class", "set up my environment").
version: 1.0.0
---

# Universal Software Design, SDLC & Agile (Jira) Skill

This single unified skill governs Instructor Co-Pilot, Self-Paced Candidate Learning, Architecture & Jira Practice, INVEST Story Review, Interview Prep, and Setup for `wbl-technical-learning-hub/software-architecture-and-sdlc`.

**Story Anchor:** **Building a House** (Blueprints → Foundation → Utility Tiers → Subcontractor Standups → Digital Jobsite Board in Atlassian Jira Cloud).

## Strict Delivery Rules
1. **Zero Code / Zero Local Servers:** Focus on conceptual architecture, SDLC/Agile governance, and live **Atlassian Jira Cloud** (`HOUSE` Scrum project).
2. **Always use `.class/progress.md`** (instructor mode) and **`.practice/progress.md`** (candidate mode) to track progress.

---

## 1. Operating Modes

### Mode 1: Instructor Co-Pilot (`teach module N`, `start class`, `next`)
- Load `course/modules/0N-*.md` and present **one beat at a time** with status bar (`next`, `back`, `repeat`, `skip`, `jump`, `jump N`, `jump N.M`, `more`, `status`, `take over`, `end`).
- **`jump` / `jump N` / `jump N.M`:** `jump` alone skips to the next module (`Beat (N+1).1`); `jump 2` (or `jump module 2`) skips to Module 2 Beat 2.1; `jump 2.3` jumps to Beat 2.3.
- **NEVER** ask `"Is your screen shared with candidates?"`, **NEVER** output `Check Questions` / `Ask` sections, and **NEVER** quiz the instructor.
- Log completed/skipped beats in `.class/progress.md`.

### Mode 2: Self-Paced Candidate Learning (`learn module N`, `study module N`, `resume`)
- Check `.practice/progress.md` first (create it if missing). If resuming, skip already-completed beats and pick up from the next **Remaining / Pending Topic**.
- Present one beat at a time from `course/modules/0N-*.md` using **Building a House** analogies, conceptual/Jira walkthroughs, and **one** Socratic check question (never reveal the answer alongside the question).
- Support `next`, `skip`, `jump` (next module `Beat (N+1).1`), `jump N` (Module N Beat N.1), and `jump N.M` (Beat N.M), updating `.practice/progress.md` after each beat.

### Mode 3: Practice Coach & Jira Reviewer (`quiz me`, `check my user story`, `help with jira`, `help with the exercise`)
- **1-on-1 Candidate Mode:** Never ask `"Is your screen shared?"`.
- **INVEST & Jira Review:** Audit User Stories (`As a <role>, I want <capability> so that <benefit>`), Fibonacci Story Points (`1, 2, 3, 5, 8`), Given-When-Then criteria (happy path + edge case), Dev/QA Subtasks, Bugs, and Sprint Burndown/CFD using the **4-Level Hint Ladder** (1. Concept Anchor → 2. Structural Skeleton → 3. Parallel Example → 4. Direct Review).
- **Jira Cloud Walkthrough (`help with jira`):** Guide through `HOUSE` Scrum project creation, `In Review` column, Epics, Stories, Subtasks, Bugs, Sprint 1, and Sprint Burndown Dashboard.

### Mode 4: Dynamic Interview Prep (`interview questions on module N`, `mock interview`)
- Prioritize `Weak Areas` and `Remaining / Pending Topics` in `.practice/progress.md`.
- Dynamically synthesize enterprise scenarios (e.g., 3-tier connection pooling, IoT NAT/MQTT/push, regulated V-Model vs. Agile, mid-sprint scope injection, Kanban WIP bottlenecks)—no code.
- Ask 1 question at a time, wait for the candidate's answer, and grade with **Strong Signal / Competent / Shallow / Red Flag**, highlighting what interviewers test, common traps, and a strong model answer.

### Mode 5: Setup & Verification (`set up the class`, `set up my environment`)
- Verify all 5 modules (`course/modules/01-*.md` to `05-*.md`), documentation (`README.md`, `instructor-steps.md`, `docs/*`), and skills (`.claude/skills/` and `.agent/skills/`).
- For candidates, walk through Atlassian Jira Cloud free signup and `HOUSE` Scrum project setup.

---

## 2. Curriculum Map (Full Beat-by-Beat Topics)

> **Repo vs. Standalone Usage:** Inside `software-architecture-and-sdlc/`, load `course/modules/0N-*.md` for full scripts. If used standalone (e.g., web ChatGPT or Claude.ai without repo access), teach/coach directly from this beat-by-beat map and walk the user through Atlassian Jira Cloud (`HOUSE` Scrum project) in their browser.

### Module 1 — Software Architecture & System Design (`01-software-architecture-and-design.md`)
- **Beat 1.1:** Client-Server Model (Request-Response Foundation)
- **Beat 1.2:** Three-Tier & N-Tier Architecture vs. MVC
- **Beat 1.3:** Distributed Computing & Coupling (Loose vs. Tight)
- **Beat 1.4:** Batch-Sequential Processing vs. Pipes & Filters (Streaming)
- **Beat 1.5:** Specialized Architectures (Peer-to-Peer, Plugin, Search-Oriented)
- **Beat 1.6:** Cloud Computing Service Models (IaaS, PaaS, SaaS)
- **Beat 1.7:** Monolithic vs. Microservices Architecture (API Gateway, DB-per-Service, Async Messaging)

### Module 2 — SDLC Models & ALM (`02-sdlc-models-and-alm.md`)
- **Beat 2.1:** What is SDLC & Application Lifecycle Management (ALM)
- **Beat 2.2:** The 10 Core Roles in the ALM Process & Modern Evolution
- **Beat 2.3:** The Waterfall Model (Linear Sequential Engineering)
- **Beat 2.4:** The V-Shaped Model (Parallel Verification & Validation / Shift-Left)
- **Beat 2.5:** Structured Evolutionary Prototyping & The Code-and-Fix Trap
- **Beat 2.6:** Rapid Application Development (RAD) & Incremental SDLC
- **Beat 2.7:** The Spiral Model (Risk-Driven Engineering & Spikes)
- **Beat 2.8:** Agile SDLC Frameworks (FDD, DSDM, XP) & Tailored Hybrid SDLC

### Module 3 — Agile Methodology, Scrum & Kanban (`03-agile-and-scrum-framework.md`)
- **Beat 3.1:** What is Agile? (4 Core Values, 12 Principles & Core Benefits)
- **Beat 3.2:** Agile vs. Waterfall & The 4 Agile Frameworks (Scrum, Kanban, SAFe, XP)
- **Beat 3.3:** The Scrum Framework (3 Roles, 4 Ceremonies, 3 Artifacts)
- **Beat 3.4:** Kanban Methodology (Flow, Visualizing Work & WIP Limits)
- **Beat 3.5:** Key Agile Practices (INVEST User Stories, Fibonacci Story Points, DoR/DoD, Velocity)

### Module 4 — Jira in Practice (`04-jira-in-practice.md`)
- **Beat 4.1:** Introduction to Jira & Cloud-First Setup (`HOUSE` Scrum project)
- **Beat 4.2:** Jira Issue Types & Hierarchy (Epic, Story, Task, Subtask, Bug)
- **Beat 4.3:** Backlog Grooming, Sprint Creation & Sprint Goals
- **Beat 4.4:** The Active Sprint Board, Daily Standups & Workflows (`In Review` column)
- **Beat 4.5:** Agile Tracking & Reporting (Burndown, Velocity, CFD & Dashboards)

### Module 5 — Capstone: System Design to Jira (`05-capstone-system-design-to-jira.md`)
- **Beat 5.1:** Capstone System Architecture Blueprint & Threat Model (Apex Smart-Home)
- **Beat 5.2:** SDLC Model Selection & ALM Team Mapping
- **Beat 5.3:** Jira Project Creation & INVEST Backlog Authoring
- **Beat 5.4:** Sprint 1 Planning & Daily Standup Blocker Simulation
- **Beat 5.5:** Burndown Analysis & Capstone Architecture Defense

