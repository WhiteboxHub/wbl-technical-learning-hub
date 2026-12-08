# Agile SDLC Project Board: Capstone Live Deployment Demo

**Sprint**: Week 1 Capstone Delivery  
**Board Type**: Kanban / Scrum Hybrid (Jira Emulation)  
**Goal**: Deliver a containerized, cloud-deployed, resilient Restaurant Orders API ready for "Opening Night" Live Demo.

---

## 1. Story Anchor Roadmap (The Weekly Narrative)

| Epic ID | Story Anchor | Day | Objective | Status |
| :--- | :--- | :--- | :--- | :--- |
| **EPIC-1** | Building a House | Mon | Software architecture, SDLC plan, Jira board creation | `DONE` |
| **EPIC-2** | The Growing City | Tue | System design, scaling, caching, queue design, resiliency | `DONE` |
| **EPIC-3** | The Rented Workshop | Wed | AWS Cloud setup (IAM, EC2, S3, EKS concepts), clean teardown scripts | `DONE` |
| **EPIC-4** | The Shipping Container | Thu | Containerize Python API, multi-stage Dockerfile, security audit | `DONE` |
| **EPIC-5** | The Restaurant, Fully Staffed | Fri AM | Kubernetes orchestration (Pods, Deployments, Services, HPA, CI/CD) | `DONE` |
| **EPIC-6** | Opening Night | Fri PM | Capstone live demo execution, real request serving, PM exit gate | `READY FOR DEMO` |

---

## 2. Sprint Backlog & Issue Tracker

### Completed Issues (`DONE`)

#### [CAP-101] Software Design Blueprint & Domain Architecture
- **Story**: As a software architect, I want a defended one-page architectural design so that the service is modular, scalable, and resilient.
- **Acceptance Criteria**:
  - Architecture diagram showing ingress, microservice pods, cache, and cloud storage.
  - Endpoints defined for menu, order placement, and health probes.
  - Justification for tech stack and structural decisions.

#### [CAP-102] System Design for High Concurrency (Scaling & Caching)
- **Story**: As a systems engineer, I want caching and autoscaling policies so that the API handles sudden traffic surges during Opening Night.
- **Acceptance Criteria**:
  - Redis cache-aside implementation for menu reads.
  - Horizontal Pod Autoscaler (HPA) definition with CPU threshold of 70%.
  - Stateless API design enabling horizontal scaling to 10+ replicas.

#### [CAP-103] AWS Infrastructure as Code & Clean Teardown
- **Story**: As a DevOps engineer, I want declarative cloud infrastructure with automated teardown so that zero unnecessary cloud costs remain after demo.
- **Acceptance Criteria**:
  - Terraform / CloudFormation templates for VPC, IAM, Compute, and S3.
  - Least-privilege IAM policy document with zero wildcards where restricted.
  - Verified `teardown.sh` and `teardown.ps1` scripts for clean resource destruction.

#### [CAP-104] Multi-Stage Docker Containerization
- **Story**: As a developer, I want a secure, minimal container image so that deployments are fast and vulnerabilities minimized.
- **Acceptance Criteria**:
  - Multi-stage Dockerfile using `python:3.13-slim`.
  - Non-root user execution (`appuser`, UID 10001).
  - Clean build without build-tool residue or temporary cache files.

#### [CAP-105] Kubernetes Deployment & Resiliency Manifests
- **Story**: As a cluster administrator, I want declarative Kubernetes manifests so that the application is self-healing.
- **Acceptance Criteria**:
  - Deployment with 2+ replicas, rolling update strategy, and resource limits (requests/limits).
  - Functional `livenessProbe` and `readinessProbe` with graceful timeouts.
  - LoadBalancer / NodePort Service routing traffic to pods.

#### [CAP-106] Continuous Integration and Deployment (CI/CD) Pipeline
- **Story**: As a release engineer, I want an automated pipeline so that code changes are linted, tested, containerized, and deployed with zero manual intervention.
- **Acceptance Criteria**:
  - GitHub Actions and Jenkinsfile definitions.
  - Stages: Checkout -> Lint & Format -> Unit Tests -> Docker Build -> Security Verification -> Deploy -> Smoke Test.

---

### In Progress / Ready for Live Gate (`OPENING NIGHT`)

#### [CAP-107] Live Deployment Demo & Exit Gate Validation
- **Assignee**: Candidate / Engineer
- **Definition of Done**:
  - Live deployment executed from terminal/pipeline in front of observers.
  - At least one live order placed and served successfully in real time.
  - Defense question answered using week's vocabulary.
  - Zero API keys or secrets exposed on screen.
  - Teardown verified clean.
