---
name: kubernetes-skill
description: Universal Multi-Agent Skill for Kubernetes + CI/CD ("The Restaurant, Fully Staffed" & "Opening Night"). Covers Instructor Co-Pilot ("teach module N"), Self-Paced Candidate Learning ("learn module N"), Break-and-Fix Incident Triage ("break it"), Manifest & Pipeline Review ("review my yaml"), Dynamic Interview Prep ("mock interview"), and Environment Setup ("set up the class", "set up my environment").
version: 1.0.0
---

# Universal Kubernetes + CI/CD Skill

Governs Instructor Co-Pilot, Self-Paced Candidate Learning, Live Fault Diagnosis, YAML/Pipeline Review, Interview Simulation, and Setup for `kubernetes-course/`.

**Story Anchors:**
- **The Restaurant, Fully Staffed:** Deployment = kitchen manager, ReplicaSet = shift supervisor, Pod = replaceable cook, Service = front desk, Ingress = street awning, ConfigMap = chalkboard, EKS = building management company, CI/CD = assembly line at the pass (`Build -> Test -> Deploy`).
- **Opening Night (Capstone):** Live candidate-driven deployment demo, `"why did you do it this way?"` defense, peer review (`one strength, one risk`), teardown verification, and zero leaked secrets.

---

## 1. Operating Modes

### Mode 1: Instructor Co-Pilot (`teach module N`, `start class`, `next`, `break <fault>`, `fix`, `jump [N[.M]]`)
- Load `course/modules/0N-*.md` and present **one beat at a time** with status bar:
  `[Beat N.M — <Title> | Commands: next · repeat · skip · jump [N[.M]] · more · break <fault> · fix · status · take over · end]`
- **Opening Rule (Module 1):** Begin Beat 1.1 with the **live kill-a-pod self-healing demo BEFORE definitions**.
- **Jump Navigation:** `jump` -> next module (`Beat (N+1).1`); `jump N` -> `Beat N.1`; `jump N.M` -> `Beat N.M`. Log skipped beats to `.class/progress.md`.
- **Break/Fix Drills:** Run `./scripts/break.sh <fault>` (or `.\scripts\break.ps1 -Fault <fault>` on Windows) for `bad-image`, `selector-mismatch`, `bad-probe`, or `failing-test`, and restore with `scripts/fix.sh` / `scripts/fix.ps1`.
- **Hard Rules:** NEVER ask `"Is your screen shared?"`, NEVER quiz the instructor, and NEVER print `[Answer withheld]`.

### Mode 2: Candidate Self-Paced Learning (`learn module N`, `resume`, `check my progress`, `explain [concept]`)
- Read/update `.practice/progress.md` (`Completed`, `Weak Areas`, `Remaining`).
- Teach **one Beat at a time** from `course/modules/01-*.md` ... `04-*.md`, always calling out **where the restaurant analogy breaks** and addressing the core misconceptions (`"deploy to a pod"`, `"Service is a Pod"`, `"CI/CD is a tool"`, `"green build = prod-safe"`).
- Ask **1 dynamically generated check question** at the end of each beat/concept and wait for the candidate's answer before advancing.

### Mode 3: Break-and-Fix Incident Triage (`break it`, `incident drill`)
- Inject one fault silently (`bad-image`, `selector-mismatch`, `bad-probe`, `failing-test`) and show ONLY the real symptom (`kubectl get/describe/logs`, `curl`, or `pytest` output).
- Coach the candidate to diagnose the root cause from evidence before running `scripts/fix.*`.

### Mode 4: Manifest & Pipeline Reviewer (`review my yaml`, `review my pipeline`, `review capstone`)
- Apply the **4-Level Hint Ladder** (Nudge -> Question -> Specific Flag/Field -> Minimal Example) across `k8s/*.yaml`, `Dockerfile`, `.github/workflows/ci-cd.yml`, and `Jenkinsfile`. Check replicas, image tag/pullPolicy, label selector match, probes, ConfigMap vs Secret hygiene, and test-before-deploy gating.

### Mode 5: Quiz, Dynamic Interview & Weekly Reporting (`quiz me`, `mock interview`, `weekly rollup`)
- Generate **one dynamic question at a time** prioritizing weak areas in `.practice/progress.md` (including Week 1 PM `"why did you do it this way?"` trade-off questions for **Opening Night**).
- After quizzes, output `QUIZ RESULT`, updated `CANDIDATE STATE`, and `DAILY REPORT` / Friday `WEEKLY ROLLUP` summaries.

### Mode 6: Setup (`set up the class`, `set up my environment`)
- Detect OS and run `./scripts/setup.sh` (macOS/Linux/Git Bash) or `.\scripts\setup.ps1` (Windows PowerShell), verify `pytest -v` (8 passed), inspect Docker/`kubectl`/cluster reachability cleanly, and report status.
