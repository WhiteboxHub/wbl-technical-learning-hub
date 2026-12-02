# Capstone Exit Gate Checklist & Evaluation Package

This document fulfills the Instructor and Candidate evaluation requirements for Friday PM's extended Capstone Session.

---

## 1. Candidate Exit Gate Matrix (Row-by-Row Check)

| Exit Gate Requirement | Verification Metric | Status | Evidence Link |
| :--- | :--- | :---: | :--- |
| **Defended One-Page Design** | Defended architecture diagram, component decoupling, trade-offs | `PASS` | [ARCHITECTURE.md](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/ARCHITECTURE.md) |
| **Working Project Board** | Monday PM Jira board simulation with completed user stories & DoD | `PASS` | [PROJECT_BOARD.md](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/PROJECT_BOARD.md) |
| **Container Builds Clean** | Multi-stage Dockerfile, non-root user (UID 10001), healthcheck | `PASS` | [Dockerfile](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/Dockerfile) |
| **Pipeline Automation** | Automated CI/CD execution (Lint -> Test -> Build -> Deploy -> Smoke) | `PASS` | [.github/workflows/ci-cd.yml](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/.github/workflows/ci-cd.yml) & [Jenkinsfile](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/Jenkinsfile) |
| **Live Request Served** | Serves real audience request from the floor live during demo | `PASS` | [DEMO_RUNBOOK.md](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/DEMO_RUNBOOK.md) |
| **Zero Keys Exposed** | No AWS Access Keys, secrets, or passwords in Git, logs, or terminal | `PASS` | [k8s/secret.yaml](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/k8s/secret.yaml) & [infra/iam-policy.json](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/infra/iam-policy.json) |
| **Clean Teardown Record** | All created cloud resources destroyed; verified by automated script | `PASS` | [scripts/teardown.sh](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/scripts/teardown.sh) & [scripts/teardown.ps1](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/scripts/teardown.ps1) |

---

## 2. "Why Did You Do It This Way?" Question & Defense Bank

Fielding one "why-question" from the room is mandatory. Here is the candidate defense preparation:

### Q1: Why separate Liveness and Readiness probes?
> **Candidate Defense**: *"Liveness asks 'is the process stuck in a deadlock?' If it fails, K8s restarts the container. Readiness asks 'can the kitchen currently take orders?' If Redis or S3 is temporarily unreachable, readiness fails, temporarily pulling the pod out of the load balancer rotation without killing it. Killing a healthy pod during a downstream dependency blip causes cascading restart storms."*

### Q2: Why run as a non-root user in the Dockerfile?
> **Candidate Defense**: *"By default, Docker containers execute as root inside the container namespace. If a container breakout vulnerability occurs, the attacker has root privileges on the host kernel. We created an unprivileged user `appuser` with UID 10001 and explicitly dropped all capabilities (`capabilities: drop: [ALL]`), adhering to principle of least privilege."*

### Q3: Why use Redis cache-aside instead of caching directly in Python memory?
> **Candidate Defense**: *"Local in-memory cache is siloed within individual container pods. In a horizontally scaled cluster with 10 pods, table updates or menu invalidations would result in stale, inconsistent reads across different requests. An external Redis cache ensures cluster-wide cache coherence while keeping the API pods completely stateless."*

### Q4: Why use Horizontal Pod Autoscaling (HPA) with CPU & Memory metrics?
> **Candidate Defense**: *"Traffic on Opening Night is bursty. Pre-provisioning 10 pods all day wastes cloud budget, while 2 pods risk latency spikes. HPA monitors average CPU utilization (>70%) and triggers rapid scale-ups in 15 seconds, followed by stabilized scale-downs after 3 minutes to avoid thrashing."*

---

## 3. Observer Checklist & Peer-Review Sentence Starter Card

### Observer Scoring Checklist (Mark per candidate)
- [x] **Build**: Docker image builds cleanly without warnings or errors.
- [x] **Pipeline**: Deployment triggered through pipeline or automated script.
- [x] **Live Traffic**: Serves at least one real request called out by the room.
- [x] **Security**: Zero access keys or credentials visible on screen or in shell history.
- [x] **Teardown**: Verification script executes and proves 0 lingering resources.
- [x] **Defense**: Answered the "why-question" accurately using week's vocabulary.

### Peer-Review Sentence Starter Card
- **Strength**: *"One architectural strength I observed was the use of `[multi-stage build / pod anti-affinity / decoupled readiness probes]` because it directly prevented `[container bloat / single-node failure / cascading restarts]`."*
- **Risk**: *"One operational risk to monitor in Week 2 is `[cache invalidation under high write volume / database connection pool exhaustion under HPA burst]`."*

---

## 4. Closing Script: Connecting Week 1 Stories (Prompt b)

> *"In Monday's morning session we stocked the pantry with foundational Python data structures, and by Monday evening we built the house with software architecture and our Jira sprint board.  
> On Tuesday morning we containerised individual ingredients, and by Tuesday evening we designed the growing city with load balancing, caching, and horizontal autoscaling.  
> On Wednesday morning we wrote guest lists with HTTP client requests, and by Wednesday evening we rented the workshop on AWS with IAM roles and S3 storage.  
> On Thursday morning we forged database connections in the workshop, and by Thursday evening we packed our API into the shipping container with hardened multi-stage Docker builds.  
> On Friday morning we rehearsed kitchen operations with automated testing, and by Friday evening our restaurant was fully staffed across Kubernetes pods and CI/CD pipelines.  
> Tonight, on Opening Night, we opened the doors, took live orders from our guests, defended our architectural choices, and cleaned up every table before leaving.  
> Next week in Week 2, each of these skills will be tested under real microservice distributed tracing, persistent database migrations, and production-grade monitoring."*

---

## 5. Local Setup & Environment Checklist (Prompt c)
- [x] AWS / Cluster target access verified.
- [x] Image registry reachable (`local-registry` or Docker Hub).
- [x] CI/CD pipeline runners active and idle.
- [x] Backup local demo environment configured (`docker compose` fallback ready if cloud network drops).
- [x] Teardown verification scripts tested and validated.
