# Kubernetes + CI/CD — Course Repo (`The Restaurant, Fully Staffed`)

Running story anchors: **The Restaurant, Fully Staffed** (Week 1 PM Friday) & **Opening Night** (Friday Extended Capstone).  
Running application: **Restaurant API** (`FastAPI` + `pytest` gate + Kubernetes `ConfigMap`/`Deployment`/`Service`/`Ingress` + GitHub Actions & Jenkins pipelines).

> **To Any AI Agent Reading This Repo:** Read and follow [AGENTS.md](AGENTS.md) strictly — identify whether the user is an **Instructor** or a **Candidate**, teach **one Beat at a time** with *The Restaurant, Fully Staffed* story (plus **where the analogy breaks**), never quiz the instructor, and use the 4-level hint ladder for candidate reviews.

---

## Start Here (Choose Your Role)

### For Instructors (Teaching a Live Class)
1. Open `kubernetes-course/` in your AI assistant (Antigravity, Claude Code, Gemini CLI, or Cursor).
2. Type **`set up the class`** (or run `.\scripts\setup.ps1` on Windows / `./scripts/setup.sh` on macOS & Linux).
3. Type **`teach module 1`** (through `4`) to pace the class beat-by-beat:
   - Use `next`, `repeat`, `skip`, `jump` (next module), `jump N`, `jump N.M`, `more`, `break <fault>`, `fix`, `status`, or `end`.
   - Read [Instructor Steps](instructor-steps.md), [Instructor Guide](docs/instructor-guide.md), or [5-Minute Quickstart](docs/class-day-quickstart.md).
   - For the Friday extended session, open [Capstone: Opening Night Runbook](docs/capstone-opening-night.md).

### For Students / Candidates (Learning & Practicing)
1. Open `kubernetes-course/` in terminal or an AI assistant (**`set up my environment`**).
2. Run tests cleanly in under 2 seconds:
   ```bash
   pip install -r requirements.txt
   pytest -v
   ```
3. Practice interactively with any prompt:
   - **`learn module 1`** — beat-by-beat lesson with live `kubectl` / pipeline checks and comprehension questions
   - **`break it`** — live Kubernetes / CI gate failure triage (`bad-image`, `selector-mismatch`, `bad-probe`, `failing-test`)
   - **`review my yaml`** or **`review my pipeline`** — 4-level hint ladder review without spoilers
   - **`quiz me on module 1`** / **`mock interview`** — dynamic scenario questions and `CANDIDATE STATE` tracking
   - Read the [Student Guide](docs/student-guide.md) for setup instructions, the 10 essential `kubectl` commands, closed-book **Week 1 PM Self-Test**, and **PM Exit Gate**.

---

## Quick Navigation & Guides
- [Student Guide](docs/student-guide.md) — Laptop setup, 10 `kubectl` commands, Friday PM checklist, Self-Test & Exit Gate
- [Instructor Guide](docs/instructor-guide.md) — Teaching narrative, pacing, live misconceptions, Week 2 handoff
- [Class-Day Quick Start](docs/class-day-quickstart.md) — 5-minute pre-flight verification checklist
- [Capstone: Opening Night Runbook](docs/capstone-opening-night.md) — Running order, observer checklist, peer review cards & teardown
- [Kubernetes Manifests Reference](docs/kubernetes-manifests.md) — Line-by-line guide to `ConfigMap`, `Deployment`, `Service`, and `Ingress`
- [Agent Prompts](docs/agent-prompts.md) — Ready-to-paste prompts for Antigravity, Claude Code, ChatGPT, and Cursor
- [Course Table of Contents](docs/course-toc.md) — Full 4-module syllabus

---

## Quick Start (Local App, Docker, Pipeline Gate & Kubernetes)

