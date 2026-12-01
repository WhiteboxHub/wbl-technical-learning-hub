# AWS Course Table of Contents & Syllabus Roadmap

Story Anchor: **The Rented Workshop**  
*(AWS = Industrial Estate, Regions = Cities, AZs = Independent Factory Halls, EC2 = Rented Workbench with a computer, S3 = Storage Lockers with unique tags, IAM = Badge Office, Root = Master key in safe, VPC = Walled compound with gates, EKS = Managed Kubernetes control team).*

---

## 1. Complete Hybrid Module Index (01–12)

| Module # | Module File | Topic Title | Core Focus & Verification |
|---|---|---|---|
| **01** | [`01-cloud-model-and-shared-responsibility.md`](file:///c:/Users/AI%20ML%20PC%20Ajmeer/Desktop/Course%20Restructure/wbl-technical-learning-hub/AWS/course/modules/01-cloud-model-and-shared-responsibility.md) | The Cloud Model, Shared Responsibility & Regions/AZs | Intro Promise, 3 Safety Rules, Regions & AZs, Security OF vs IN the Cloud |
| **02** | [`02-iam-least-privilege-and-security.md`](file:///c:/Users/AI%20ML%20PC%20Ajmeer/Desktop/Course%20Restructure/wbl-technical-learning-hub/AWS/course/modules/02-iam-least-privilege-and-security.md) | IAM: Users, Roles, Policies & Least Privilege | Badges over keys, line-by-line JSON policies, killing "key in code" misconception |
| **03** | [`03-ec2-compute-and-lifecycle.md`](file:///c:/Users/AI%20ML%20PC%20Ajmeer/Desktop/Course%20Restructure/wbl-technical-learning-hub/AWS/course/modules/03-ec2-compute-and-lifecycle.md) | EC2 Compute & Lifecycle (Launch, Connect, Stop, Terminate) | The Rented Workbench, Nitro hypervisors, SSH/SSM, Stop vs Terminate, EBS |
| **04** | [`04-s3-object-storage-and-access-control.md`](file:///c:/Users/AI%20ML%20PC%20Ajmeer/Desktop/Course%20Restructure/wbl-technical-learning-hub/AWS/course/modules/04-s3-object-storage-and-access-control.md) | Amazon S3 Object Storage & Access Control | Steel storage lockers, globally unique bucket names, objects, Block Public Access |
| **05** | [`05-vpc-in-one-diagram.md`](file:///c:/Users/AI%20ML%20PC%20Ajmeer/Desktop/Course%20Restructure/wbl-technical-learning-hub/AWS/course/modules/05-vpc-in-one-diagram.md) | VPC in One Diagram & Network Security | Walled perimeter in 1 diagram, Public/Private subnets, IGW, NAT, SGs vs NACLs |
| **06** | [`06-eks-placed-in-the-picture.md`](file:///c:/Users/AI%20ML%20PC%20Ajmeer/Desktop/Course%20Restructure/wbl-technical-learning-hub/AWS/course/modules/06-eks-placed-in-the-picture.md) | EKS Placed in the Picture (Managed Kubernetes Architecture) | "Friday's tool, tonight's map reference", AWS runs control plane, worker nodes |
| **07** | [`07-app-deployment-iam-ec2-s3.md`](file:///c:/Users/AI%20ML%20PC%20Ajmeer/Desktop/Course%20Restructure/wbl-technical-learning-hub/AWS/course/modules/07-app-deployment-iam-ec2-s3.md) | Centrepiece Lab: App Deployment (IAM + EC2 + S3) | Deploy simple app on EC2 with attached IAM Role reading/writing S3 without keys |
| **08** | [`08-cost-safety-and-teardown.md`](file:///c:/Users/AI%20ML%20PC%20Ajmeer/Desktop/Course%20Restructure/wbl-technical-learning-hub/AWS/course/modules/08-cost-safety-and-teardown.md) | Cost Management, Safety Rules & Teardown Protocol | Teardown as a skill, eliminating zombie assets (EIPs/EBS), billing alarms |
| **09** | [`09-alb-load-balancing-and-auto-scaling.md`](file:///c:/Users/AI%20ML%20PC%20Ajmeer/Desktop/Course%20Restructure/wbl-technical-learning-hub/AWS/course/modules/09-alb-load-balancing-and-auto-scaling.md) | High Availability: ALB & Auto Scaling Groups | Intake turntable, Layer 7 routing, Target Groups, dynamic CPU scale-out |
| **10** | [`10-managed-databases-rds-and-dynamodb.md`](file:///c:/Users/AI%20ML%20PC%20Ajmeer/Desktop/Course%20Restructure/wbl-technical-learning-hub/AWS/course/modules/10-managed-databases-rds-and-dynamodb.md) | Managed Databases: Amazon RDS & DynamoDB NoSQL | Relational Multi-AZ disaster recovery vs DynamoDB single-digit latency |
| **11** | [`11-cloud-observability-cloudwatch-and-cloudtrail.md`](file:///c:/Users/AI%20ML%20PC%20Ajmeer/Desktop/Course%20Restructure/wbl-technical-learning-hub/AWS/course/modules/11-cloud-observability-cloudwatch-and-cloudtrail.md) | Cloud Observability: CloudWatch & CloudTrail | Ceiling cameras (metrics/alarms) & forensic flight recorder (CloudTrail API audit) |
| **12** | [`12-capstone-and-incident-triage.md`](file:///c:/Users/AI%20ML%20PC%20Ajmeer/Desktop/Course%20Restructure/wbl-technical-learning-hub/AWS/course/modules/12-capstone-and-incident-triage.md) | Production Capstone: Multi-Tier Resilient System | Multi-tier app, 4 break/fix chaos drills, 5-stage zero-orphan teardown |

---

## 2. Pedagogical Progression

```
[ Layer 1: Foundations ]  → Module 01 (Cloud Model, Regions/AZs, Safety Rules)
          ↓
[ Layer 2: Identity ]     → Module 02 (IAM: Users, Roles, Policies, Badges over Keys)
          ↓
[ Layer 3: Compute & S3 ] → Module 03 (EC2 Lifecycle) & Module 04 (S3 Storage)
          ↓
[ Layer 4: Networking ]    → Module 05 (VPC in One Diagram)
          ↓
[ Layer 5: Modern Map ]   → Module 06 (EKS Placed in the Picture)
          ↓
[ Layer 6: Centrepiece ]  → Module 07 (App Deployment: IAM + EC2 + S3 Integration)
          ↓
[ Layer 7: Teardown ]     → Module 08 (Cost Management & Zero-Orphan Teardown)
          ↓
[ Layer 8: Production ]   → Module 09 (ALB/ASG), Module 10 (Databases), Module 11 (Observability)
          ↓
[ Layer 9: Exit Gate ]    → Module 12 (Capstone Architecture & Chaos Triage)
```
