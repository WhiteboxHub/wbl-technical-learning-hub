# Module 04: Amazon S3 Object Storage & Access Control

Story Anchor: **The Storage Lockers: Steel lockers in the warehouse. Bucket names are globally unique across all estates. Objects have unique keys.**  
Duration: 15 min Concepts + 45 min Live Demos + 30 min Lab

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Explain the difference between Object Storage (S3), Block Storage (EBS), and File Storage (EFS).
- Create S3 buckets with globally unique names and upload/retrieve objects.
- Configure Bucket Policies and understand Block Public Access security controls.
- Enable Object Versioning and explain immutability and durability guarantees.

---

## 2. Interactive Teaching & Learning Beats
### Beat 4.1 — The Storage Lockers: Objects vs Files vs Blocks
- **Show:** Comparison Diagram: S3 (Object) vs EBS (Block) vs EFS (File).
- **Say:**
  - EBS is a raw hard drive bolted to one computer; S3 is a limitless warehouse of individual storage lockers.
  - In S3, you don't have directories or operating system filesystems; you have **Buckets** containing **Objects**.
  - An object consists of: **Key** (the name/path), **Value** (the raw bytes), **Metadata** (tags, content-type), and **Version ID**.
  - Durability: **99.999999999% (11 9's)**. If you store 10,000,000 objects in S3, on average you lose one object every 10,000 years because AWS stores data across multiple physical AZs automatically.
- **Demo (run: agent):**
  ```bash
  # Generate a unique bucket name and create bucket
  BUCKET_NAME="wbl-workshop-$(date +%s)-$RANDOM"
  aws s3 mb "s3://$BUCKET_NAME" --region us-east-1
  
  # Upload an object
  echo "Hello from The Rented Workshop!" > /tmp/workshop.txt
  aws s3 cp /tmp/workshop.txt "s3://$BUCKET_NAME/notes/workshop.txt"
  
  # List bucket contents
  aws s3 ls "s3://$BUCKET_NAME/notes/"
  ```
  **Point out:** Bucket names share a single global namespace across every AWS customer on earth!

---

### Beat 4.2 — Access Control: Block Public Access & Bucket Policies
- **Say:**
  - S3 buckets are **private by default**.
  - **Block Public Access (BPA)** is the master circuit breaker that prevents accidental public leaks even if a junior engineer creates a bad policy.
  - Bucket Policies are resource-based JSON policies attached directly to the bucket controlling who can read or write.
- **Demo (run: agent):**
  ```bash
  # Check Block Public Access status
  aws s3api get-public-access-block --bucket "$BUCKET_NAME" 2>/dev/null || echo "BPA Enabled by default"
  ```
  **Point out:** Public access is blocked at the account and bucket level to protect sensitive assets.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `aws s3 mb s3://<bucket-name>` | **Local Terminal** | Provisions a globally unique S3 storage bucket. |
| `aws s3 cp <local-file> s3://<bucket>/<key>` | **Local Terminal** | Streams local file bytes into S3 object storage over HTTPS. |
| `aws s3 rm s3://<bucket> --recursive` | **Local Terminal** | Recursively deletes all objects in the bucket prior to bucket deletion. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `BucketAlreadyExists: The requested bucket name is not available` | Another AWS account globally owns this bucket name. | Append a random timestamp or account ID suffix to make the bucket name globally unique. |
| `AccessDenied: Blocked by Block Public Access` | Attempted to attach a public bucket policy while BPA is enabled. | Keep BPA enabled unless intentionally hosting a public website. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: Why must Amazon S3 bucket names be globally unique across all AWS accounts worldwide?**
- **Answer:** Because every S3 bucket is addressable via a public DNS URL (e.g. `bucket-name.s3.amazonaws.com`). DNS requires global uniqueness.

### Question 2
**Q: What is the difference between S3 Object Versioning and standard S3 storage?**
- **Answer:** Versioning retains all previous copies of an object when overwritten or deleted, providing protection against accidental deletes and ransomware.

### Question 3
**Q: Can an EC2 instance read from an S3 bucket without opening port 443 to the public internet?**
- **Answer:** Yes, by configuring an AWS VPC S3 Gateway Endpoint, which routes S3 traffic across AWS's private network backbone.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core concepts in their own words.
- [ ] Hands-on demonstration executed and verified live.
- [ ] No unattached or orphan cloud resources left behind.
