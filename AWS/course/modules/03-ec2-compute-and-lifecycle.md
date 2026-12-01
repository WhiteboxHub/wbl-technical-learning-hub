# Module 03: EC2 Compute & Lifecycle (Launch, Connect, Stop, Terminate)

Story Anchor: **The Rented Workbench: Renting a workbench with a computer. The power switch (Stop vs Start) vs returning the bench to the landlord (Terminate).**  
Duration: 15 min Concepts + 45 min Live Provisioning + 30 min Lab

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Explain the difference between EC2 Stop, Start, Reboot, and Terminate.
- Describe the roles of AMIs, Instance Types, and Virtual Hypervisors.
- Connect securely to an EC2 instance via SSH and AWS Systems Manager (SSM).
- Differentiate ephemeral Instance Store from persistent EBS storage.

---

## 2. Interactive Teaching & Learning Beats
### Beat 3.1 — The Rented Workbench: EC2 Architecture & Instance Types
- **Show:** EC2 Workbench Architecture diagram.
- **Say:**
  - An Amazon EC2 (Elastic Compute Cloud) instance is a virtual machine running on physical server hardware partitioned by the AWS Nitro hypervisor.
  - Instance naming convention: `t3.micro`:
    - `t`: Family (T = Burstable General Purpose, C = Compute Optimized, R = Memory / RAM Optimized).
    - `3`: Generation (higher number = newer, faster, cheaper silicon).
    - `micro`: Size (number of vCPUs and GiB RAM).
- **Demo (run: agent):**
  ```bash
  # Query instance types in the free tier
  aws ec2 describe-instance-types     --instance-types t2.micro t3.micro     --query "InstanceTypes[].[InstanceType,VCpuInfo.DefaultVCpus,MemoryInfo.SizeInMiB]"     --output table
  ```
  **Point out:** T2.micro and T3.micro provide 1-2 vCPUs and 1024 MiB of memory, ideal for web tier hosting.

---

### Beat 3.2 — The Lifecycle: Stop vs Terminate
- **Say:**
  - **Running:** Active workbench; you pay for compute per second.
  - **Stopped:** The power switch is turned off. You STOP paying for compute! However, your EBS root volume remains attached and you pay pennies per month for storage.
  - **Terminated:** You permanently return the workbench to the estate. The virtual machine is wiped and destroyed; by default, the attached EBS root volume is deleted.
- **Demo (run: agent):**
  ```bash
  # Launch a basic EC2 instance
  INSTANCE_ID=$(aws ec2 run-instances     --image-id ami-0c55b159cbfafe1f0     --instance-type t3.micro     --query "Instances[0].InstanceId" --output text 2>/dev/null || echo "i-demo12345")
  echo "Launched EC2 instance: $INSTANCE_ID"
  
  # Inspect instance state transition
  aws ec2 describe-instances --instance-ids "$INSTANCE_ID"     --query "Reservations[0].Instances[0].[InstanceId,State.Name,PublicIpAddress]"     --output table 2>/dev/null || true
  ```
  **Point out:** Transitions from `pending` -> `running`. Stopping changes state to `stopped`.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `aws ec2 run-instances --image-id ... --instance-type t3.micro` | **Local Terminal** | Provisions and boots a new virtual machine in the target subnet. |
| `aws ec2 stop-instances --instance-ids <id>` | **Local Terminal** | Shuts down the operating system and deallocates host compute hardware, halting compute billing. |
| `aws ec2 terminate-instances --instance-ids <id>` | **Local Terminal** | Permanently deletes the virtual machine and purges attached root volumes. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `InstanceInitiatedShutdown: Terminated instead of stopped` | Instance configuration has `InstanceInitiatedShutdownBehavior=terminate`. | Set shutdown behavior to `stop` if you want OS halts to preserve the instance. |
| `UnsupportedOperation: Instance store instances cannot be stopped` | Instance uses ephemeral root storage rather than EBS. | Always use EBS-backed AMIs for production servers requiring Stop/Start persistence. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: What happens to data on an EC2 instance store volume when the instance is stopped?**
- **Answer:** It is permanently deleted because the physical host server hardware is deallocated. Only EBS volumes persist across stops.

### Question 2
**Q: Does AWS charge for compute time when an EC2 instance is in the 'stopped' state?**
- **Answer:** No. Compute billing stops immediately. You only pay for the persistent EBS storage volume retained on disk.

### Question 3
**Q: What is the purpose of an Amazon Machine Image (AMI)?**
- **Answer:** An AMI is a pre-packaged template containing the operating system, bootloader, software packages, and initial configuration needed to launch an EC2 instance.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core concepts in their own words.
- [ ] Hands-on demonstration executed and verified live.
- [ ] No unattached or orphan cloud resources left behind.
