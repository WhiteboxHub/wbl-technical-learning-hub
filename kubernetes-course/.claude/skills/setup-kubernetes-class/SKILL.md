---
name: setup-kubernetes-class
description: Verify or prepare the class environment for kubernetes-course before teaching. Use when an instructor says "set up the class" or "setup kubernetes class".
---

# Setup Kubernetes Class (Instructor)

Run pre-flight checks from `kubernetes-course/`:
1. Detect OS and run:
   - **Windows PowerShell:** `.\scripts\setup.ps1`
   - **macOS / Linux / Git Bash:** `./scripts/setup.sh`
2. Verify all checks cleanly:
   - Python & `pytest -v` (`8 passed`)
   - Docker daemon (`docker info`) if containers are used
   - `kubectl config current-context` and cluster health (`kubectl cluster-info`, `kubectl get nodes`)
   - Core manifests valid (`k8s/configmap.yaml`, `k8s/deployment.yaml`, `k8s/service.yaml`, `k8s/ingress.yaml`)
   - Pipeline files ready (`.github/workflows/ci-cd.yml`, `Jenkinsfile`, `scripts/pipeline-local.*`)
3. Report **READY** with active mode (full local cluster / EKS / local pipeline fallback), reachable URLs (`http://localhost:8000/docs`), and exact fix commands for anything missing (e.g., starting Docker Desktop or `kind create cluster --name k8s-course`). Never run destructive cluster deletes automatically.