### 1. Run App & Tests Locally (No Cluster Required)
```bash
pytest -v
uvicorn app.main:app --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000/docs (Swagger UI), http://127.0.0.1:8000/health, or http://127.0.0.1:8000/.

### 2. Run the 3-Stage CI/CD Pipeline Simulation (`Build -> Test -> Deploy`)
- **Windows PowerShell:**
  ```powershell
  .\scripts\pipeline-local.ps1
  .\scripts\break.ps1 -Fault failing-test ; .\scripts\pipeline-local.ps1 ; .\scripts\fix.ps1
  ```
- **macOS / Linux / Git Bash:**
  ```bash
  ./scripts/pipeline-local.sh
  ./scripts/break.sh failing-test ; ./scripts/pipeline-local.sh || true ; ./scripts/fix.sh
  ```

### 3. Deploy to Local Kubernetes (`kind` or `minikube`)
- **Windows PowerShell:** `.\scripts\setup.ps1` -> `kubectl port-forward service/restaurant-api 8000:80` -> `.\scripts\smoke.ps1`
- **macOS / Linux / Git Bash:** `./scripts/setup.sh` -> `kubectl port-forward service/restaurant-api 8000:80` -> `./scripts/smoke.sh`

---

## Endpoints (`Restaurant API`)
| Method | Path | Purpose |
|---|---|---|
| `GET` | `/health` | Readiness & liveness probe (`status`, `env`, `pod`) |
| `GET` | `/` | Kitchen status, `kitchen_special` from ConfigMap, `served_by_pod` from Downward API, and menu list |
| `GET` | `/menu` | Structured menu items (`?category=starters\|mains\|desserts`) |
| `POST` | `/orders` | Place an order (`201 Created`, `404` unknown item, `422` invalid quantity) |
| `GET` | `/orders` | Orders stored in the answering Pod's memory (demonstrates why scaled tiers need external state) |

---

## The Story Anchor: The Restaurant, Fully Staffed
- **Deployment** -> Kitchen manager ("always keep 3 cooks on shift"; handles rollouts)
- **ReplicaSet** -> Shift supervisor restoring headcount automatically when a cook leaves
- **Pod** -> Replaceable cook running your container
- **Service** -> Front desk with one steady phone number & IP (`Endpoints` match `app: restaurant-api`)
- **Ingress** -> Street awning routing HTTP paths/hosts to internal Services
- **ConfigMap** -> Kitchen chalkboard (`APP_ENV`, `KITCHEN_SPECIAL`) — never for secrets!
- **AWS EKS** -> Hiring the building's management company to operate the Kubernetes Control Plane
- **CI/CD Pipeline** -> Assembly line at the pass (`Build -> Test -> Deploy`; failed taste tests never reach guests)

**Where the analogy breaks:** Human cooks hold orders in memory; Kubernetes Pods are disposable and stateless. A front-desk host walks to the kitchen; a Service is virtual IP/kernel routing via `kube-proxy` — not a Pod.

---

## Curriculum Map (120 Minutes + Capstone)
| # | Module | Time | Key Focus |
|---|---|---|---|
| 1 | [Kubernetes Architecture & Fundamentals](course/modules/01-kubernetes-fundamentals.md) | 35 min | Self-healing live first, Control Plane vs Worker Nodes, Object Map & analogy limits, 10 `kubectl` commands |
| 2 | [Deployments, Services, ConfigMaps, Ingress & EKS](course/modules/02-deployments-and-services.md) | 35 min | `deployment.yaml`, scaling `1 -> 3`, `service.yaml` (`ClusterIP`/`NodePort`), `ConfigMap`, probes, `ingress.yaml`, EKS |
| 3 | [CI/CD Pipelines (GitHub Actions & Jenkins)](course/modules/03-ci-cd-pipeline.md) | 30 min | Practice vs tool, `.github/workflows/ci-cd.yml` vs `Jenkinsfile`, deliberate `failing-test` gate demo |
| 4 | [Capstone: Opening Night & Incident Triage](course/modules/04-capstone.md) | 20 min + Ext. | 4-fault triage (`bad-image`, `selector-mismatch`, `bad-probe`, `failing-test`), live pair demos & teardown |

---

## Repository Layout
```text
kubernetes-course/
├── AGENTS.md / CLAUDE.md           # Universal AI operating instructions
├── instructor-steps.md             # Live classroom controls & runbook
├── Jenkinsfile                     # Declarative Jenkins pipeline (Build -> Test -> Deploy)
├── .github/workflows/ci-cd.yml     # GitHub Actions 3-stage pipeline (test -> build -> deploy)
├── app/main.py                     # FastAPI Restaurant API (ConfigMap + Downward API POD_NAME)
├── tests/test_app.py               # Pytest taste-test gate (8 tests)
├── Dockerfile & .dockerignore      # Non-root python:3.12-slim container image
├── k8s/                            # configmap.yaml, deployment.yaml, service.yaml, ingress.yaml
├── scripts/                        # Cross-platform .sh & .ps1 (setup, deploy-local, smoke, pipeline-local, break, fix, cleanup-local)
├── course/modules/                 # Modules 01-04 (Story Anchors, Where Analogy Breaks, Demos)
├── docs/                           # student-guide, instructor-guide, class-day-quickstart, kubernetes-manifests, capstone-opening-night, agent-prompts, course-toc
├── .agent/skills/kubernetes-skill/ # Universal Antigravity / Gemini CLI skill
└── .claude/skills/                 # setup-kubernetes-class, teach-kubernetes-class, setup-candidate, practice-kubernetes
```
