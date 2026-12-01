# AWS Core & Architecture — The Rented Workshop

Running example: **The Rented Workshop — Secure, Scalable Cloud Architecture**.  
Story anchor: **The Rented Workshop** (AWS = Industrial estate, Regions = Cities, Availability Zones = Factory halls, EC2 = Rented workbench with a computer, S3 = Storage lockers with unique labels, IAM = Badge office with strict least-privilege rules, Root = Master key kept in the safe, VPC = Walled compound with security gates, EKS = Managed Kubernetes control team).

---

## 🚦 START HERE

| Role | Start File | What It Explains |
|---|---|---|
| **Instructors** | [**`INSTRUCTOR-START-HERE.md`**](file:///c:/Users/AI%20ML%20PC%20Ajmeer/Desktop/Course%20Restructure/wbl-technical-learning-hub/AWS/INSTRUCTOR-START-HERE.md) | Classroom setup, the 3-act story pacing (Intro, Topics, Conclusion), triggering live terminal demos, guided troubleshooting, and enforcing zero-orphan teardowns. |
| **Candidates / Learners** | [**`CANDIDATE-START-HERE.md`**](file:///c:/Users/AI%20ML%20PC%20Ajmeer/Desktop/Course%20Restructure/wbl-technical-learning-hub/AWS/CANDIDATE-START-HERE.md) | Workstation setup, credential safety rules, LocalStack zero-cost lab setup, `candidate-state.md` tracking, and the 2-hour evening AI tutor routine with `practice-aws`. |

---

## 🧭 Repository Structure

```
AWS/
├── INSTRUCTOR-START-HERE.md   # Primary guide for instructors
├── CANDIDATE-START-HERE.md    # Primary guide for candidates
├── candidate-state.md         # Pre-configured candidate progress & mastery tracker
├── instructor-steps.md        # Chronological classroom delivery timeline
├── README.md                  # Stack overview and quick-start summary
├── docker-compose.yml         # LocalStack + demo API for 100% free local cloud emulation
│
├── .agent/skills/             # The Behavioral Engine: 4 Operational Agent Skills
│   ├── teach-aws-class/       # In-class instructor co-pilot, beat pacer & live demo runner
│   ├── practice-aws/          # Post-class student tutor & 4-rung hint ladder coach
│   ├── setup-aws-class/       # Pre-flight environment verification & LocalStack health check
│   └── setup-candidate/       # Candidate workstation & dependency auditor
│
├── course/modules/            # The Content: 12 Standardized Curriculum Modules
│   ├── 01-cloud-model-and-shared-responsibility.md # The Cloud Model, Regions/AZs & Safety Rules
│   ├── 02-iam-least-privilege-and-security.md      # IAM Users, Roles, Policies & Least Privilege
│   ├── 03-ec2-compute-and-lifecycle.md             # EC2 Compute & Lifecycle (The Rented Workbench)
│   ├── 04-s3-object-storage-and-access-control.md  # Amazon S3 Buckets & Objects (Storage Lockers)
│   ├── 05-vpc-in-one-diagram.md                    # VPC in One Diagram (The Walled Compound)
│   ├── 06-eks-placed-in-the-picture.md             # EKS Placed in the Picture (Managed Kubernetes)
│   ├── 07-app-deployment-iam-ec2-s3.md             # Centrepiece Demo: App Deployment (IAM+EC2+S3)
│   ├── 08-cost-safety-and-teardown.md              # Cost Management & Zero-Orphan Teardown
│   ├── 09-alb-load-balancing-and-auto-scaling.md   # High Availability: ALB & Auto Scaling
│   ├── 10-managed-databases-rds-and-dynamodb.md    # Managed Databases: RDS & DynamoDB
│   ├── 11-cloud-observability-cloudwatch-and-cloudtrail.md # CloudWatch & CloudTrail
│   └── 12-capstone-and-incident-triage.md          # Multi-Tier Capstone & Break/Fix Triage
│
├── docs/                      # Reference documents, student state template & guides
│   ├── candidate-state-template.md # Student memory file template
│   ├── class-day-quickstart.md     # 5-minute pre-class cheat sheet
│   ├── instructor-guide.md         # Pedagogical guide & story anchors
│   ├── student-guide.md            # AWS CLI cheatsheet, IAM policies, and teardown SOP
│   └── course-toc.md               # Complete syllabus breakdown
│
├── app/                       # Live Python API using Boto3 + S3 integration
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app.py
│
└── scripts/                   # Automated orchestration & incident injection scripts
    ├── setup.sh & smoke.sh         # Stack lifecycle & 10-point assertion test
    ├── break.sh                    # Injects 4 live cloud fault modes (Scenarios 1-4)
    ├── fix.sh                      # Cleans faults and restores healthy baseline
    └── teardown.sh                 # 5-Stage Zero-Orphan Teardown
```

---

## ⚡ Quick Start: Start the Local Cloud Stack
You can run 100% of the hands-on labs locally without an AWS account using LocalStack!

```bash
# 1. Start LocalStack and test API
./scripts/setup.sh

# 2. Run automated smoke tests (creates IAM role, S3 bucket, uploads object, tests API)
./scripts/smoke.sh

# 3. Clean up everything locally
./scripts/teardown.sh
```

---

## 🛡️ Non-Negotiable Cloud Safety Rules
Every instructor states these out loud before any login or lab:
1. **Never use the root account** for daily operations or exercises.
2. **Never commit AWS credentials to Git** (enforce `.gitignore` and `git-secrets`).
3. **Always attach IAM Roles to compute** instead of passing long-lived access keys.
4. **Always verify teardown** at the end of every lab session to ensure zero orphan billing.
