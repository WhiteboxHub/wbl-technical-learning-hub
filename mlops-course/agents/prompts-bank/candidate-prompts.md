# Candidate Prompts Bank (Works on Any AI Agent)

Copy and paste the matching prompt into your **Tutor**, **Practice**, **Coding**, or **Quiz** agent. Always paste or attach your latest `candidate-state.md` first!

---

## Universal Starter Lines (Every Session)
- **Tutor:** `"Here is my Candidate State [paste/attach]. Today we covered Module [N]: [topic]. The part I do not understand is [question]. Teach me using a simple story first, then the technical version, and check my understanding as we go."`
- **Practice:** `"Here is my Candidate State [paste/attach]. Today we covered Module [N]: [topic]. Set me one hands-on task at a time from today's topic only, and check my terminal/file output when I report back."`
- **Coding:** `"Here is my Candidate State [paste/attach]. Today's module is Module [N]: [topic]. Give me one coding/pipeline exercise, or review the code I paste next. Hints before solutions, always."`
- **Quiz (End of Day):** `"Here is my Candidate State [paste/attach]. Quiz me on Module [N]: [topic]—8 to 10 questions, one at a time, no answers or hints until the end. Then score me, name my weak areas, update my Candidate State, and give me my Daily Report block."`

---

## Module-by-Module Candidate Prompts

### Module 1 — The ML Lifecycle
- **Practice:** `"Practice Agent: Give me a hands-on drill for Module 1 (ML Lifecycle) using the Hyderabad house-price project. Walk me through running preprocess.py, train.py, evaluate.py, and /predict one step at a time, checking my output after each step."`
- **Coding:** `"Coding Agent: Review my understanding of src/preprocess.py and src/features.py. Why do we share features.py with api/app.py? Give me one small improvement exercise on clean_dataframe() using the Hint Ladder."`
- **Quiz:** `"Quiz Agent: Quiz me on the 8 stages of the ML Lifecycle and why manual script execution breaks. 8 questions, one at a time, no answers until the end. Then output QUIZ RESULT, UPDATED CANDIDATE STATE, and DAILY REPORT."`

### Module 2 — Why MLOps?
- **Practice:** `"Practice Agent: Give me a hands-on scenario where our Hyderabad house-price API returns 200 OK, yet December prices have drifted to ₹6,500/sq ft. Guide me to run src/monitor.py and interpret drift_report.json without giving away the answer."`
- **Coding:** `"Coding Agent: I want to add a custom check to src/monitor.py that flags if average sqft shifts by >10%. Hints only—do not write the code for me."`
- **Quiz:** `"Quiz Agent: Quiz me on MLOps vs DevOps, model staleness, data drift vs concept drift. 8 questions, one at a time, no answers until the end."`

### Module 3 & 4 — Versioning & Git Basics for ML
- **Practice:** `"Practice Agent: Set me a hands-on drill using scripts/switch-data.sh (jan -> feb -> mar) to observe how R2 and MAE change across V1, V2, and V3, and ask me which tool (Git, DVC, MLflow) tracks each artifact."`
- **Coding:** `"Coding Agent: Review my .gitignore and params.yaml. Ask me why each ignored path is excluded from Git, and give me one small config-parameterization exercise."`
- **Quiz:** `"Quiz Agent: Quiz me on Code (Git) vs Data (DVC) vs Model (MLflow) versioning, and the V1/V2/V3 rollback problem. 8 questions, one at a time."`

### Module 5 & 6 — DVC Fundamentals, Remote Storage & Rollback
- **Practice:** `"Practice Agent: Walk me through a live DVC exercise: dvc init, dvc add data/raw/houses.csv, configuring a local/MinIO remote, dvc push, switching to March bad data, and rolling back to February V2 using git checkout + dvc checkout. One step at a time; check my output."`
- **Coding:** `"Coding Agent: My dvc checkout or dvc push failed. Here is the error: [paste]. Walk me through your Hint Ladder (Rung 1 first) without giving me the final command right away."`
- **Quiz:** `"Quiz Agent: Quiz me on dvc add, .dvc pointer files, MD5 cache, dvc push/pull, and git checkout + dvc checkout rollback. 8 questions, one at a time."`

### Module 7 — DVC Pipelines (`dvc.yaml`)
- **Practice:** `"Practice Agent: Give me a DVC pipeline drill: run dvc dag and dvc repro, then change train.alpha in params.yaml and predict which stages will be skipped vs re-run before I execute dvc repro. Check my actual output."`
- **Coding:** `"Coding Agent: Here is a dvc.yaml stage I wrote: [paste]. Review it for missing deps, outs, or params—point out risks without rewriting it for me."`
- **Quiz:** `"Quiz Agent: Quiz me on dvc.yaml, dvc.lock, dvc dag, and how dvc repro decides what to cache vs re-run. 8 questions, one at a time."`

### Module 8 — MLflow, Deployment, Monitoring & Retraining (Capstone)
- **Practice:** `"Practice Agent: Rehearse me for the Capstone demo: walk me through detecting December drift with monitor.py, retraining with dvc repro, verifying improved metrics, and serving the updated model on /predict. Check my evidence at each step."`
- **Coding:** `"Coding Agent: Review my end-to-end retraining or FastAPI /predict change like a senior MLOps engineer: correctness, edge cases, training/serving consistency. Hints only."`
- **Quiz:** `"Quiz Agent: Run a mixed Capstone quiz across ML Lifecycle, Git/DVC/MLflow versioning, dvc.yaml, FastAPI serving, and drift monitoring. 10 questions, one at a time, then output QUIZ RESULT, UPDATED CANDIDATE STATE, and DAILY REPORT."`

---

## End-of-Day & End-of-Week Prompts
- **Force Daily Report (if Quiz Agent omitted it):**
  `"End of day. Using today's sessions and my Candidate State, produce my DAILY REPORT in the exact fixed format, plus my UPDATED CANDIDATE STATE. Keep the report copy-ready."`
- **Friday Weekly Rollup:**
  `"Here are my Daily Reports for this week and my Candidate State: [paste]. Produce my WEEKLY ROLLUP: modules completed, assignments completed vs set, quiz scores in order, weak areas that repeated, weak areas cleared, and my top 3 priorities next. Then give me my UPDATED CANDIDATE STATE."`
- **Weekend Self-Paced Catch-Up:**
  `"Tutor: My weakest MLOps topic this week was [topic]. Re-teach it from the beginning with a completely new story, then check me with 3 questions of increasing difficulty."`
