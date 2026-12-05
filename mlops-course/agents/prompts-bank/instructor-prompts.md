# Instructor Prompts Bank (WBL Program Guide Format)

Use these copy-ready prompts with **any AI agent** (ChatGPT, Grok, Claude, Antigravity) to prepare and run each MLOps session using the **3-Act Storytelling Rule** (*Tell them what you will tell them → Tell them → Tell them what you told them*).

---

## 1. Universal Prep Prompts (5A–5D) — Fill in `[MODULE_TOPIC]` and `[STORY_ANCHOR]`

- **5A. Topic Material:**
  `"You are preparing teaching material for a Whitebox Learning MLOps class. Topic: [MODULE_TOPIC]. Write material for a ~75-minute session using the Hyderabad House-Price Prediction project. For each concept give: (1) a plain-language explanation without jargon overload, (2) one worked example, (3) one common beginner misconception, and (4) one 5-minute hands-on exercise. Anchor everything to this story: [STORY_ANCHOR]."`

- **5B. Explanation Script:**
  `"Turn the topic material for [MODULE_TOPIC] into an instructor explanation script: for each concept, give the exact opening words, the metaphor from [STORY_ANCHOR], the check question to ask the class before revealing the answer, the wrong answer to expect, and how to correct it calmly."`

- **5C. Local Setup Check:**
  `"Give me the exact verification commands for today's class on [MODULE_TOPIC] inside mlops-course/ (Mac, Windows Git Bash, Linux): Python, Git, DVC, and optional Docker (MLflow/MinIO), plus the 3 most common setup failures and their fixes."`

- **5D. Live Demo Runbook:**
  `"Write 3 short live demos (under 2 minutes each) for [MODULE_TOPIC] using mlops-course/ (src/preprocess.py, train.py, evaluate.py, monitor.py, switch-data.sh, dvc.yaml), including one deliberate failure/variation to trigger live so candidates see cause and effect."`

---

## 2. Tutor Agent Prompts to Assign After Class (One per Module)

- **Module 1 (ML Lifecycle):** `"Tutor: Explain the 8 stages of the ML Lifecycle using the Car Factory story, then walk through how a Hyderabad house-price prediction flows from houses.csv to /predict. Ask me 2 check questions."`
- **Module 2 (Why MLOps?):** `"Tutor: Explain why '95% accuracy in a notebook' is only 10% of the job using the Lab Notebook vs Factory story, and explain December price drift (₹5,000 → ₹6,500/sqft). Ask me 2 check questions."`
- **Module 3 (Versioning):** `"Tutor: Explain Code (Git), Data (DVC), and Model (MLflow) versioning using the Three Filing Cabinets story and the V1 (82%) / V2 (88%) / V3 (76%) rollback problem. Ask me 2 check questions."`
- **Module 4 (Git Basics):** `"Tutor: Explain what belongs in Git vs .gitignore for an ML project using the Time-Travelling Workshop story. Ask me 2 check questions."`
- **Module 5 (DVC Fundamentals):** `"Tutor: Explain dvc add and .dvc hash pointer files using the Luggage Tag story. Ask me 2 check questions—one on .dvc files, one on .gitignore."`
- **Module 6 (DVC Remote & Rollback):** `"Tutor: Explain DVC remote storage and how git checkout + dvc checkout restores V2 from V3 using the Cloud Warehouse & Time Machine story. Ask me 2 scenario questions."`
- **Module 7 (DVC Pipelines):** `"Tutor: Explain dvc.yaml, dvc dag, and dvc repro stage caching using the Automated Assembly Line story. Ask me 2 questions about which stages re-run when params.yaml vs houses.csv changes."`
- **Module 8 (MLflow & Closed Loop):** `"Tutor: Explain MLflow tracking/registry, FastAPI serving, and drift-triggered retraining using the Lighthouse Keeper story. Ask me 2 scenario questions."`

---

## 3. Weekend / End-of-Week Follow-Up Prompt (Instructor)
`"Here are this week's Daily Reports and Weekly Rollups for my MLOps batch: [paste]. For each candidate, draft a short follow-up note: (1) what is solid, (2) the one re-do task that matters most, (3) one thing to watch. Then list the batch-wide weak areas and top 3 open questions to open the next class with."`
