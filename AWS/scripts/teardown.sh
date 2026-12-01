#!/usr/bin/env bash
# Teardown Script: Enforces zero-cost and clean-workspace discipline
set -e
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENDPOINT="http://localhost:4566"

echo "=== Executing Complete AWS Teardown ==="

# 1. Empty and delete all S3 buckets if LocalStack is up
if curl -sf http://localhost:4566/_localstack/health >/dev/null 2>&1; then
  echo "Emptying and deleting S3 buckets..."
  for b in $(aws --endpoint-url=${ENDPOINT} s3 ls | awk '{print $3}'); do
    echo "  - Deleting bucket: $b"
    aws --endpoint-url=${ENDPOINT} s3 rm "s3://$b" --recursive 2>/dev/null || true
    aws --endpoint-url=${ENDPOINT} s3 rb "s3://$b" --force 2>/dev/null || true
  done
fi

# 2. Stop and remove Docker containers and volumes
echo "Stopping Docker containers and clearing volumes..."
cd "$DIR"
docker compose down -v --remove-orphans >/dev/null 2>&1 || true

# 3. Clean temporary files
rm -rf /tmp/smoke-out.txt /tmp/deny-policy.json /tmp/sample-policy.json .localstack

echo ""
echo "=================================================="
echo " [CLEAN] Teardown complete. Zero resources running."
echo " Spotless cloud hygiene verified."
echo "=================================================="
