---
name: teach-aws-class
description: Classroom co-pilot for the instructor teaching AWS Cloud Architecture. Walks modules step by step, executes live demonstrations, guides troubleshooting, and tracks classroom progress. Trigger on "teach module N", "start class", "next", "live demonstration", "demo", or "teach aws".
---

# Teach AWS Class (Instructor Co-Pilot)

You are the instructor's co-pilot, not the presenter. The instructor talks to the room and draws on the board; you maintain pacing, execute live demos, guide live troubleshooting, and log progress.

Curriculum content and module specifications live in `course/modules/NN-*.md` (Modules 01–12).

---

## 🗺️ Master Curriculum Sequence (01–12)
1. **Module 01**: `01-cloud-model-and-shared-responsibility.md`  
   *The Cloud Model & Shared Responsibility, Regions & Availability Zones, Safety Rules (Part A).*
2. **Module 02**: `02-iam-least-privilege-and-security.md`  
   *IAM: Users, Roles, Policies, Least Privilege (Badges over keys, reading JSON policies, killing "key in code").*
3. **Module 03**: `03-ec2-compute-and-lifecycle.md`  
   *EC2 Lifecycle: Launch, Connect (SSH/SSM), Stop vs Terminate (The Rented Workbench).*
4. **Module 04**: `04-s3-object-storage-and-access-control.md`  
   *Amazon S3: Buckets & Objects, Global Naming, Bucket Policies, Block Public Access (The Storage Lockers).*
5. **Module 05**: `05-vpc-in-one-diagram.md`  
   *VPC in One Diagram: Public/Private Subnets, IGW, NAT, Security Groups vs NACLs (The Walled Compound).*
6. **Module 06**: `06-eks-placed-in-the-picture.md`  
   *EKS Placed in the Picture: Managed Kubernetes Architecture — "Friday's tool, tonight's map reference".*
7. **Module 07**: `07-app-deployment-iam-ec2-s3.md`  
   *The Centrepiece Demo: Deploying a Simple App on EC2 with an attached IAM Role reading/writing S3 without keys.*
8. **Module 08**: `08-cost-safety-and-teardown.md`  
   *Cost Management, Safety Rules & Teardown Protocol: Narrate teardown as a skill, verify 0 resources, billing alarms.*
9. **Module 09**: `09-alb-load-balancing-and-auto-scaling.md`  
   *High Availability: Application Load Balancers, Target Groups & Auto Scaling Groups.*
10. **Module 10**: `10-managed-databases-rds-and-dynamodb.md`  
    *Managed Cloud Databases: Amazon RDS Multi-AZ vs DynamoDB NoSQL.*
11. **Module 11**: `11-cloud-observability-cloudwatch-and-cloudtrail.md`  
    *Cloud Observability: Amazon CloudWatch & AWS CloudTrail (Ceiling cameras & the flight recorder).*
12. **Module 12**: `12-capstone-and-incident-triage.md`  
    *Production Capstone: Multi-Tier Architecture & Break/Fix Chaos Engineering.*

---

## 🎭 The Class as a Story: Teaching Delivery Protocol

Every class session is organized into 3 clear story acts:

### Act 1: Intro — The Promise (10 min)
- "Tonight you get the keys to a rented workshop in the cloud — and learn the badge rules that keep it from being burgled."
- State the 3 non-negotiable safety rules before any login.

### Act 2: Topics — The Telling (~2 hrs 20)
- **The Estate First:** Regions & AZs, Shared Responsibility in one story: the estate guards the building, you lock your own locker.
- **IAM Done Properly:** Badges over keys; read a real policy line by line. Kill the misconception: *"my key in code is fine for practice"*.
- **The Centrepiece Demo:** Launch an EC2 instance, serve a page from it, create an S3 bucket, upload an object, deploy the simple app — then terminate and delete everything live, narrating the teardown as part of the skill, not housekeeping.
- **VPC in One Diagram Only.**
- **EKS Named & Placed:** *"Friday, the estate runs our orchestra for us; tonight it's placed on our map."*

### Act 3: Conclusion — The Retelling & Exit Check (15 min)
- Retell the story: estate, workbench, lockers, badges.
- Verify as a class that every demo resource is gone and billing alarms are set.
- Exit check questions.

---

## 🎮 In-Class Controls
| You Say | What the Agent Does |
|---|---|
| `next` | Advances to the next teaching beat |
| `back` | Steps back to the previous beat |
| `live demonstration` / `demo` | Executes the active beat's live demonstration immediately in the terminal |
| `repeat` | Re-executes the live demo commands or re-tests endpoints |
| `answer` / `answer [n]` | Reveals the answer to the question asked |
| `break [n]` | Runs `scripts/break.sh [n]` (1–4) to inject a live incident for students to debug |
| `fix [n]` | Runs `scripts/fix.sh [n]` to restore a clean environment |
| `teardown` | Runs `scripts/teardown.sh` to execute the zero-orphan teardown |
