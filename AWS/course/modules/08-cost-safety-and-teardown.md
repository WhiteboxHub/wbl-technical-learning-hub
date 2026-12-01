# Module 08: Cost Management, Safety Rules & Teardown Protocol

Story Anchor: **The Handover & Packing Day: Narrating the teardown as a core skill, not housekeeping. Verifying zero orphan billing assets and setting tripwires.**  
Duration: 15 min Concepts + 45 min Teardown Walkthrough + 15 min Audit Check

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Narrate and execute complete cloud resource teardown as an essential engineering discipline.
- Identify and eliminate zombie billing assets: unattached Elastic IPs, available EBS volumes, and idle NAT Gateways.
- Configure AWS Budgets and zero-dollar CloudWatch billing alarms.
- Perform a 5-point independent CLI audit to confirm pristine account status.

---

## 2. Interactive Teaching & Learning Beats
### Beat 8.1 — Teardown as an Engineering Skill, Not Housekeeping
- **Say:**
  - "In cloud engineering, leaving resources running after a lab isn't 'forgetfulness' — it's an operational failure that costs real money."
  - When your lease at the rented workshop ends, the landlord bills you for every minute equipment is left on the floor.
  - An unattached Elastic IP costs \$0.005/hour (\$3.60/month). An unattached 100 GB EBS volume costs \$10.00/month. A forgotten NAT Gateway costs \$32.00/month!
- **Demo (run: agent):**
  ```bash
  # Execute automated zero-orphan teardown
  ./scripts/teardown.sh
  ```
  **Point out:** Watch the script systematically delete in reverse dependency order: ALB -> ASG -> EC2 -> S3 -> Gateways -> VPC.

---

### Beat 8.2 — The 5-Point Zero-Orphan Verification Audit
- **Say:**
  - Never take a teardown script's word for it. Always run an independent CLI audit.
- **Demo (run: agent):**
  ```bash
  # 1. Verify 0 running EC2 instances
  aws ec2 describe-instances --filters "Name=instance-state-name,Values=running,pending" --query "Reservations[].Instances[].InstanceId" --output text
  
  # 2. Verify 0 unattached EBS volumes
  aws ec2 describe-volumes --filters "Name=status,Values=available" --query "Volumes[].VolumeId" --output text
  
  # 3. Verify 0 idle Elastic IPs
  aws ec2 describe-addresses --query "Addresses[?AssociationId==null].PublicIp" --output text
  ```
  **Point out:** Output is empty or None. Zero billing liability confirmed.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `./scripts/teardown.sh` | **Local Terminal** | Executes strict dependency-ordered deletion of all lab resources. |
| `aws ec2 describe-volumes --filters Name=status,Values=available` | **Local Terminal** | Finds orphaned unattached EBS volumes accumulating gigabyte-month charges. |
| `aws ec2 describe-addresses --query Addresses[?AssociationId==null]` | **Local Terminal** | Audits unassociated Elastic IP addresses incurring hourly idle penalties. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `DependencyViolation: Cannot delete VPC` | A network interface or gateway is still attached in the VPC. | Delete the Load Balancer, NAT Gateway, or EC2 instance first to free the attached ENI. |
| `BucketNotEmpty: The bucket you are attempting to delete is not empty` | Objects or version delete markers still exist in the S3 bucket. | Run `aws s3 rm s3://<bucket> --recursive` then delete the bucket. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: Why does AWS charge for an Elastic IP address when it is NOT attached to a running instance?**
- **Answer:** IPv4 addresses are scarce public resources. AWS charges an idle penalty fee to discourage customers from hoarding public IP addresses without using them.

### Question 2
**Q: In what order must a VPC and its sub-resources be deleted to avoid dependency errors?**
- **Answer:** 1. Public Load Balancers/Gateways, 2. EC2 Instances & ASGs, 3. NAT Gateways, 4. Subnets, 5. Route Tables & Security Groups, 6. VPC.

### Question 3
**Q: What is the difference between AWS Budgets and CloudWatch Billing Alarms?**
- **Answer:** AWS Budgets allows setting custom cost and usage limits with forecasting and automated action triggers; CloudWatch Billing Alarms monitor estimated total charges and send SNS notifications when thresholds are crossed.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core concepts in their own words.
- [ ] Hands-on demonstration executed and verified live.
- [ ] No unattached or orphan cloud resources left behind.
