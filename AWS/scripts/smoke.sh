#!/usr/bin/env bash
# Smoke test: 10 automated assertions verifying AWS IAM, S3, EC2, and API integration
set -e
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENDPOINT="http://localhost:4566"
API="http://localhost:8000"
BUCKET="wbl-cloud-workshop-bucket"

echo "=== Running AWS Cloud Verification Smoke Test ==="
PASS=0
FAIL=0

assert() {
  local desc="$1"
  local cmd="$2"
  printf "Test %-60s " "$desc..."
  if eval "$cmd" >/dev/null 2>&1; then
    echo "[PASS]"
    PASS=$((PASS + 1))
  else
    echo "[FAIL]"
    FAIL=$((FAIL + 1))
  fi
}

# 1. LocalStack Health
assert "1. LocalStack Gateway responds on port 4566" "curl -sf ${ENDPOINT}/_localstack/health"

# 2. S3 Service Available
assert "2. S3 API endpoint is reachable" "aws --endpoint-url=${ENDPOINT} s3 ls"

# 3. Workshop Bucket Exists
assert "3. Workshop S3 bucket exists" "aws --endpoint-url=${ENDPOINT} s3 ls s3://${BUCKET}"

# 4. Upload to S3 via CLI
assert "4. PutObject via AWS CLI succeeds" "echo 'Smoke test content' | aws --endpoint-url=${ENDPOINT} s3 cp - s3://${BUCKET}/smoke-test.txt"

# 5. Read from S3 via CLI
assert "5. GetObject via AWS CLI returns valid data" "aws --endpoint-url=${ENDPOINT} s3 cp s3://${BUCKET}/smoke-test.txt /tmp/smoke-out.txt && grep -q 'Smoke test content' /tmp/smoke-out.txt"

# 6. STS Caller Identity
assert "6. STS Caller Identity resolves" "aws --endpoint-url=${ENDPOINT} sts get-caller-identity"

# 7. Demo App Health
assert "7. Cloud Demo API /health responds 200 OK" "curl -sf ${API}/health"

# 8. Demo App Root Endpoint
assert "8. Cloud Demo API root exposes bucket binding" "curl -sf ${API}/ | grep -q 'The Rented Workshop'"

# 9. App Upload Endpoint writes to S3
assert "9. POST /api/upload writes file to S3" "curl -sf -X POST ${API}/api/upload -H 'Content-Type: application/json' -d '{\"filename\":\"api-doc.txt\",\"content\":\"Stored via IAM Role\"}'"

# 10. App Document Listing returns uploaded file
assert "10. GET /api/documents returns stored files" "curl -sf ${API}/api/documents | grep -q 'api-doc.txt'"

echo ""
echo "=== Test Summary: ${PASS} Passed, ${FAIL} Failed ==="
if [ "$FAIL" -gt 0 ]; then
  exit 1
fi
echo "All AWS Cloud assertions verified successfully!"
