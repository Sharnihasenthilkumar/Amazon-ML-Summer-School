# Amazon ML Summer School 2026 — Week 1 Project

> **Challenge #62:** ML Summer School 2026 (Amazon)  
> **Domain:** Domain 1 – AI & Data Intelligence  
> **Milestone:** Week 1 — Python Foundations, Baseline Assessment & GitHub Setup

---

## 1. Project Objective

This beginner-friendly repository fulfills the **Week 1 mandatory task** for **Challenge #62: ML Summer School 2026**. It establishes a structured local development environment, provides guided Python practice exercises, includes an interactive command-line baseline assessment, and documents honest starting-point results in:

- **Python programming**
- **Logical thinking**
- **Basic data literacy**

### Week 1 Activity Plan

| Day | Focus Area | Deliverable / Activity |
|---|---|---|
| **Day 1** | Baseline Assessment | Complete `baseline_assessment.py` (Python, logic, and data literacy) |
| **Day 2** | Environment Setup | Verify Python & Git, install Jupyter Notebook |
| **Day 3** | Core Syntax | Complete `exercises/day3_variables.py` (variables, types, I/O, operators) |
| **Day 4** | Control Flow | Complete `exercises/day4_conditions_loops.py` (5 conditional & loop exercises) |
| **Day 5** | Git & GitHub | Create a public GitHub repo, push code, record genuine baseline results |

---

## 2. Week 1 Learning Objectives

By completing Week 1, you will be able to:

1. Verify and configure a local Python, Git, and Jupyter Notebook environment.
2. Create and manipulate variables using `int`, `float`, `str`, and `bool` data types.
3. Read user input with `input()`, convert data types safely, and display formatted output using `print()`.
4. Write conditional logic (`if`, `elif`, `else`) and loops (`for`, `while`).
5. Solve foundational logical thinking problems and identify basic dataset concepts (rows, columns, categorical vs. numerical data, missing values).
6. Track and publish beginner ML projects using Git and GitHub.

---

## 3. Folder Structure

```text
Amazon-ML-Summer-School/
│
├── README.md                          # Project guide, setup steps, and usage instructions
├── baseline_assessment.py             # 15-question CLI baseline assessment app
├── initial_assessment.md              # Purpose & pre-assessment self-confidence template
├── baseline_results.md                # Results template (fill after real assessment attempt)
├── requirements.txt                   # Optional notebook dependencies (Jupyter + ipykernel)
├── .gitignore                         # Excludes cache, venv, checkpoints, and temp files
│
├── notebooks/
│   └── week1_practice.ipynb           # Beginner Jupyter notebook with executed outputs
│
├── exercises/
│   ├── day3_variables.py              # Day 3: Variables, data types, I/O, arithmetic operators
│   └── day4_conditions_loops.py       # Day 4: 5 conditional & loop exercises
│
├── results/
│   ├── .gitkeep                       # Keeps folder tracked in Git
│   └── baseline_result.json           # Auto-created ONLY after you complete the assessment
│
└── reports/
    ├── week1_report.md                # Formal college weekly progress report template
    └── screenshots/
        └── .gitkeep                   # Store your genuine supporting proof screenshots here
```

> **Note on data integrity:** `results/baseline_result.json` is intentionally **not** pre-populated. It is generated automatically only when you actually complete all 15 questions in `baseline_assessment.py`.

---

## 4. Day 2: Environment Setup & Installation Instructions

### Step 1: Verify Python Installation

Run:

```bash
python --version
```

Expected output (your patch version may differ):

```text
Python 3.13.7
```

