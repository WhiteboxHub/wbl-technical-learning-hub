#!/usr/bin/env bash
# Fault Injection Script for AWS Incident Triage
# Injects realistic cloud misconfigurations for student debugging
set -e
ENDPOINT="http://localhost:4566"
BUCKET="wbl-cloud-workshop-bucket"
FAULT="${1:-1}"

echo "=== Injecting Cloud Incident Fault ${FAULT} ==="

case "$FAULT" in
  1)
    echo "Fault 1: Simulating Security Group / Network Port Block..."
    echo "Blocking network access to Demo App..."
    docker pause aws_demo_app 2>/dev/null || true
    echo "Symptom: Connection to http://localhost:8000 hangs or times out."
    echo "Troubleshooting question: Is this an application crash, or a network firewall drop?"
    ;;
  2)
    echo "Fault 2: Simulating S3 Bucket Permission Lockout (AccessDenied)..."
    echo "Applying restrictive bucket policy blocking PutObject..."
    cat << 'EOF' > /tmp/deny-policy.json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "DenyAllWrites",
      "Effect": "Deny",
      "Principal": "*",
      "Action": "s3:PutObject",
      "Resource": "arn:aws:s3:::wbl-cloud-workshop-bucket/*"
    }
  ]
}
EOF
    aws --endpoint-url=${ENDPOINT} s3api put-bucket-policy --bucket "${BUCKET}" --policy file:///tmp/deny-policy.json 2>/dev/null || true
    echo "Symptom: App uploads fail with HTTP 403 Forbidden / AccessDenied."
    ;;
  3)
    echo "Fault 3: Simulating Deleted Bucket (NoSuchBucket)..."
    echo "Removing the target workshop bucket..."
    aws --endpoint-url=${ENDPOINT} s3 rb "s3://${BUCKET}" --force 2>/dev/null || true
    echo "Symptom: App fails with NoSuchBucket exception."
    ;;
  4)
    echo "Fault 4: Simulating Leaked Credential Anti-Pattern..."
    echo "Simulating invalid static credentials override..."
    docker exec aws_demo_app sh -c "export AWS_ACCESS_KEY_ID=INVALID_KEY && export AWS_SECRET_ACCESS_KEY=INVALID_SECRET" 2>/dev/null || true
    echo "Symptom: SignatureDoesNotMatch / InvalidAccessKeyId."
    ;;
  *)
    echo "Usage: ./scripts/break.sh [1|2|3|4]"
    echo "  1: Network / Security Group freeze"
    echo "  2: S3 IAM / Bucket policy AccessDenied"
    echo "  3: Target bucket deleted (NoSuchBucket)"
    echo "  4: Invalid credential injection"
    exit 1
    ;;
esac
