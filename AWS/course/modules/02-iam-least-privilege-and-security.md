# Module 02: IAM: Users, Roles, Policies & Least Privilege

Story Anchor: **The Badge Office: Badges over keys. The master key stays in the safe. Read real policies line by line and kill the 'key in code' myth.**  
Duration: 15 min Concepts + 50 min Deep Dive + 25 min Lab

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Explain the difference between IAM Users, Groups, Roles, and Policies.
- Read and construct an IAM JSON policy line by line (Effect, Action, Resource).
- Eliminate the 'key in code is fine for practice' misconception completely.
- Create an IAM Role with least privilege and explain why temporary credentials beat static keys.

---

## 2. Interactive Teaching & Learning Beats
### Beat 2.1 — The Badge Office: Badges Over Keys
- **Show:** Security Badge Office diagram (Root Master Key vs Role Badge).
- **Say:**
  - In our rented workshop, the **Root Account** is the master physical key that unlocks every safe, power circuit, and perimeter gate. It is kept in a locked fireproof safe with MFA and never used for daily work.
  - **IAM Users** are permanent individual identity badges.
  - **IAM Roles** are temporary visitor badges that carry specific permissions for a limited time (STS temporary credentials). Workbenches (EC2 instances) wear badges (IAM Instance Profiles), not hardcoded secret keys.
- **Demo (run: agent):**
  ```bash
  # Check active IAM user or role
  aws sts get-caller-identity
  ```
  **Point out:** Role assumption returns temporary session tokens that expire automatically. If an instance is compromised, the attacker only gets a dying token, not a permanent key.

---

### Beat 2.2 — Reading an IAM JSON Policy Line by Line
- **Show:** IAM Policy JSON Structure on screen.
- **Say:**
  - Every IAM policy is an authorization contract with 4 core keys:
    1. **Effect:** `Allow` or `Deny` (Explicit Deny ALWAYS beats any Allow).
    2. **Action:** Exact API calls permitted (e.g., `s3:GetObject`, `ec2:DescribeInstances`). Never use wildcard `*` in production!
    3. **Resource:** Target ARN (e.g., `arn:aws:s3:::my-bucket/*`).
    4. **Condition:** Optional constraints (e.g., must come from IP `10.0.0.0/16` or require MFA).
- **Demo (run: agent):**
  ```bash
  # Display a real least-privilege IAM policy document
  cat << 'EOF' > /tmp/s3-readonly-policy.json
  {
    "Version": "2012-10-17",
    "Statement": [
      {
        "Sid": "AllowS3ReadSpecificBucket",
        "Effect": "Allow",
        "Action": ["s3:GetObject", "s3:ListBucket"],
        "Resource": [
          "arn:aws:s3:::my-secure-workshop-bucket",
          "arn:aws:s3:::my-secure-workshop-bucket/*"
        ]
      }
    ]
  }
  EOF
  cat /tmp/s3-readonly-policy.json
  ```
  **Point out:** Notice `ListBucket` applies to the bucket ARN, while `GetObject` applies to `bucket/*` (objects inside).

---

### Beat 2.3 — Killing the Fatal Misconception: "Key in Code is Fine for Practice"
- **Say:**
  - The fatal beginner myth: *"I'll just paste my access key in my python script for now and delete it before I push."*
  - This is the **#1 real-world cloud breach vector**. Developers accidentally commit the file or push to a public git repo.
  - Automated scanning bots scrape GitHub in milliseconds.
  - The professional cloud rule: **Compute services assume IAM Roles**. Applications read credentials automatically from the EC2 instance metadata service (IMDSv2). No access keys ever touch source code or disk!
- **Demo (run: agent):**
  ```bash
  # Create an IAM role for EC2 without any static keys
  aws iam create-role     --role-name EC2WorkshopAppRole     --assume-role-policy-document '{
      "Version": "2012-10-17",
      "Statement": [{
        "Effect": "Allow",
        "Principal": {"Service": "ec2.amazonaws.com"},
        "Action": "sts:AssumeRole"
      }]
    }'
  ```
  **Point out:** Notice the trust relationship: only the `ec2.amazonaws.com` service principal is allowed to assume this role.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `aws sts get-caller-identity` | **Local Terminal** | Verifies active caller IAM identity and STS session token. |
| `aws iam create-role --role-name EC2WorkshopAppRole ...` | **Local Terminal** | Creates an IAM service role that EC2 instances can assume to access AWS APIs without stored keys. |
| `aws iam put-role-policy --role-name ...` | **Local Terminal** | Attaches an inline least-privilege JSON policy to the created IAM role. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `AccessDenied: User is not authorized to perform: iam:CreateRole` | The current IAM user lacks permission to create roles. | Use an administrator account or attach `IAMFullAccess` for lab exercises. |
| `MalformedPolicyDocument: Has prohibited field` | JSON syntax error in policy document (missing comma, invalid quote). | Validate JSON using `jq . /tmp/policy.json` before passing to AWS CLI. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: If an IAM identity has an Allow for s3:GetObject but also an explicit Deny for s3:*, can they read an S3 object?**
- **Answer:** No. In AWS IAM policy evaluation, an explicit Deny ALWAYS overrides any Allow.

### Question 2
**Q: Why is attaching an IAM Role to an EC2 instance safer than saving AWS Access Keys inside ~/.aws/credentials on the instance?**
- **Answer:** IAM roles use short-lived temporary credentials rotated automatically by AWS STS and the Instance Metadata Service. If the instance is compromised, keys expire quickly and cannot be exfiltrated as permanent credentials.

### Question 3
**Q: What is the principle of least privilege in cloud security?**
- **Answer:** Granting users and applications only the absolute minimum permissions necessary to complete their specific task, for the minimum duration required, and no more.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core concepts in their own words.
- [ ] Hands-on demonstration executed and verified live.
- [ ] No unattached or orphan cloud resources left behind.
