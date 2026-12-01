# AWS Cloud Architecture: Instructor Pedagogical Guide

This guide details the pedagogical philosophy, storytelling techniques, demo management rules, and student evaluation guidelines for teaching AWS.

---

## 1. The Storytelling Rule (The 3 Acts)

Every single module follows the Whitebox Learning three-act story rule:
1. **Intro — The Promise (10 min):** "Tonight you get the keys to a rented workshop in the cloud — and learn the badge rules that keep it from being burgled." State the 3 safety rules before any login.
2. **Topics — The Telling (~2 hrs 20):** Teach concept-second, demo-first. For each beat, connect the technical concept directly to *The Rented Workshop* metaphor.
   - The estate first (regions/AZs, shared responsibility: the estate guards the building, you lock your own locker).
   - IAM done properly (badges over keys, read a real policy line by line; kill the misconception: *"my key in code is fine for practice"*).
   - Centrepiece demo: launch EC2, serve a page from it, create an S3 bucket, upload an object, deploy the simple app — then terminate and delete everything live, narrating teardown as a skill, not housekeeping.
   - VPC in one diagram only.
   - EKS named and placed (*"Friday, the estate runs our orchestra for us; tonight it's placed on our map"*).
3. **Conclusion — The Retelling & Exit Check (15 min):** Retell the story in 60 seconds (estate, workbench, lockers, badges). Verify as a class that every demo resource is gone and billing alarms are set.

---

## 2. The Core Story Anchor: The Rented Workshop

Anchor every concept back to this single mental model:
* **The Cloud:** You do not buy a commercial building; you rent space in an industrial estate.
* **Regions:** The industrial estate operates locations in multiple cities (N. Virginia, Ohio, Frankfurt, Tokyo).
* **Availability Zones (AZs):** Inside each city, the estate owns several distinct physical halls, each with separate power grids, generators, and internet uplinks.
* **EC2:** You rent a workbench with a computer on it. You pay while the power is on; when you terminate, the estate takes the bench back.
* **S3:** The estate's central warehouse of steel storage lockers. Each locker row (bucket) must have a name unique across all cities.
* **IAM:** The security badge office. Badges (roles) open specific doors for specific people or workbenches for limited periods. The Master Key (Root) stays in the safe.
* **VPC:** The fenced perimeter surrounding your rented area. Security checkpoints (Internet Gateways & Security Groups) inspect everyone coming in.
* **EKS:** The estate's specialist management team that schedules and monitors fleets of shipping crates (containers).

---

## 3. What the Candidate is Expected to Learn & Know

By the end of the foundational sequence, every candidate must be able to:
1. **Explain regions/AZs and shared responsibility** in plain words.
2. **Create an IAM role** with least-privilege permissions and explain why temporary roles beat stored static keys.
3. **Launch, use, stop, and terminate** an EC2 instance.
4. **Create an S3 bucket and upload an object** via AWS CLI / SDK.
5. **Place EKS correctly** on the cloud architecture map (*"AWS runs the Kubernetes control side; we supply worker workbenches"*).
6. **Perform a complete teardown and independently verify it** using CLI audit queries.

---

## 4. Live Demo Execution Principles

* **Never demo without showing the failure first:** For IAM, show an access denied error before attaching the policy. For S3, show a duplicate bucket name rejection. For EC2, show connection refused before opening port 22/80 in the security group.
* **The Teardown is Part of the Demo:** Never leave resources running after a demo. Narrate the deletion as an engineering discipline, not admin chores.
