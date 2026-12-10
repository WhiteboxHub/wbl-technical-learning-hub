# Instructor Guide

Consolidation + Mini Project: EDA to Baseline Model — Demos & Exit Gate, taught with Claude Code and the **FinPulse** lab stack.

## 1. How the course works
- **One realistic messy dataset (`finpulse_raw.csv`):** 1,000 loan applications with missing values, income outliers, inconsistent casing (`"Full-Time"` / `"full_time"`), ~22% default rate, and a deliberate target-leakage column (`post_loan_collections_calls`).
- **Two modes in `teach-eda-class`:**
  - **Prep & Revision:** `"high-level overview"`, `"prep module N"`
  - **Live Class Co-Pilot:** `"teach module N"` (beats, live `lab` demos, `:3000` Workbench UI, Q&A, `.class/progress.md`).

## 2. Module Overview
| # | Module | Start with |
|---|---|---|
| 1–5 | Consolidation, EDA, Splits, Baselines, Mini-Project | `scripts/setup.sh` |
| 6 | Exit Gate & Live Demos | `scripts/fix.sh`, then `scripts/break.sh <fault>` |

## 3. Troubleshooting
- Docker not running (exit 11) → start Docker Desktop.
- Port 8000/3000 in use (exit 12) → stop conflicting process.
- Reset dataset & baseline artifacts → `scripts/setup.sh --reset`.

