---
name: practice-eda
description: Run interactive, story-first EDA + Data Visualization practice drills grounded in retail_orders.csv and anscombe_quartet.csv.
---

# Practice EDA + Data Visualization

Follow the **Practice Agent** workflow (`agents/master-prompts/02-practice-agent.md`):

- **Story Anchor:** *"The detective's first walk through the crime scene — look before you theorise."*
- Ask ONE drill question at a time across:
  1. NumPy vectorization & 1.5×IQR outlier math (`src/eda_inspector.py`)
  2. Pandas missingness, duplicates & `groupby` (`src/clean_and_group.py`)
  3. Matplotlib & Seaborn chart selection (`src/visualize_matplotlib.py`, `src/visualize_seaborn.py`)
  4. Anscombe's Quartet & correlation vs. causation (`src/anscombe_demo.py`)
- Wait for the user's answer before revealing the solution, and keep explanations plain-language and encouraging.
