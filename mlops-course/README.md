# MLOps — ML Lifecycle, DVC Pipeline & Versioning — Course Repo

Running example: **Hyderabad House-Price Prediction** (`location`, `sqft`, `bedrooms`, `age_years` → estimated price in ₹ Lakhs).

## Guides
- [Class-day quick start](docs/class-day-quickstart.md) — 5-minute instructor checklist
- [Instructor Guide](docs/instructor-guide.md) — setup, storytelling rule, running class, troubleshooting
- [Student Guide](docs/student-guide.md) — laptop setup, commands cheat sheet, exercises, evening agent loop
- [Course Table of Contents](docs/course-toc.md) — 8-module syllabus mapped to `MLOPs(1).pdf`
- [ML Lifecycle + DVC Map](docs/lifecycle-dvc-map.md) — how every ML lifecycle stage connects to DVC (`scripts/lifecycle_walkthrough.sh`)
- [Universal AI Agent Setup](agents/README.md) — works with **any** AI agent (ChatGPT, Grok, Claude, Antigravity, Muse, etc.)

## Start the stack (Hybrid: Local Python + Optional Docker Services)

### Option A — Quick Local Run (zero Docker required)
```bash
bash scripts/setup.sh
python3 api/app.py
```
- API & Swagger UI (when `fastapi` is installed): `http://localhost:8000`
- Web UI: open `web/index.html` in your browser

### Option B — Full MLOps Stack (with MLflow + MinIO S3 Remote + Nginx Web UI)
Requires Docker Desktop running:
```bash
bash scripts/setup.sh --docker
```
- Prediction API: `http://localhost:8000/predict`
- House-Price Web UI: `http://localhost:3000`
- MLflow Tracking UI: `http://localhost:5000`
- MinIO S3 Console: `http://localhost:9001` (user `dvcadmin`, password `dvcpassword123`)

Run unit tests: `python3 -m unittest discover -s tests -p "test_*.py" -v`
Reset to January baseline: `bash scripts/setup.sh --reset`

## Layout
```
mlops-course/
├── data/
│   ├── seed/                  houses_jan.csv (V1), houses_feb.csv (V2), houses_mar_bad.csv (V3), houses_dec_drift.csv
│   ├── raw/houses.csv         active raw dataset
│   └── processed/             clean_houses.csv, train.csv, test.csv (generated)
├── src/
│   ├── preprocess.py          clean, impute, deduplicate, split
│   ├── features.py            shared feature engineering (prevents training/serving skew)
│   ├── train.py               Ridge regression + optional MLflow logging -> models/model.pkl
│   ├── evaluate.py            R2, MAE, RMSE, MAPE -> metrics.json
│   └── monitor.py             data & performance drift check -> drift_report.json
├── api/                       FastAPI prediction service (+ stdlib fallback) & Dockerfile
├── web/                       Hyderabad House-Price Predictor UI
├── tests/                     unit & pipeline tests
├── scripts/                   setup.sh, smoke.sh, switch-data.sh
├── course/modules/            8 modules with story anchors, beats, labs & check questions
├── docs/                      student-guide.md, instructor-guide.md, course-toc.md, class-day-quickstart.md
├── agents/                    platform-neutral WBL 4-Agent prompts (ChatGPT, Grok, Claude, etc.)
├── .claude/skills/            IDE/CLI agent skills (setup, practice, teach)
├── params.yaml                pipeline hyperparameters & thresholds
├── dvc.yaml                   DVC pipeline definition (preprocess -> train -> evaluate)
└── docker-compose.yml         MLflow + MinIO + API + Web
```
