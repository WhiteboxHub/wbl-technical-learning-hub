# Module 10: Managed Cloud Databases: Amazon RDS & DynamoDB

Story Anchor: **The High-Security Vault: Relational filing cabinets with automatic synchronous backup across halls (RDS Multi-AZ) vs infinite lightning-fast index cards (DynamoDB).**  
Duration: 15 min Concepts + 45 min Live Demos + 30 min Lab

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Differentiate Relational (RDS PostgreSQL/MySQL) from NoSQL (DynamoDB) architectures.
- Explain Amazon RDS Multi-AZ synchronous replication vs Read Replicas.
- Understand DynamoDB partition keys, single-digit millisecond latency, and on-demand capacity.
- Connect application tiers to managed persistence tiers securely.

---

## 2. Interactive Teaching & Learning Beats
### Beat 10.1 — Relational Databases: RDS Multi-AZ vs Read Replicas
- **Say:**
  - In RDS Multi-AZ, AWS automatically provisions a standby replica in a second AZ with **synchronous physical block replication**. If AZ-A catches fire, automatic DNS failover points to AZ-B in 60 seconds with zero data loss!
  - Read Replicas: Asynchronous read-only copies for scaling heavy query workloads.
- **Demo (run: agent):**
  ```bash
  # Check database status
  aws rds describe-db-instances --query "DBInstances[].[DBInstanceIdentifier,Engine,DBInstanceStatus,MultiAZ]" --output table 2>/dev/null || echo "RDS Standby mode"
  ```
  **Point out:** Notice the `MultiAZ: True` flag providing enterprise disaster recovery.

---

### Beat 10.2 — NoSQL Key-Value: DynamoDB Single-Digit Latency
- **Say:**
  - DynamoDB has no servers to patch, no storage volumes to resize, and scales seamlessly from 10 requests to 10,000,000 requests per second.
  - Data is sharded by Partition Key across solid-state drives in multiple AZs.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `aws rds describe-db-instances` | **Local Terminal** | Inspects relational database engine, endpoint, and Multi-AZ replication configuration. |
| `aws dynamodb list-tables` | **Local Terminal** | Lists serverless NoSQL tables in the target AWS region. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `DBInstanceNotFound: Cannot resolve endpoint` | RDS instance has not finished provisioning or security group blocks port 5432. | Verify DB state is `available` and database Security Group allows ingress from the EC2 web tier Security Group. |
| `ProvisionedThroughputExceededException in DynamoDB` | Request rate exceeds provisioned read/write capacity units. | Switch table to `PAY_PER_REQUEST` (On-Demand) capacity mode. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: What is the primary difference in purpose between an RDS Multi-AZ deployment and an RDS Read Replica?**
- **Answer:** Multi-AZ is for Disaster Recovery and high availability (synchronous standby in a second AZ); Read Replicas are for performance scaling (asynchronous read copies).

### Question 2
**Q: When should a cloud architect choose DynamoDB over Amazon RDS?**
- **Answer:** When the workload requires massive horizontal write scalability, flexible schema, single-digit millisecond latency at any scale, and zero server management.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core concepts in their own words.
- [ ] Hands-on demonstration executed and verified live.
- [ ] No unattached or orphan cloud resources left behind.
