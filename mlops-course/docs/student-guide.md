# Student Guide — MLOps, DVC Pipeline & Versioning

Welcome! You will learn MLOps by building, versioning, breaking, rolling back, and monitoring a real **Hyderabad House-Price Prediction** application on your own laptop.

---

## 1. What You Will Learn
| # | Module | You will be able to… |
|---|---|---|
| 1 | ML Lifecycle | Walk a model from raw CSV to live prediction and explain every stage |
| 2 | MLOps | Explain why "95% accuracy in a notebook" is only 10% of the job |
| 3 | Versioning | Separate Code (Git), Data (DVC), and Model (MLflow) versioning |
| 4 | Git Basics | Track code and `params.yaml` changes cleanly without committing large CSVs |
| 5 | DVC Fundamentals | Track datasets with `dvc add` and read `.dvc` pointer files |
| 6 | DVC Remote & Rollback | Push/pull data from remote storage and roll back a bad V3 model to V2 |
| 7 | DVC Pipelines | Automate `preprocess → train → evaluate` in `dvc.yaml` with `dvc repro` |
| 8 | MLflow & Closed Loop | Compare runs in MLflow, serve via FastAPI, catch December drift, and retrain |

---

## 2. Get Your Laptop Ready (Before Class)
You need:
- **Python 3.10+** and **Git**
- A terminal (`Terminal` on Mac/Linux, `Git Bash` or `WSL2` on Windows)
- **Optional (for Modules 6 & 8 full UIs):** **Docker Desktop** (for MLflow UI `:5000` and MinIO S3 `:9001`)
- **Any AI Agent** you prefer (ChatGPT, Grok, Claude, Antigravity, Muse, etc.) — see [agents/README.md](../agents/README.md)

### Setup in 2 minutes:
1. Open a terminal inside `mlops-course/`.
2. Run:
   ```bash
   bash scripts/setup.sh
   ```
   When it prints **`READY`**, your pipeline, model, metrics, and tests work.
3. Start the prediction API:
   ```bash
   python3 api/app.py
   ```
4. Test a prediction in another terminal:
   ```bash
   curl -s -X POST http://localhost:8000/predict \
     -H "Content-Type: application/json" \
     -d '{"location":"Gachibowli","sqft":1500,"bedrooms":3,"age_years":5}'
   ```
5. Open [web/index.html](../web/index.html) in your browser to see the House-Price Predictor UI.

---

## 3. Cheat Sheet (Commands You Will Use)

### Git (Code & Configs)
```bash
git status                    # see what changed
git add src/ params.yaml      # stage code/config changes
git commit -m "message"       # save a checkpoint
git tag v1.0                  # label a release
git checkout v1.0             # jump back to an earlier code state
```

### DVC (Data & Pipelines)
```bash
dvc init                      # initialize DVC in a Git repo
dvc add data/raw/houses.csv   # track dataset (creates houses.csv.dvc)
dvc remote add -d storage ... # configure remote storage (local or S3/MinIO)
dvc push                      # upload tracked data to remote
dvc pull                      # download tracked data from remote
dvc checkout                  # restore data matching current Git commit
dvc dag                       # visualize pipeline dependency graph
dvc repro                     # run only stages whose inputs changed
```

### Lab Helpers
```bash
bash scripts/switch-data.sh jan   # V1 baseline (~₹5,000/sqft)
bash scripts/switch-data.sh feb   # V2 improved dataset
bash scripts/switch-data.sh mar   # V3 corrupted dataset (for rollback lab)
bash scripts/switch-data.sh dec   # December market shift (~₹6,500/sqft drift)
bash scripts/setup.sh --reset     # reset everything cleanly
```

---

## 4. Beginner Knowledge Check (Try Before Coding!)
1. **What is the primary purpose of MLOps?**
   - A) Write Python faster  B) Manage and maintain the ML lifecycle  C) Create charts  D) Store only datasets
2. **What happens during model monitoring?**
   - A) Model is deleted  B) Dataset converted to CSV  C) Deployed model is checked for performance & drift  D) Python installed
3. **Which tool is primarily used for dataset versioning?**
   - A) Git  B) DVC  C) FastAPI  D) Matplotlib
4. **What is the purpose of `dvc.yaml`?**
   - A) Define pipeline stages & dependencies  B) Store the trained model  C) Create a web app  D) Install Python
5. **What does `dvc repro` do?**
   - A) Deletes old datasets  B) Uploads code to GitHub  C) Reproduces the pipeline, running stages that need updating  D) Deploys to prod

*(Answers: 1-B, 2-C, 3-B, 4-A, 5-C)*

---

## 5. Your Evening Learning Loop (WBL Program Guide)
After class, spend ~2 hours using the **4 separate AI Agents** (works on ChatGPT, Grok, Claude, Antigravity, etc. — instructions in [agents/README.md](../agents/README.md)):
1. **Tutor Agent (30 min):** Rebuilds today's story until you can explain it in your own words.
2. **Practice Agent (45 min):** Gives one hands-on scenario at a time and checks your terminal/file evidence.
3. **Coding Agent (30 min):** Reviews your code or coaches debugging using the **Hint Ladder** (never writes your submission).
4. **Quiz & Assessment Agent (15 min):** Closed-book quiz (one question at a time), updates your `candidate-state.md`, and drafts your **Daily Report** for your instructor.
