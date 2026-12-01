#!/usr/bin/env bash
# Repair Script: Restores AWS lab to clean, healthy baseline
set -e
ENDPOINT="http://localhost:4566"
BUCKET="wbl-cloud-workshop-bucket"

echo "=== Restoring AWS Lab to Healthy Baseline ==="

# 1. Unpause app if paused
docker unpause aws_demo_app 2>/dev/null || true

# 2. Re-create S3 bucket if deleted
aws --endpoint-url=${ENDPOINT} s3 mb "s3://${BUCKET}" 2>/dev/null || true

# 3. Delete any deny policies on bucket
aws --endpoint-url=${ENDPOINT} s3api delete-bucket-policy --bucket "${BUCKET}" 2>/dev/null || true

# 4. Restart container to clear bad env overrides
docker compose restart aws-demo-app >/dev/null 2>&1

# 5. Run smoke verification
sleep 2
echo "Verifying restored state..."
./scripts/smoke.sh

echo "Environment restored to 100% healthy state!"
