# AWS Cloud Architecture: Student Reference Guide

This document is your reference manual for AWS commands, IAM policy structures, security rules, and the standard teardown procedure.

---

## 1. Golden Cloud Security Rules

1. **Root Account is Off-Limits:** Never create access keys for root. Enable MFA immediately and lock root credentials away.
2. **Zero Keys in Git:** Never store `aws_access_key_id` or `aws_secret_access_key` in any Python file, YAML config, or Git commit.
3. **Use IAM Roles for Compute:** When an EC2 instance, Lambda function, or EKS Pod needs AWS access, attach an **IAM Role** (Instance Profile / IRSA). The AWS SDK automatically fetches rotated temporary credentials.
4. **Least Privilege Always:** Specify explicit actions (`s3:GetObject`, `s3:PutObject`) rather than wildcards (`s3:*`).
5. **Clean as You Go:** Always run teardown at the end of every lab session.

---

## 2. Essential AWS CLI Commands

### IAM
```bash
# List IAM roles
aws iam list-roles --query "Roles[].RoleName" --output table

# Get IAM policy details
aws iam get-policy --policy-arn arn:aws:iam::aws:policy/AmazonS3ReadOnlyAccess
```

### EC2
```bash
# List running EC2 instances
aws ec2 describe-instances \
  --filters "Name=instance-state-name,Values=running" \
  --query "Reservations[].Instances[].[InstanceId,InstanceType,PublicIpAddress]" \
  --output table

# Stop an instance
aws ec2 stop-instances --instance-ids i-xxxxxxxxx

# Terminate an instance
aws ec2 terminate-instances --instance-ids i-xxxxxxxxx
```

### S3
```bash
# List all buckets
aws s3 ls

# Create a bucket (region constraint required outside us-east-1)
aws s3 mb s3://my-unique-bucket-name-wbl-2026

# Copy a file to S3
aws s3 cp app.py s3://my-unique-bucket-name-wbl-2026/app.py

# Empty a bucket completely
aws s3 rm s3://my-unique-bucket-name-wbl-2026 --recursive

# Delete an empty bucket
aws s3 rb s3://my-unique-bucket-name-wbl-2026
```

---

## 3. Standard IAM Policy Anatomy

Every AWS IAM policy is a JSON document:
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowS3ReadWriteWorkshopBucket",
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject",
        "s3:ListBucket"
      ],
      "Resource": [
        "arn:aws:s3:::wbl-cloud-workshop-bucket",
        "arn:aws:s3:::wbl-cloud-workshop-bucket/*"
      ]
    }
  ]
}
```

---

## 4. End-of-Lab Teardown Checklist (SOP)

Before closing your laptop each day:
1. [ ] **EC2 Instances:** Terminate any lab instances (`aws ec2 terminate-instances`).
2. [ ] **Elastic IPs:** Release any unattached Elastic IPs (AWS bills for unused IPs!).
3. [ ] **S3 Buckets:** Empty and delete test buckets.
4. [ ] **Load Balancers & NAT Gateways:** Delete any ALBs or NAT Gateways created during networking exercises (these incur hourly charges).
5. [ ] **Billing Verification:** Check AWS Cost Explorer or CloudWatch billing metrics.
