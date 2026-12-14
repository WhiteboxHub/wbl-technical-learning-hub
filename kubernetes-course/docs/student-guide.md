# Student Guide — Kubernetes + CI/CD ("The Restaurant, Fully Staffed")

Welcome to **Week 1 PM Friday**! You already containerised your Python API on Thursday (*The Shipping Container*). Today your software starts looking after itself with **Kubernetes** and ships through an automated **CI/CD pipeline** — before tonight's extended **Opening Night** live demo capstone.

---

## 1. Plain-English Core Model (One Diagram)
- **Pod (Replaceable Cook):** Smallest deployable unit running your container. Cooks come and go; never rely on one specific Pod staying alive.
- **ReplicaSet (Shift Supervisor):** Watches actual Pod count and starts replacements if one disappears.
- **Deployment (Kitchen Manager):** Declares desired state (`replicas: 3`, image, readiness probes) and handles zero-downtime updates.
- **Service (Front Desk):** One stable internal address (`ClusterIP` / DNS name) routing traffic to whichever healthy Pods match `app: restaurant-api`.
- **Ingress (Street Awning):** Routes external HTTP requests by URL path or hostname to internal Services.
- **ConfigMap (Kitchen Chalkboard):** Non-secret environment settings (`APP_ENV`, `KITCHEN_SPECIAL`) injected without rebuilding images.
- **EKS (Building Management Company):** Managed Kubernetes where AWS runs the Control Plane for you.
- **CI/CD Pipeline (Assembly Line at the Pass):** Practice (not just a tool!) of running **Build -> Test -> Deploy** on every change so failing dishes never reach guests.

### Where the Restaurant Analogy Breaks
- Human cooks remember orders in their heads; **Pods are disposable and stateless** (any in-memory `POST /orders` ticket vanishes if that Pod restarts — real stateful data belongs in an external DB or volume).
- A front-desk host walks back to speak with cooks; a Kubernetes **Service** is a virtual IP + kernel routing rule maintained by `kube-proxy`, not a running process.

---

## 2. Before Class: Laptop Setup (Windows, macOS & Linux)

### Minimum (Always Works — Even Without Docker Desktop)
- **Python 3.12+** with dependencies installed:
  ```bash
  cd kubernetes-course
  pip install -r requirements.txt
  pytest -v
  ```
- Run the local Restaurant API directly:
  ```bash
  uvicorn app.main:app --host 127.0.0.1 --port 8000
  ```

### Full Container & Local Kubernetes Stack
- **Docker Desktop** (macOS / Windows): `winget install -e --id Docker.DockerDesktop` (Windows) or `brew install --cask docker` (macOS)
- **`kubectl` CLI**: `winget install Kubernetes.kubectl` (Windows) or `brew install kubectl` (macOS)
- **Local Cluster (`kind` OR `minikube`)**:
  - `kind`: `winget install Kubernetes.kind` -> `kind create cluster --name k8s-course`
  - `minikube`: `minikube start`
- **One-Command Verification:**
  - **Windows PowerShell:** `.\scripts\setup.ps1`
  - **macOS / Linux / Git Bash:** `./scripts/setup.sh`

---

## 3. Your Friday PM Work Block (60 Minutes) & Checklist
Follow the Study Guide PM sequence:
1. **Practice (20 min):** Drill `kubectl` commands and object-matching scenarios ("Pod crashed at 3 a.m.", "Service has 0 endpoints", "scale 1 -> 5 during dinner rush").
2. **Coding (30 min):** Verify your `k8s/configmap.yaml`, `k8s/deployment.yaml`, `k8s/service.yaml`, `.github/workflows/ci-cd.yml`, and `Jenkinsfile` (`pipeline-local`).
3. **Quiz (10 min):** Mixed Week 1 PM quiz + prepare your **Opening Night** live demo.

### Plan Checklist
- [ ] `Deployment` + `Service` + `ConfigMap` YAML applied cleanly (`replicas: 3`, image, probes, ports match)
- [ ] Pipeline defines `Build -> Test -> Deploy` in order, with real `pytest` checks that block deploy on failure
- [ ] I can explain self-healing in **one sentence**
- [ ] Capstone ready for Friday PM: repo clean, Dockerfile builds, YAML valid, no keys/secrets exposed anywhere

---

## 4. The 10 `kubectl` Commands That Matter
1. `kubectl config current-context` — check active cluster (`kind-k8s-course`, `minikube`, or EKS)
2. `kubectl apply -f k8s/deployment.yaml` — declare/update desired state
3. `kubectl get deployments,rs,pods,svc` — inspect desired vs actual counts
4. `kubectl get pods -o wide` — view Pod IPs and Worker Nodes
5. `kubectl describe pod <pod-name>` — read **Events** to debug pulls/scheduling/probes
6. `kubectl logs <pod-name>` — read container stdout/stderr
7. `kubectl scale deployment/restaurant-api --replicas=3` — adjust replicas live
8. `kubectl rollout status deployment/restaurant-api` — wait for rollout completion
9. `kubectl delete pod <pod-name>` — test self-healing
10. `kubectl port-forward service/restaurant-api 8000:80` — forward Service locally

---

## 5. Closed-Book Week 1 PM Self-Test
Take this closed-book on Friday evening before peeking at Section 6:
1. Name the four Scrum events, and the phase of the SDLC where a defect is cheapest to fix.
2. Your reads are overwhelming one database. Name two levers from Tuesday PM, and one cost of each.
3. What must be true of your app tier before adding more copies of it helps?
4. Your app on EC2 needs files from S3. What do you attach to the instance instead of storing keys?
5. Image vs container: which one is running, and what happens to data inside a container when it is removed without a volume?
6. Your Deployment says 3 replicas and one pod crashes. What happens, and who does it?
7. A pipeline's test stage fails. Should the deploy stage run? Why?

---

## 6. Self-Test Answers (Check Only After Finishing)
1. Sprint Planning, Daily Scrum, Sprint Review, Sprint Retrospective. Cheapest fix: requirements/design (the earliest phase).
2. Any two: cache hot reads (cost: stale data / invalidation complexity); read replicas (cost: replication lag, extra cost); sharding (cost: high operational complexity).
3. It must be **stateless** (or keep shared state externally in a DB/cache) — private per-instance state breaks under load balancing.
4. An **IAM role** attached to the instance (temporary credentials, zero stored static keys).
5. The **container** is running; the **image** is the read-only template. Without a volume, container data is lost on removal.
6. Kubernetes starts a replacement Pod automatically; the **Deployment's ReplicaSet controller** restores desired replica count.
7. **No.** Deploying code whose tests fail defeats the pipeline; fix forward from the failing test.

---

## 7. Week 1 PM Exit Gate
| Area | You Can Demonstrate |
|---|---|
| Design + SDLC | Defended one-page design + working project board built from testable stories |
| AWS | EC2 + S3 under a least-privilege role, verified and torn down cleanly; zero leaked keys |
| Docker | Containerised API builds cleanly from scratch, runs, and persists data via a tested volume |
| Kubernetes + CI/CD | Service deployed cleanly via pipeline to cluster, demoed live by you, with a test stage that blocks bad deploys |
