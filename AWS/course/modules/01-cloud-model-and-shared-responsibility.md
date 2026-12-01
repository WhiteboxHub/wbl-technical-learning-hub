# Module 01: The Cloud Model, Shared Responsibility, Regions & Availability Zones

Story Anchor: **The Rented Workshop: Tonight you get the keys to a rented workshop in the cloud - and learn the badge rules that keep it from being burgled.**  
Duration: 10 min Intro + 80 min Telling + 15 min Exit Check

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Explain Regions, Availability Zones, and the AWS Global Infrastructure in plain words.
- Clearly distinguish between 'Security OF the Cloud' (AWS) and 'Security IN the Cloud' (Customer).
- State the 3 non-negotiable Cloud Safety Rules before touching any cloud console.
- Verify identity and region configuration without physical hardware.

---

## 2. Interactive Teaching & Learning Beats
### Beat 1.1 — Intro: The Promise & The Safety Rules (10 min)
- **Show:** Whiteboard / Diagram (The Empty Warehouse vs The Rented Industrial Estate).
- **Say:**
  - "Tonight you get the keys to a rented workshop in the cloud — and learn the badge rules that keep it from being burgled."
  - In traditional IT, buying a physical server takes 6 months of CapEx, leasing real estate, running cooling, and replacing blown power supplies.
  - In cloud computing, you rent computing capacity by the second (OpEx). Servers are cattle, not pets with names.
  - **The 3 Non-Negotiable Cloud Safety Rules (Part A):**
    1. Never use the root account for daily work or lab exercises.
    2. Never commit AWS access keys to Git repositories.
    3. Always clean up and verify teardown at the end of class so you never get a surprise bill.
- **Demo (run: agent):**
  ```bash
  # Check active AWS identity - verify who you are in the global cloud fabric
  aws sts get-caller-identity
  ```
  **Point out:** Account ID, UserId, and ARN. Notice there is no physical hardware in front of you, yet you are authenticated into AWS global infrastructure.
- **Ask:**
  - Q: Why is hardcoding an AWS secret key into a GitHub repository catastrophic?
  - A: Automated credential scrapers scan GitHub in seconds, deploy cryptocurrency mining instances, and can rack up thousands of dollars in debt within an hour.
- **Done when:** Candidates can state the 3 safety rules out loud.

---

### Beat 1.2 — The Estate: Regions & Availability Zones
- **Show:** Global Infrastructure Map (Regions vs. AZs).
- **Say:**
  - AWS is an international industrial estate operating in dozens of cities worldwide called **Regions** (e.g., `us-east-1` N. Virginia, `eu-central-1` Frankfurt).
  - Inside each Region, AWS builds multiple distinct physical campuses called **Availability Zones (AZs)** (e.g., `us-east-1a`, `us-east-1b`).
  - Each AZ is one or more separate physical data center buildings with isolated backup generators, separate power feeds, independent cooling, and redundant high-speed fiber uplinks.
  - If a flood or backhoe cuts the fiber in `us-east-1a`, your application in `us-east-1b` continues running without interruption.
- **Demo (run: agent):**
  ```bash
  # List all Availability Zones in the current region
  aws ec2 describe-availability-zones --region us-east-1     --query "AvailabilityZones[?State=='available'].[ZoneName,ZoneId]"     --output table
  ```
  **Point out:** Multiple isolated fault domains within a single geographic region connected by single-digit millisecond latency links.
- **Ask:**
  - Q: Why doesn't AWS put all servers for a city into one single massive data center?
  - A: Single point of failure: a power grid outage, flood, or fire would take down the entire city's operations.
- **Done when:** Candidates can explain why high availability requires deploying across at least 2 AZs.

---

### Beat 1.3 — The Shared Responsibility Model: Estate vs Locker
- **Show:** The Shared Responsibility Dividing Line diagram.
- **Say:**
  - The core analogy: "The estate landlord guards the building perimeter and patches the roof; you lock your own locker and check who enters your room."
  - **Security OF the Cloud (AWS owns):** Physical facilities, biometric access to server cages, hypervisors, server hardware decommissioning, physical network cabling.
  - **Security IN the Cloud (Customer owns):** Guest OS patches, application software, firewall/Security Group ingress rules, IAM user access, database encryption, customer data backups.
  - If a hacker accesses your database because you opened port 5432 to `0.0.0.0/0`, AWS did not fail — **you failed your half of the shared responsibility contract**.
- **Demo (run: agent):**
  ```bash
  # Inspect security group inbound rules: who is allowed in?
  aws ec2 describe-security-groups     --query "SecurityGroups[].[GroupName,GroupId,IpPermissions]"     --output table
  ```
  **Point out:** AWS provides the firewall infrastructure, but you are 100% responsible for configuring which IPs and ports are permitted.
- **Ask:**
  - Q: If an unpatched operating system kernel on an EC2 instance is breached, whose responsibility was it under the Shared Responsibility Model?
  - A: The customer's responsibility (Security IN the Cloud).
- **Done when:** Candidates can state where AWS's responsibility ends and the customer's begins.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `aws sts get-caller-identity` | **Local Terminal** | Validates active AWS credentials and returns Account ID and IAM identity without touching physical hardware. |
| `aws ec2 describe-availability-zones --region us-east-1` | **Local Terminal** | Queries AWS global infrastructure to list physically isolated Availability Zones in the target region. |
| `aws ec2 describe-security-groups` | **Local Terminal** | Examines customer-configured virtual firewall rules, demonstrating Security IN the Cloud. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `NoCredentialsError: Unable to locate credentials` | AWS CLI cannot find credentials in environment variables or ~/.aws/credentials. | Run `aws configure` or export AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY. |
| `UnauthorizedOperation: You are not authorized` | IAM user or role lacks permissions to describe AZs. | Attach `arn:aws:iam::aws:policy/AmazonEC2ReadOnlyAccess` to the calling identity. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: What is the difference between an AWS Region and an Availability Zone?**
- **Answer:** A Region is a separate geographic location/city (e.g. us-east-1). An Availability Zone is one or more discrete, physically separated data centers within that Region with redundant power, networking, and cooling.

### Question 2
**Q: Under the Shared Responsibility Model, who is responsible for encrypting customer data at rest inside an S3 bucket?**
- **Answer:** The customer is responsible for requesting encryption and configuring bucket policies; AWS is responsible for maintaining the physical disk drives and hardware encryption accelerators.

### Question 3
**Q: Why is deploying an application across multiple Availability Zones in one Region better than multiple data centers on-premises?**
- **Answer:** AWS AZs are connected via private, ultra-low-latency redundant dark fiber networks, allowing synchronous database replication without noticeable latency degradation.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core concepts in their own words.
- [ ] Hands-on demonstration executed and verified live.
- [ ] No unattached or orphan cloud resources left behind.
