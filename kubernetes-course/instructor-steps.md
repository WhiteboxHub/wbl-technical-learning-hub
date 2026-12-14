# Instructor Steps: How to Start and Teach `kubernetes-course`

Course: **Kubernetes + CI/CD — Pods, Deployments, Services, ConfigMaps, Ingress, EKS & Pipelines**  
Story Anchors: **The Restaurant, Fully Staffed** (Fri PM) -> **Opening Night** (Fri Extended Capstone)  
Project Folder: `kubernetes-course/`

---

## 1. Before Class (5-Minute Setup)
1. **Open `kubernetes-course/`** in your AI assistant (Antigravity, Claude Code, Gemini CLI, or Cursor) so `.agent/skills/` and `.claude/skills/` load automatically.
2. **Start Docker Desktop** (if using live containers / `kind` / `minikube`), or verify Python 3.12 + `pytest` for local CI/CD gate demos.
3. **Run pre-flight check:**
   - **Terminal (Windows PowerShell):** `.\scripts\setup.ps1`
   - **Terminal (macOS / Linux / Git Bash):** `./scripts/setup.sh`
   - **Or via AI Co-Pilot:** type **`set up the class`**.

---

## 2. Starting the Class with the AI Co-Pilot
1. Type **`set up the class`** — checks Python, `pytest`, Docker, `kubectl`, active cluster context, and manifests.
2. Type **`teach module 1`** (through `4`) to start beat-by-beat delivery.
   - Start Module 1 Beat 1.1 with the **live kill-a-pod self-healing demo BEFORE definitions** ("Tonight your software starts looking after itself").
   - Instructor Mode **never** asks `"Is your screen shared?"` and **never** quizzes the instructor.

---

## 3. Instructor Controls
- `next` / `back` — step forward or backward one beat
- `repeat` — re-explain or re-run the current demo
- `skip` — skip current beat and record it in `.class/progress.md`
- `jump` / `jump N` / `jump N.M` — jump to next module, Module `N` Beat `N.1`, or Beat `N.M`
- `more` — extra Restaurant Story analogy or real-world incident
- `break <fault>` — inject live fault: `bad-image` | `selector-mismatch` | `bad-probe` | `failing-test`
- `fix` — run `./scripts/fix.sh` (or `.\scripts\fix.ps1`) to restore clean state
- `status` — show completed/remaining beats and elapsed progress
- `take over` — pause AI narration while you drive live
- `end` — recap, present End-of-Module Lab, and write `.class/progress.md`

---

## 4. Four-Module Map (120 Minutes + Capstone)
- **Module 1 (`35 min`):** Kill-a-Pod promise first, Control Plane vs Worker Nodes, One-Diagram Object Map, **where the restaurant analogy breaks**, and 10 `kubectl` commands.
- **Module 2 (`35 min`):** `deployment.yaml` (`replicas: 3`, scaling `1 -> 3`), `service.yaml` (Front Desk routing + `served_by_pod`), `configmap.yaml`, readiness/liveness probes, `ingress.yaml`, and AWS EKS overview.
- **Module 3 (`30 min`):** CI/CD as practice (`Build -> Test -> Deploy`), comparing `.github/workflows/ci-cd.yml` & `Jenkinsfile`, deliberately triggering `failing-test`, watching Stage 3 skip, and reading the failure log together.
- **Module 4 (`20 min` + Extended Capstone):** End-to-end verification, 4-fault triage drills, and **Opening Night** live demo gate (`docs/capstone-opening-night.md`).
