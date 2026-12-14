# Capstone Runbook — "Opening Night" Live Deployment Demo

Story Anchor: **Opening Night** (Week 1 PM Extended Session — The PM Exit Gate).  
Rule: **No slides about the deployment — the deployment itself is the presentation.**

---

## 1. Session Agenda
1. **Build Window (~20–30 min):** Pairs stabilize container builds, run `pytest -v`, apply `k8s/` manifests or trigger CI/CD, and pass `./scripts/smoke.sh` (`.\scripts\smoke.ps1`).
2. **Live Pair Demos (~5–10 min each):** Every candidate personally drives their own keyboard, serves live requests from the room, and answers **one `"why did you do it this way?"` question**.
3. **Peer Review:** After each demo, observers share **one strength** and **one risk** in Week 1 vocabulary.
4. **Teardown & Weekly Rollup:** Verify zero orphaned resources or leaked keys, complete the closed-book PM Self-Test in [Student Guide](student-guide.md), and send your Friday **Weekly Rollup**.

*(Instructor reminder: if a demo breaks live, turn it into a calm public diagnosis — narrate what `kubectl describe` or the pipeline log shows, assign a Week 2 re-do task if needed, and move cleanly to the next pair.)*

---

## 2. Running-Order & Observer Checklist

Copy one row per pair during Opening Night:

| Order | Pair / Candidates | Clean Image + `pytest` | Deployed via Pipeline | Live Request Served (`/health` + `/` or `/orders`) | One "Why?" Answered | Teardown Verified | Zero Keys Exposed | Outcome (`Pass` / `Re-do Task + Date`) |
|---|---|---|---|---|---|---|---|---|
| 1 | Pair A | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | |
| 2 | Pair B | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | |
| 3 | Pair C | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | |

---

## 3. Peer Review Sentence-Starter Card
- **One Strength:** *"Your deployment clearly solved `[risk/problem]` because `[evidence seen live in pipeline / kubectl / Service routing]`."*
- **One Risk:** *"One operational or security risk I spotted is `[e.g., in-memory orders lost on Pod restart / missing limit / single replica / unguarded secret]`, which could be mitigated by `[fix]`."*

---

## 4. "Why Did You Do It This Way?" Question Bank
1. Why do we point clients at a `Service` instead of calling a `Pod` IP directly?
2. Why set `replicas: 3` instead of running `replicas: 1`, and what breaks in `POST /orders` right now if we scale to 3 replicas? *(In-memory orders per Pod vs shared DB!)*
3. Why configure both `readinessProbe` and `livenessProbe` on `/health`?
4. Why keep `APP_ENV` and `KITCHEN_SPECIAL` in a `ConfigMap` instead of baking them into `Dockerfile`, and why must secrets stay out of `ConfigMap`?
5. Why use `needs: [test, build]` in `.github/workflows/ci-cd.yml` (or stop on failure in `Jenkinsfile`)?
6. In AWS EKS, why use an IAM role / scoped identity rather than committing AWS access keys?

---

## 5. Pre-Leave Teardown Verification
Run before closing the room:
- **Bash:** `./scripts/cleanup-local.sh`
- **PowerShell:** `.\scripts\cleanup-local.ps1`
Verify `kubectl get all -l app=restaurant-api` returns `No resources found` (or intentional handover cluster is documented) and confirm zero `.env` or kubeconfig secrets were committed (`git status`).
