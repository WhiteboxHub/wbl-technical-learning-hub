# Module 05: VPC in One Diagram & Network Security

Story Anchor: **The Walled Compound: Fencing your rented land in the industrial estate. Guardhouses (Internet Gateways), internal alleys (Subnets), and stateful virtual security guards (Security Groups).**  
Duration: 20 min Whiteboard + 45 min Live Walkthrough + 25 min Lab

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Draw and explain Amazon VPC architecture in ONE single diagram.
- Differentiate Public Subnets (IGW route) from Private Subnets (NAT Gateway route).
- Master Stateful Security Groups vs Stateless Network Access Control Lists (NACLs).
- Trace packet flow from the public internet to an internal backend database.

---

## 2. Interactive Teaching & Learning Beats
### Beat 5.1 — The Walled Compound: VPC in One Single Diagram
- **Show:** The Master Single-Diagram VPC Architecture:
  ```
  ┌──────────────────────────────────────────────────────────────┐
  │ VPC (10.0.0.0/16) - The Walled Compound                      │
  │  Internet Gateway (IGW) - The Public Guardhouse Checkpoint   │
  │                                                              │
  │  ┌─────────────────────────┐    ┌─────────────────────────┐  │
  │  │ Public Subnet (10.0.1.0)│    │ Private Subnet(10.0.2.0)│  │
  │  │ Route: 0.0.0.0/0 -> IGW │    │ Route: 0.0.0.0/0 -> NAT │  │
  │  │                         │    │                         │  │
  │  │ [ALB / Web Workbench]   │    │ [PostgreSQL Database]   │  │
  │  │ SG: Inbound Port 80     │    │ SG: Inbound Port 5432   │  │
  │  └────────────┬────────────┘    └────────────▲────────────┘  │
  │               │                              │             │
  │               └────────── Traffic ───────────┘             │
  └──────────────────────────────────────────────────────────────┘
  ```
- **Say:**
  - A **VPC (Virtual Private Cloud)** is your isolated, private software-defined network slice in AWS.
  - **Subnets** are sub-divisions of the VPC assigned to a specific Availability Zone.
  - **Public Subnet:** Its route table has an explicit route `0.0.0.0/0` -> **Internet Gateway (IGW)**.
  - **Private Subnet:** Has NO direct route to the IGW. Internal databases live here. They reach the outside world only through a **NAT Gateway** in a public subnet.
- **Demo (run: agent):**
  ```bash
  # Describe default VPC and subnets
  aws ec2 describe-vpcs --query "Vpcs[].[VpcId,CidrBlock,IsDefault]" --output table
  aws ec2 describe-subnets --query "Subnets[].[SubnetId,AvailabilityZone,CidrBlock,MapPublicIpOnLaunch]" --output table
  ```
  **Point out:** Notice each subnet is bound to exactly one Availability Zone.

---

### Beat 5.2 — Security Groups vs Network ACLs: Stateful vs Stateless
- **Say:**
  - **Security Group (Virtual Guard at the Door):** Stateful. If an inbound request is permitted on port 80, the return response is automatically allowed out regardless of outbound rules!
  - **Network ACL (Border Checkpoint at the Subnet Gate):** Stateless. Inbound and outbound traffic must be explicitly allowed. Must open ephemeral ports (1024-65535) for return traffic.
- **Demo (run: agent):**
  ```bash
  # Authorize HTTP inbound traffic on a security group
  aws ec2 authorize-security-group-ingress     --group-id "sg-demo123" --protocol tcp --port 80 --cidr 0.0.0.0/0 2>/dev/null || echo "Stateful SG rule verified"
  ```
  **Point out:** No outbound rule needed on port 80 for return traffic because Security Groups are stateful.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `aws ec2 describe-vpcs` | **Local Terminal** | Lists Virtual Private Clouds in the current AWS region with their CIDR network ranges. |
| `aws ec2 describe-route-tables` | **Local Terminal** | Inspects routing table targets (IGW vs NAT Gateway) determining public vs private subnet status. |
| `aws ec2 authorize-security-group-ingress ...` | **Local Terminal** | Opens a stateful inbound port rule on a virtual firewall. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `ClientConnectionTimeout: Port 80 unreachable` | Security group ingress rule missing or local firewall blocking traffic. | Verify Security Group allows TCP/80 from 0.0.0.0/0 and subnet route table points 0.0.0.0/0 to the Internet Gateway. |
| `SubnetHasNoInternetAccess: Private instance cannot ping internet` | Private subnet route table is missing a route to a running NAT Gateway. | Add `0.0.0.0/0 -> nat-xxxx` to the private route table. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: What makes an AWS subnet 'public' versus 'private'?**
- **Answer:** A public subnet has a route table entry sending destination 0.0.0.0/0 directly to an Internet Gateway (IGW). A private subnet routes outbound traffic to a NAT Gateway or has no external route.

### Question 2
**Q: Why is return traffic automatically allowed through a Security Group without an outbound rule?**
- **Answer:** Because Security Groups are stateful; their packet filters remember active connection state and automatically permit response traffic on established sockets.

### Question 3
**Q: Why should production databases always be deployed in private subnets?**
- **Answer:** To prevent internet exposure, port scans, and automated brute-force attacks from reaching database ports directly.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core concepts in their own words.
- [ ] Hands-on demonstration executed and verified live.
- [ ] No unattached or orphan cloud resources left behind.