*(If `python` is not recognized on Windows, check `py --version` or reinstall Python from https://www.python.org/downloads/ and check **"Add python.exe to PATH"**.)*

### Step 2: Verify Git Installation

Run:

```bash
git --version
```

Expected output (your version may differ):

```text
git version 2.55.0.windows.5
```

*(If Git is not installed, download it from https://git-scm.com/downloads and restart your terminal.)*

### Step 3: Install Jupyter Notebook

Install the notebook dependencies listed in `requirements.txt`:

```bash
pip install -r requirements.txt
```

*(Recommended: use a virtual environment first so packages stay isolated to this project.)*

```bash
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

Verify Jupyter installation:

```bash
jupyter --version
```

Expected output (example versions):

```text
Selected Jupyter core packages...
IPython          : 8.x.x
ipykernel        : 6.x.x
jupyter_core     : 5.x.x
notebook         : 7.x.x
```

*(No extra packages are required to run `baseline_assessment.py`, `exercises/day3_variables.py`, or `exercises/day4_conditions_loops.py` — they use only the Python standard library.)*

---

## 5. How to Execute the Baseline Assessment (Day 1)

From the project root directory (`Amazon-ML-Summer-School/`), run:

```bash
python baseline_assessment.py
```

What the application does:

1. Asks for your full name.
2. Presents **15 multiple-choice questions**, one at a time, across 5 sections (3 questions each):
   - Python Programming Basics
   - Variables and Data Types
   - Conditions and Loops
   - Logical Thinking
   - Basic Data Literacy and Datasets
3. Validates input so only `A`, `B`, `C`, or `D` is accepted (case-insensitive).
4. Calculates your total score, percentage, performance level, and section-wise scores.
5. Displays the answer key and explains every incorrect answer in beginner-friendly language.
6. Saves your genuine attempt automatically to `results/baseline_result.json`.

---

## 6. How to Run the Exercises & Notebook

### Day 3: Variables, Data Types, I/O & Operators

```bash
python exercises/day3_variables.py
```

Runs 5 beginner exercises covering variables, `int`/`float`/`str`/`bool`, type conversion, `input()`/`print()`, arithmetic operators (`+`, `-`, `*`, `/`, `//`, `%`, `**`), and a marks/average Boolean check.

### Day 4: Five Conditional & Loop Exercises

```bash
python exercises/day4_conditions_loops.py
```

Opens an interactive menu where you can run any individual exercise or all 5:

1. Check whether a number is positive, negative, or zero.
2. Check whether a number is even or odd.
3. Find the largest of three numbers.
4. Calculate the sum of numbers from `1` to `N`.
5. Print a multiplication table.

### Jupyter Notebook Practice

Launch Jupyter Notebook from the project root:

```bash
jupyter notebook notebooks/week1_practice.ipynb
```

Then run cells top to bottom using `Shift + Enter`.

---

## 7. How to View Results

After completing `baseline_assessment.py`:

1. Read the terminal summary printed at the end of the quiz.
2. Inspect the generated JSON file:
   - Windows (PowerShell): `Get-Content results\baseline_result.json`
   - macOS / Linux: `cat results/baseline_result.json`
3. Copy your **actual** scores into [baseline_results.md](baseline_results.md) and [reports/week1_report.md](reports/week1_report.md).

---

## 8. Technologies Used

| Technology | Purpose |
|---|---|
| **Python 3** | Assessment CLI application and Day 3 / Day 4 exercises |
| **JSON** | Structured storage of baseline assessment results |
| **Jupyter Notebook** | Interactive Python concepts and practice workbook |
| **Git & GitHub** | Version control and portfolio publishing |
| **Markdown** | Documentation, results log, and formal weekly report |

---

## 9. Learning Outcomes

- Built confidence reading, writing, and running beginner Python scripts from the command line.
- Understood core data types, type conversion, operators, branching, and iteration.
- Gained an honest benchmark of baseline strengths and areas to improve before Week 2.
- Organized a clean, reproducible GitHub repository with formal weekly documentation.

---

## 10. Publishing to GitHub (Day 5)

1. Sign in to [GitHub](https://github.com) and click **New repository**.
2. Name the repository `Amazon-ML-Summer-School` (keep visibility **Public**).
3. Do **not** initialize with a README, `.gitignore`, or license (this project already has them).
4. In your terminal inside `Amazon-ML-Summer-School/`, run (replace `<your-github-username>` with your real username):

```bash
git remote add origin https://github.com/<your-github-username>/Amazon-ML-Summer-School.git
git branch -M main
git push -u origin main
```

5. After completing `baseline_assessment.py` and updating `baseline_results.md` / `reports/week1_report.md`, commit and push your genuine results:

```bash
git add results/baseline_result.json baseline_results.md initial_assessment.md reports/week1_report.md reports/screenshots/
git commit -m "Record genuine Week 1 baseline results and progress report"
git push
```
