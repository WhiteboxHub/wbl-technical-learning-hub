# Capstone Project: Production Cloud-Native Order Processing API ("The Bistro")

[![CI/CD Pipeline](https://github.com/user/capstone-project/actions/workflows/ci-cd.yml/badge.svg)](.github/workflows/ci-cd.yml)
[![Python 3.13](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![Docker](https://img.shields.io/badge/Docker-Multi--Stage-2496ED.svg)](Dockerfile)
[![Kubernetes](https://img.shields.io/badge/Kubernetes-HPA%20%7C%20Probes-326CE5.svg)](k8s/)
[![AWS](https://img.shields.io/badge/AWS-IAM%20%7C%20EC2%20%7C%20S3-FF9900.svg)](infra/)

A production-grade, containerized, cloud-deployed REST API developed for the **Week 1 Architecture & Cloud Capstone**. Built to fulfill every requirement of the **Friday PM Extended Session: Live Deployment Demo (Opening Night)**.

---

## 1. Project Overview & Story Anchor Arc

| Day | Topic | Story Anchor | Project Deliverable |
| :--- | :--- | :--- | :--- |
| **Mon** | Software Design & SDLC / Agile | *Building a House* | [ARCHITECTURE.md](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/ARCHITECTURE.md) & [PROJECT_BOARD.md](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/PROJECT_BOARD.md) |
| **Tue** | System Design (Scale, Cache, Queue) | *The Growing City* | Redis Cache-Aside & HPA Autoscaling ([app/services/cache.py](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/app/services/cache.py)) |
| **Wed** | AWS Cloud (IAM, EC2, S3) | *The Rented Workshop* | Terraform & CloudFormation ([infra/](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/infra/)) & Clean Teardown |
| **Thu** | Docker Containerization | *The Shipping Container* | Multi-Stage Hardened [Dockerfile](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/Dockerfile) (Non-root `appuser`) |
| **Fri** | Kubernetes Orchestration & CI/CD | *The Restaurant, Fully Staffed* | Pods, Deployments, Services, Ingress ([k8s/](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/k8s/)), [Jenkinsfile](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/Jenkinsfile) & GitHub Actions |
| **Fri PM** | Capstone Live Demo | *Opening Night* | [DEMO_RUNBOOK.md](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/DEMO_RUNBOOK.md) & [EXIT_GATE_CHECKLIST.md](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/EXIT_GATE_CHECKLIST.md) |

---

## 2. Directory Structure

```
capstone-project/
├── app/
│   ├── config.py              # 12-factor configuration (zero hardcoded secrets)
│   ├── main.py                # FastAPI ASGI application & route mounts
│   ├── models.py              # Pydantic domain models (Orders, Menu, Telemetry)
│   ├── routes/
│   │   ├── health.py          # K8s liveness & readiness probes
│   │   ├── menu.py            # Cached restaurant menu retrieval
│   │   └── orders.py          # Live order placement & kitchen lifecycle
│   └── services/
│       ├── cache.py           # Redis cache layer with transparent in-memory fallback
│       └── storage.py         # AWS S3 archive with local receipt fallback
├── tests/
│   ├── test_api.py            # Unit & integration tests for all endpoints
│   └── test_resilience.py     # High concurrency & cache fallback tests
├── k8s/                       # Kubernetes Orchestration Manifests
│   ├── kustomization.yaml     # Kustomize bundle
│   ├── namespace.yaml         # bistro-production namespace
│   ├── configmap.yaml         # Environment configuration
│   ├── secret.yaml            # Secret template (zero credentials in Git)
│   ├── deployment.yaml        # 3 replicas, anti-affinity, non-root user, probes
│   ├── service.yaml           # LoadBalancer Service (Port 80 -> 8000)
│   ├── hpa.yaml               # HorizontalPodAutoscaler (2 to 10 pods)
│   └── ingress.yaml           # Ingress controller routing
├── infra/                     # AWS Infrastructure as Code
│   ├── main.tf                # Terraform: VPC, Subnet, SG, IAM, S3, EC2
│   ├── variables.tf           # Configurable inputs
│   ├── outputs.tf             # Outputs & verification queries
│   ├── iam-policy.json        # Least-privilege IAM policy document
│   └── cloudformation.yaml    # AWS CloudFormation alternative
├── scripts/
│   ├── deploy.sh / .ps1       # One-command live build & deployment
│   ├── teardown.sh / .ps1     # Automated teardown & clean handover audit
│   ├── health_check.py        # Automated probe validation script
│   └── demo_traffic.py        # Live audience order traffic simulator
├── .github/workflows/
│   └── ci-cd.yml              # GitHub Actions CI/CD Pipeline
├── Jenkinsfile                # Declarative Jenkins CI/CD Pipeline
├── Dockerfile                 # Multi-stage, lean, non-root container build
├── docker-compose.yml         # Local multi-container stack (API + Redis)
├── ARCHITECTURE.md            # Defended One-Page Architectural Blueprint
├── PROJECT_BOARD.md           # Jira/Agile sprint board with stories & DoD
├── DEMO_RUNBOOK.md            # Live demo execution cheat-sheet
└── EXIT_GATE_CHECKLIST.md     # PM Exit Gate Matrix & Defense Q&A
```

---

## 3. Quickstart & Local Execution

### 1. Run Unit & Resilience Tests
```bash
python -m pytest tests/ -v
```

### 2. Run Locally with Docker Compose
```bash
docker compose up -d --build
```

### 3. Verify Health Probes
```bash
python scripts/health_check.py
```

### 4. Simulate Live Audience Orders (Opening Night)
```bash
python scripts/demo_traffic.py --count 5
```

### 5. Clean Teardown
```bash
# On Linux / macOS
bash scripts/teardown.sh

# On Windows PowerShell
powershell -ExecutionPolicy Bypass -File scripts/teardown.ps1
```

---

## 4. Kubernetes Deployment

Deploy all resources with Kustomize:
```bash
kubectl apply -k k8s/
kubectl rollout status deployment/bistro-api-deployment -n bistro-production
```

Validate pods and services:
```bash
kubectl get pods,svc,hpa -n bistro-production
```

---

## 5. Exit Gate Compliance Summary
- **Defended One-Page Design**: Documented in `ARCHITECTURE.md`.
- **Working Agile Board**: Documented in `PROJECT_BOARD.md`.
- **Clean Container**: Multi-stage `Dockerfile` running as non-root `appuser`.
- **Zero Secrets**: Environment-driven with template secrets.
- **Live Demo & Audience Request**: Demonstrated via `scripts/demo_traffic.py` and `DEMO_RUNBOOK.md`.
- **Clean Teardown**: Automated by `scripts/teardown.ps1` and `scripts/teardown.sh`.
