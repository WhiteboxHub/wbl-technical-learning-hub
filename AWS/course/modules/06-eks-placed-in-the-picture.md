# Module 06: EKS Placed in the Picture (Managed Kubernetes Architecture)

Story Anchor: **The Orchestra & The Crates: 'Friday's tool, tonight's map reference'. AWS manages the Kubernetes control conductor; we provide the worker benches.**  
Duration: 15 min Map Placement + 45 min Architecture Walkthrough + 20 min Q&A

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Place Amazon EKS correctly on the cloud architecture map: 'AWS runs the Kubernetes control side'.
- Differentiate Virtual Machines (EC2) from Containers (Docker) and Container Orchestration (EKS).
- Explain the division of responsibility between the EKS Managed Control Plane and Worker Node Groups.
- Understand IRSA (IAM Roles for Service Accounts) for containerized least-privilege security.

---

## 2. Interactive Teaching & Learning Beats
### Beat 6.1 — Placing EKS on Tonight's Map: "Friday's Tool, Tonight's Reference"
- **Show:** The Cloud Evolution Spectrum: Bare Metal -> EC2 Virtual Machines -> Docker Containers -> Amazon EKS.
- **Say:**
  - "Tonight's goal is not mastering Kubernetes YAML; tonight is placing EKS on your mental map so you understand where it lives in enterprise architecture."
  - An EC2 instance is a whole rented workbench. A Docker container is a standardized shipping crate that runs on that workbench.
  - When you have 500 shipping crates running across 50 workbenches, humans cannot manage them manually. You need an automated conductor: **Kubernetes**.
  - **What EKS is in one sentence:** "AWS manages the Kubernetes control side (the API server, etcd database, scheduler) across 3 AZs; we supply the worker workbenches (EC2 or serverless Fargate)."
- **Demo (run: agent):**
  ```bash
  # Check if EKS clusters exist in the account
  aws eks list-clusters --query "clusters" --output text 2>/dev/null || echo "No active EKS clusters - managed control plane on standby."
  ```
  **Point out:** EKS control planes are highly available, self-healing, and automatically provisioned across multiple AZs by AWS.

---

### Beat 6.2 — Containers vs VMs & IAM Pod Identity (IRSA)
- **Say:**
  - VMs virtualize hardware (each VM has its own heavy Linux kernel); Containers virtualize the operating system (containers share the host kernel, booting in 100ms).
  - How do containers talk to AWS services? **IRSA (IAM Roles for Service Accounts)**.
  - Rather than giving the entire EC2 host access to S3, we assign an IAM role directly to the specific container pod!

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `aws eks list-clusters` | **Local Terminal** | Lists active managed Kubernetes clusters in the AWS account. |
| `aws eks describe-cluster --name <cluster>` | **Local Terminal** | Inspects Kubernetes API server endpoint and control plane VPC configuration. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `ResourceNotFoundException: Cluster not found` | No EKS cluster exists in the current region. | Normal for Day 1; EKS is introduced conceptually here before the deep container labs on Day 4/5. |
| `AccessDenied: User not mapped in aws-auth ConfigMap` | IAM user is not mapped to Kubernetes RBAC cluster roles. | Update the `aws-auth` ConfigMap or EKS Access Entries to grant cluster administrator access. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: What does AWS manage versus what does the customer manage in Amazon EKS?**
- **Answer:** AWS manages the Kubernetes Control Plane (API server, etcd database, scheduler) across multiple AZs. The customer manages the worker nodes, pod definitions, and containerized applications.

### Question 2
**Q: Why is running Docker containers on EKS more scalable than running applications directly on raw EC2 instances?**
- **Answer:** Containers pack multiple isolated processes onto single hosts with instant start-up times, automated rolling updates, and self-healing pod scheduling.

### Question 3
**Q: What is IRSA (IAM Roles for Service Accounts)?**
- **Answer:** A feature that allows individual Kubernetes pods to assume specific AWS IAM roles via OpenID Connect (OIDC), ensuring least-privilege access at the container level rather than the whole node.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core concepts in their own words.
- [ ] Hands-on demonstration executed and verified live.
- [ ] No unattached or orphan cloud resources left behind.
