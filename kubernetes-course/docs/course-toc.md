# Kubernetes + CI/CD — Course Table of Contents

4 hands-on modules covering **Week 1 PM Friday** (**The Restaurant, Fully Staffed**) and **Friday Extended Capstone** (**Opening Night**).  
**Story Anchor:** **The Restaurant, Fully Staffed** (Cook = Pod, Kitchen Manager = Deployment, Shift Supervisor = ReplicaSet, Front Desk = Service, Street Awning = Ingress, Chalkboard = ConfigMap, Building Management Co = EKS, Assembly Line at the Pass = CI/CD Pipeline).

---

## Quick Start
- **Instructor:** Read [Instructor Guide](instructor-guide.md) -> run `set up the class` -> `teach module 1`
- **Student / Candidate:** Read [Student Guide](student-guide.md) -> run `./scripts/setup.sh` (or `.\scripts\setup.ps1`) -> `learn module 1`

---

## Curriculum Map (120 Minutes Live + Capstone Session)

| # | Module | Budget | Key Concepts & Commands |
|---|---|---|---|
| 1 | [Kubernetes Architecture & Fundamentals](../course/modules/01-kubernetes-fundamentals.md) | 35 min | Live self-healing demo first, Control Plane (`apiserver`, `etcd`, `scheduler`, `controller-manager`) vs Worker Node (`kubelet`, `kube-proxy`, runtime), Object Map & where the restaurant analogy breaks, 10 `kubectl` commands |
| 2 | [Deployments, Services, ConfigMaps, Ingress & EKS](../course/modules/02-deployments-and-services.md) | 35 min | `k8s/deployment.yaml`, `kubectl scale`, rolling updates, `k8s/service.yaml` (`ClusterIP`/`NodePort`/`LoadBalancer` & `Endpoints`), `ConfigMap`, readiness/liveness probes, `k8s/ingress.yaml`, AWS EKS & least-privilege IAM |
| 3 | [CI/CD Pipelines (GitHub Actions & Jenkins)](../course/modules/03-ci-cd-pipeline.md) | 30 min | CI/CD as a practice (`Build -> Test -> Deploy`), comparing `.github/workflows/ci-cd.yml` & `Jenkinsfile`, stage gating (`needs:`), deliberately tripping `failing-test` gate & reading failure logs |
| 4 | [Capstone: Opening Night & Incident Triage](../course/modules/04-capstone.md) | 20 min + Ext. | End-to-end verification, 4-fault triage (`bad-image`, `selector-mismatch`, `bad-probe`, `failing-test`), candidate-driven live demo, `"why did you do it this way?"` defense, peer review, teardown, PM Self-Test & Exit Gate |

---

## Supporting Reference Docs
- [Student Guide](student-guide.md) — Plain-English intro, laptop setup (Windows/Mac/Linux), `kubectl` card, PM Self-Test & Exit Gate
- [Instructor Guide](instructor-guide.md) — Pacing, demo runbook, misconceptions, Week 1 PM weekend handoff
- [Class-Day Quick Start](class-day-quickstart.md) — 5-minute pre-flight check before teaching
- [Kubernetes Manifests Reference](kubernetes-manifests.md) — Line-by-line guide to `k8s/configmap.yaml`, `deployment.yaml`, `service.yaml`, and `ingress.yaml`
- [Capstone Opening Night Runbook](capstone-opening-night.md) — Running-order template, observer checklist, peer review cards, teardown checks
- [Agent Prompts](agent-prompts.md) — Ready-to-paste prompts for Antigravity, Claude Code, ChatGPT, and Cursor
