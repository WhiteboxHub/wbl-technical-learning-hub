# Instructor Guide — Kubernetes + CI/CD

Story Anchor: **The Restaurant, Fully Staffed** (Friday PM) -> **Opening Night** (Friday Extended Capstone).  
Goal: Teach orchestration concepts cleanly with live `kubectl`, local 3-stage pipeline gates, and real failure diagnosis inside a focused **120-minute** session, followed by the **Opening Night** live demo gate.

---

## 1. Story Narrative & Teaching Flow (Week 1 PM Guide)
1. **Intro — The Promise (10 min):** Start directly with **Beat 1.1** before any definitions. Deploy `restaurant-api`, delete one Pod live, and let the room watch Kubernetes replace it automatically: *"Tonight your software starts looking after itself."*
2. **Core Objects + Guided `kubectl` (~55 min, Modules 1–2):** Walk through the One-Diagram Object Map (`Ingress -> Service -> Deployment -> ReplicaSet -> Pods` + `ConfigMap`), pausing after each object for candidates to run `kubectl` commands themselves. Kill two misconceptions immediately:
   - Never say "deploy to a Pod" (Pods are replaceable cooks).
   - Call out **where the restaurant analogy breaks** explicitly (stateless immutable Pods vs human cooks with memory; `kube-proxy` packet routing vs walking to the kitchen).
3. **CI/CD Pipeline + Failing-Test Gate (~30 min, Module 3):** Run `pipeline-local` green, compare `.github/workflows/ci-cd.yml` and `Jenkinsfile` side-by-side, then inject `failing-test` (`scripts/break.sh failing-test` or `.\scripts\break.ps1 -Fault failing-test`), watch Stage 3 (`Deploy`) get skipped, and read the red log line-by-line together. Kill the "CI/CD is Jenkins/Actions" and "green build = prod-safe" misconceptions.
4. **Incident Triage & Capstone Briefing (~25 min, Module 4 + Capstone Runbook):** Walk through the 4 faults (`bad-image`, `selector-mismatch`, `bad-probe`, `failing-test`) using `docs/capstone-opening-night.md` and brief the exact **Opening Night** order and `"one why-question"` rule.

---

## 2. Live Teaching Controls (With AI Co-Pilot)
Open `kubernetes-course/` in your AI assistant and say **`set up the class`** then **`teach module 1`**.

- `next` / `back`: Advance or step back one beat
- `repeat`: Re-explain current beat and re-run live terminal commands
- `skip`: Skip beat and record it in `.class/progress.md`
- `jump` / `jump N` / `jump N.M`: Jump to next module, Module `N` Beat `N.1`, or Beat `N.M`
- `more`: Extra restaurant analogy or production scenario
- `break <fault>` / `fix`: Inject `bad-image`, `selector-mismatch`, `bad-probe`, or `failing-test`, then restore
- `status`: Elapsed progress from `.class/progress.md`
- `take over`: Pause AI co-pilot while you drive live
- `end`: Recap, assign End-of-Module Lab, and log session notes

*(Rule: Instructor mode never asks about screen sharing and never quizzes the instructor.)*

---

## 3. Troubleshooting During Class
| Symptom | Diagnosis / Fix |
|---|---|
| Pods stuck in `ErrImagePull` / `ImagePullBackOff` | Build locally (`docker build -t restaurant-api:dev .`) and load into `kind` (`kind load docker-image restaurant-api:dev --name k8s-course`) or `minikube image load restaurant-api:dev`. |
| Docker Desktop stopped on Windows/macOS | Start Docker Desktop first; if teaching CI/CD & tests while cluster starts, run `pytest -v` and `./scripts/pipeline-local.ps1` (auto-falls back to Python compile + dry-run validation). |
| `Service` times out on `port-forward` | Check `kubectl get endpoints restaurant-api` and `kubectl get pods -l app=restaurant-api`. Run `scripts/fix.sh` or `scripts/fix.ps1`. |
| Accidentally left a broken test or broken selector | Run `./scripts/fix.sh` (Bash) or `.\scripts\fix.ps1` (PowerShell). |

---

## 4. Weekend Follow-Up & Week 2 Handoff (No Weekend Class)
- There is **no Saturday or Sunday class**.
- Collect Friday-evening **Weekly Rollups** and each pair's **PM Exit Gate** result (`docs/student-guide.md`).
- Over the weekend: review rollups, record any named Week 2 re-do tasks (with target date) in Candidate State, and pass weak-area summaries to Week 2 AM/PM instructors (Week 2 PM MLOps builds directly on Friday's containers + CI/CD).
