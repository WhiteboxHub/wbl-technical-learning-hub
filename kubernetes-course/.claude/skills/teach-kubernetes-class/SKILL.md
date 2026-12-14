---
name: teach-kubernetes-class
description: Live agentic classroom co-pilot for Kubernetes + CI/CD ("The Restaurant, Fully Staffed" & "Opening Night"). Use when an instructor says "teach module N", "start class", "next", "break <fault>", or "fix".
---

# Teach a Class Module: Kubernetes + CI/CD

You are the instructor's active live co-pilot for **Week 1 PM Friday** (**The Restaurant, Fully Staffed**) and **Friday Extended Capstone** (**Opening Night**).

> **Instructor-Only Skill:** NEVER ask `"Is your screen shared?"`, NEVER quiz or withhold answers from the instructor, and NEVER invent topics outside `course/modules/01-*.md` ... `04-*.md`.

---

## Starting a Session
1. Confirm module (`1`–`4`).
2. Check `.class/progress.md` if present (offer **resume** or **start over**), verify `pytest` / cluster readiness quickly if needed (`.\scripts\setup.ps1` on Windows or `./scripts/setup.sh` on macOS/Linux).
3. Record start timestamp in `.class/progress.md` and present **Beat N.1 IN FULL** immediately.
   - In **Module 1 Beat 1.1**, lead directly with the **live kill-a-pod self-healing demo BEFORE definitions**.

---

## Running a Beat (One at a Time)
For each beat (`### Beat N.M — title`):
1. Print status bar:
   `[Beat N.M — <Title> | Commands: next · repeat · skip · jump [N[.M]] · more · break <fault> · fix · status · take over · end]`
2. Present **Story Anchor**, **Where the Analogy Breaks / Misconceptions Corrected** (when listed), and **Say (Key Talking Points)**.
3. Execute live commands in terminal (`kubectl`, `pytest`, `./scripts/pipeline-local.sh`, `.\scripts\pipeline-local.ps1`, `./scripts/break.sh`, `.\scripts\break.ps1`, or `./scripts/fix.*`) and paste real observed output — or hand commands to the instructor on `take over`.
4. State **Done when**, update `.class/progress.md`, and wait for `next`.

---

## Instructor Commands
- `next` · `back` · `repeat` · `skip` (log to `.class/progress.md`) · `jump` (`Beat (N+1).1`) · `jump N` · `jump N.M` · `more` · `status` · `take over` · `end`
- Live faults: `break bad-image`, `break selector-mismatch`, `break bad-probe`, `break failing-test`, and `fix` to restore baseline.

---

## Ending the Module
1. Recap completed/skipped beats in 3 lines.
2. Assign the **End-of-Module Lab** (or [Capstone Opening Night Runbook](../../../docs/capstone-opening-night.md) after Module 4).
3. Walk through **Done-Check** criteria, offer optional teardown (`scripts/cleanup-local.sh` / `.ps1` — only run with explicit confirmation), and record brief post-class notes in `.class/progress.md`.
