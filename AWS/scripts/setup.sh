#!/usr/bin/env bash
# Setup and bootstrap script for AWS Course LocalStack Lab
set -e
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$DIR"

echo "=== Initializing AWS Course Lab Environment ==="

# Check Docker is available
if ! docker info >/dev/null 2>&1; then
  echo "Error: Docker Desktop is not running. Please start Docker and try again."
  exit 1
fi

stop_stack() {
  echo "Tearing down AWS Lab stack..."
  docker compose down -v --remove-orphans >/dev/null 2>&1 || true
  echo "Stack stopped."
}

reset_stack() {
  echo "Resetting stack to clean baseline..."
  docker compose down -v --remove-orphans >/dev/null 2>&1 || true
  docker compose up --build -d
  wait_for_services
  "$DIR/scripts/smoke.sh"
}

wait_for_services() {
  echo "Waiting for LocalStack cloud endpoint at http://localhost:4566..."
  for i in $(seq 1 40); do
    if curl -sf http://localhost:4566/_localstack/health >/dev/null 2>&1; then
      echo "LocalStack cloud emulator is healthy!"
      break
    fi
    sleep 1
    if [ "$i" -eq 40 ]; then
      echo "Error: LocalStack did not start in time."
      docker compose logs localstack
      exit 1
    fi
  done

  echo "Waiting for AWS Demo API at http://localhost:8000/health..."
  for i in $(seq 1 30); do
    if curl -sf http://localhost:8000/health >/dev/null 2>&1; then
      echo "AWS Demo API is healthy!"
      return 0
    fi
    sleep 1
  done
  echo "Error: AWS Demo API did not become healthy in time."
  docker compose logs aws-demo-app
  exit 1
}

case "${1:-}" in
  --stop)
    stop_stack
    exit 0
    ;;
  --reset)
    reset_stack
    exit 0
    ;;
  *)
    echo "Starting AWS LocalStack & Application containers..."
    docker compose up --build -d
    wait_for_services

    # Pre-provision the default workshop bucket
    echo "Provisioning initial workshop S3 bucket..."
    aws --endpoint-url=http://localhost:4566 s3 mb s3://wbl-cloud-workshop-bucket 2>/dev/null || true

    echo ""
    echo "=================================================="
    echo " [READY] AWS Classroom Lab is Live!"
    echo " - LocalStack Gateway: http://localhost:4566"
    echo " - Cloud Demo App:     http://localhost:8000"
    echo " - App Documentation:  http://localhost:8000/docs"
    echo "=================================================="
    ;;
esac
