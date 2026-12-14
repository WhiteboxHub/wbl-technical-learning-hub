# Module 4 — Capstone: "Opening Night" Live Deployment & Incident Triage

Story Anchor: **Opening Night** (All Week's Stories Combined)  
Time Budget: **20 min Module / Extended PM Session Live Demo Gate**

## Objectives
By the end of this capstone module, candidates can:
1. Build, test, deploy, and smoke-check the Restaurant API end-to-end through the pipeline.
2. Diagnose and fix the 4 classic Kubernetes & CI/CD failures from live evidence (`kubectl get/describe/logs` and `pytest` output).
3. Drive their own **Opening Night** live demo, field a `"why did you do it this way?"` question, complete peer review (`one strength, one risk`), and verify clean teardown with zero leaked secrets.

## Stack Requirements
- Full repo clean (`fix` verified), `pytest` green, container build + cluster deployment + smoke check ready, and capstone runbook in `docs/capstone-opening-night.md`.

---

### Beat 4.1 — End-to-End Verification ("Dress Rehearsal Check")

- **Story Anchor (Opening Night):**
  All week we designed the house (Mon), planned the growing city (Tue), rented the workshop under IAM badges (Wed), packed shipping containers (Thu), and staffed the restaurant with an assembly line (Fri). Now the doors open for real guests — slides stay closed; only terminals, pipelines, and live HTTP requests speak tonight.

- **Demo / Verification (run: instructor):**
  Run the full verification sequence:
  - **Bash:** `./scripts/pipeline-local.sh` then `kubectl port-forward service/restaurant-api 8000:80` & `./scripts/smoke.sh`
  - **PowerShell:** `.\scripts\pipeline-local.ps1` then `.\scripts\smoke.ps1`
  Verify:
  - `pytest` passes `8/8`.
  - `GET /health` -> `200 OK` (`status: healthy`).
  - `GET /` -> `200 OK` (`served_by_pod` rotates across replicas).
  - `POST /orders` -> `201 Created`.

- **Done when:** Full pipeline passes and live requests succeed through the Service.

---

### Beat 4.2 — Kubernetes & CI/CD Incident Triage (4 Classic Faults)

- **Say (Key Talking Points):**
  Never guess blindly when a deployment breaks. Follow the **4-Step Kubernetes Triage Order**:
  1. `pytest` / Pipeline stage log -> Did the Build or Test stage fail before reaching the cluster?
  2. `kubectl get deployments,pods,svc,endpoints -l app=restaurant-api` -> Are Pods `Running` AND `Ready (1/1)`, and does the Service have Endpoint IPs?
  3. `kubectl describe pod <pod-name>` -> Look at **Events** at the bottom (`ImagePullBackOff`, `ErrImagePull`, `Unhealthy readiness probe`).
  4. `kubectl logs <pod-name>` -> Check application crash/startup tracebacks.

- **Demo / Live Fault Drills (`break` -> diagnose -> `fix`):**
  - **Fault 1: `bad-image`** -> Container tag typo (`restaurant-api:does-not-exist`) triggers `ImagePullBackOff` / `ErrImagePull`; old healthy Pods remain untouched because Deployment rollout protects capacity!
  - **Fault 2: `selector-mismatch`** -> Service selector `app: wrong-kitchen` mismatches Pod label `app: restaurant-api` -> Service shows `0` Endpoints; requests time out / return 503 even though Pods look healthy!
  - **Fault 3: `bad-probe`** -> Readiness probe points to `/wrong-health` -> Pods stay `Running 0/1`, never added to Service `Endpoints`.
  - **Fault 4: `failing-test`** -> CI taste-test fails -> Stage 3 (`Deploy`) aborted so bad code never ships.

- **Done when:** Candidates diagnose injected faults from `kubectl describe`/`get endpoints`/`pytest` output and restore cleanly with `scripts/fix.sh` / `scripts/fix.ps1`.

---

### Beat 4.3 — "Opening Night" Live Demo Exit Gate

- **Live Demo Rules (Per Pair / Candidate):**
  1. **No slides about the deployment:** Share your terminal, pipeline run, and live cluster/API.
  2. **Candidate drives their own keyboard:** Trigger or run the pipeline cleanly (`build -> test -> deploy`), serve live HTTP requests (`GET /health`, `GET /`, `POST /orders`), and verify self-healing or pipeline gate behavior.
  3. **Answer one `"Why did you do it this way?"` question:** Defend a design trade-off (e.g., why `replicas: 3`, why Service over direct Pod IP, why Readiness probe vs Liveness probe, why IAM role on EKS instead of stored keys, why `in-memory` orders reset across Pod restarts).
  4. **Peer Review:** Every watcher gives **one strength** and **one risk** using the week's vocabulary (in `docs/capstone-opening-night.md`).
  5. **Teardown & Security Verification:** Run `cleanup-local`, verify `kubectl get all -l app=restaurant-api` is empty, verify zero secrets in Git, manifests, or screenshots, and submit the Friday **Weekly Rollup**.

- **Done when:** All pairs pass the Observer Checklist, finish closed-book PM Self-Test (`docs/student-guide.md`), and confirm clean teardown.
