#!/usr/bin/env bash
# Local 3-stage CI/CD pipeline simulation matching .github/workflows/ci-cd.yml & Jenkinsfile:
#   Stage 1: Build (Docker image or Python syntax check)
#   Stage 2: Test (pytest taste-test gate — failure stops Stage 3)
#   Stage 3: Deploy (kubectl apply + rollout, or dry-run validation if no cluster is active)
set -euo pipefail
cd "$(dirname "$0")/.."

echo "=== STAGE 1: BUILD ==="
if command -v docker >/dev/null 2>&1 && docker info >/dev/null 2>&1; then
  docker build -t restaurant-api:dev .
else
  echo "Docker daemon not running; compiling Python bytecode as local build check..."
  python -m compileall -q app tests
fi

echo "=== STAGE 2: TEST (TASTE-TEST GATE) ==="
if ! pytest -v; then
  echo ""
  echo "PIPELINE ABORTED AT TEST STAGE: Deploy skipped so broken code never reaches users."
  exit 1
fi

echo "=== STAGE 3: DEPLOY ==="
if command -v kubectl >/dev/null 2>&1 && kubectl cluster-info >/dev/null 2>&1; then
  ./scripts/deploy-local.sh restaurant-api:dev
else
  echo "No live cluster active; validating Kubernetes manifest YAML structure locally..."
  python -c "import pathlib, yaml; [print('YAML OK:', p.as_posix(), '->', d['kind'], d['metadata']['name']) for p in sorted(pathlib.Path('k8s').glob('*.yaml')) for d in [yaml.safe_load(p.read_text(encoding='utf-8'))] if d.get('apiVersion') and d.get('kind') and d['metadata']['name']]"
fi

echo "PIPELINE SUCCEEDED: Build -> Test -> Deploy complete."
