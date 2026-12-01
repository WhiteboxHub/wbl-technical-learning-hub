# Module 11: Cloud Observability: Amazon CloudWatch & AWS CloudTrail

Story Anchor: **The Ceiling Cameras & The Forensic Flight Recorder: CloudWatch monitors live telemetry and sounds alarms; CloudTrail records every API badge swipe for auditing.**  
Duration: 15 min Concepts + 45 min Live Demos + 30 min Lab

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Differentiate CloudWatch (Metrics, Alarms, Logs) from CloudTrail (API Auditing).
- Create CloudWatch Metric Alarms with automated SNS notifications.
- Query CloudTrail event history to determine 'Who deleted what, and from what IP'.
- Build actionable operational dashboards.

---

## 2. Interactive Teaching & Learning Beats
### Beat 11.1 — The Ceiling Camera (CloudWatch) vs The Black Box (CloudTrail)
- **Say:**
  - **CloudWatch:** Telemetry & Performance. "How hot is the engine running? What is the CPU load? Is the error rate spiking?"
  - **CloudTrail:** Security & Audit. "Who called the API? At what exact second? From what IP address? Did they have permission?"
- **Demo (run: agent):**
  ```bash
  # Check active alarms
  aws cloudwatch describe-alarms --query "MetricAlarms[].[AlarmName,MetricName,StateValue]" --output table
  
  # Audit recent API calls via CloudTrail
  aws cloudtrail lookup-events --max-results 3 --query "Events[].[EventName,Username,EventTime]" --output table
  ```
  **Point out:** Complete immutable audit trail of every management action taken in the account.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `aws cloudwatch describe-alarms` | **Local Terminal** | Lists operational metric alarms and current OK/ALARM states. |
| `aws cloudtrail lookup-events --max-results 10` | **Local Terminal** | Queries immutable API audit log for forensic investigation of cloud operations. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `CloudTrailEventsNotFound: Lookup events empty` | CloudTrail event delivery has a 5-15 minute latency window. | Wait up to 15 minutes for recent API actions to appear in CloudTrail search. |
| `CloudWatchAlarmStuckInInsufficientData` | Metric has not published data points within the evaluation period. | Ensure the monitored resource is running and generating telemetry. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: If a critical production database is accidentally deleted, which AWS service tells you exactly which IAM user issued the delete command?**
- **Answer:** AWS CloudTrail. It logs the event name (`DeleteDBInstance`), identity ARN, timestamp, and source IP address.

### Question 2
**Q: What is a CloudWatch Metric Filter?**
- **Answer:** A rule that scans CloudWatch Log Groups for specific text patterns (e.g. `ERROR 500`) and converts occurrences into numerical metric data points to trigger alarms.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core concepts in their own words.
- [ ] Hands-on demonstration executed and verified live.
- [ ] No unattached or orphan cloud resources left behind.
