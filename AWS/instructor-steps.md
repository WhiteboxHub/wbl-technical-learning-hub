# Instructor Steps: AWS Classroom Delivery Timeline

This guide outlines the chronological flow for delivering the AWS course modules in the Whitebox Learning Agentic AI Engineering curriculum.

---

## Schedule & Pacing Overview

| Period | Duration | Primary Focus | Key Demonstrations & Hands-on Deliverables |
|---|---|---|---|
| **Day 0** | Pre-class | Environment Clinic | Docker Desktop, AWS CLI v2, LocalStack verification, Agent setup |
| **Session 1** | ~2.5 hrs | Cloud & Identity | Intro Promise, Regions/AZs, Shared Responsibility, IAM Users/Roles/Policies, Badges over keys |
| **Session 2** | ~2.5 hrs | Compute & Storage | EC2 Lifecycle (Launch, Connect, Stop, Terminate), S3 Buckets & Objects, Bucket Policies |
| **Session 3** | ~2.5 hrs | Network & Modern Map | VPC in One Diagram, Security Groups vs NACLs, EKS Placed in the Picture |
| **Session 4** | ~2.5 hrs | Centrepiece Lab & Teardown | Deploying simple app on EC2 with IAM Role + S3 integration, Teardown Protocol & Billing Alarms |
| **Session 5** | ~3.0 hrs | Scale & Capstone | ALB & Auto Scaling, Managed Databases, Break/Fix Chaos Triage (`break.sh`), Zero-Orphan Verification |

---

## The 3-Act Classroom Delivery Structure

### Act 1: Intro — The Promise (10 min)
- [ ] Hook: *"Tonight you get the keys to a rented workshop in the cloud — and learn the badge rules that keep it from being burgled."*
- [ ] Announce the 3 Non-Negotiable Safety Rules before anyone logs in:
  1. Never use the root account for daily work or exercises.
  2. Never commit AWS access keys to Git repositories.
  3. Clean as you go and verify teardown at the end of class.

### Act 2: Topics — The Telling (~2 hrs 20)
- [ ] **The Estate First:** Regions and AZs, Shared Responsibility in one story: the estate guards the building, you lock your own locker.
- [ ] **IAM Done Properly:** Badges over keys; read real JSON policies line by line. Kill the misconception: *"my key in code is fine for practice"*.
- [ ] **The Centrepiece Demo:**
  - Launch an EC2 instance.
  - Serve a page from it.
  - Create an S3 bucket and upload an object.
  - Deploy the simple app using the instance profile.
  - Terminate and delete everything live, narrating teardown as part of the skill, not housekeeping.
- [ ] **VPC in One Diagram Only.**
- [ ] **EKS Named & Placed:** *"Friday, the estate runs our orchestra for us; tonight it's placed on our map."*

### Act 3: Conclusion — The Retelling & Exit Check (15 min)
- [ ] Retell: estate, workbench, lockers, badges.
- [ ] Verify as a class that every demo resource is gone (`./scripts/teardown.sh`) and billing alarms are active.
- [ ] Run the exit check questions.

---

## Step-by-Step Delivery Checklist

### 1. Pre-Class (Day 0)
- [ ] Confirm all candidates have Docker Desktop running.
- [ ] Verify `aws --version` in candidates' terminals.
- [ ] Verify candidates have their `candidate-state.md` file active in the root folder.
- [ ] Instructor runs `./scripts/setup.sh` and verifies `./scripts/smoke.sh` passes 10/10 assertions.

### 2. Running Demos & Lab Work
- [ ] Use `teach-aws-class` skill with:
  > `"teach module [N]"`
- [ ] Trigger live demonstrations on demand with:
  > `"live demonstration"` or `"demo"`

### 3. Post-Class / Wrap-Up
- [ ] Instruct students to follow the 2-hour evening routine in `CANDIDATE-START-HERE.md`.
- [ ] Collect the Daily Report from every candidate via the designated communication channel.
- [ ] Review common weak areas to open the next session's 10-minute recap.
