# 📧 Email Generation Assistant

An AI-powered email generation and evaluation system built with GitHub Models (GPT-4o & GPT-4o-mini).

## Features
- Generates professional emails from **Intent + Key Facts + Tone**
- Uses **Few-Shot + Chain-of-Thought** advanced prompting
- Evaluates output with **3 custom metrics**
- Compares **gpt-4o vs gpt-4o-mini** across 10 scenarios
- Outputs structured CSV + JSON + Markdown report

---

## Project Structure

```
email-assistant/
├── src/
│   ├── email_generator.py    # Core email generation with advanced prompting
│   └── metrics.py            # 3 custom evaluation metrics
├── data/
│   └── test_scenarios.py     # 10 test scenarios with reference emails
├── results/                  # Auto-created: CSV + JSON output
├── report/                   # Auto-created: Markdown final report
├── run_evaluation.py         # Main runner: generates + evaluates all scenarios
├── generate_report.py        # Creates comparative analysis report
├── requirements.txt
└── README.md
```

---

## Setup

### 1. Prerequisites
- Python 3.9+
- A [GitHub Personal Access Token](https://github.com/settings/tokens) (with default permissions)

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Set Your GitHub Token
```bash
# Linux / macOS
export GITHUB_TOKEN=your_github_token_here

# Windows (PowerShell)
$env:GITHUB_TOKEN = "your_github_token_here"

# Windows (CMD)
set GITHUB_TOKEN=your_github_token_here
```

> ⚠️ **Note:** GitHub Models supports: `gpt-4o` and `gpt-4o-mini` via `https://models.inference.ai.azure.com`

---

## Usage

### Step 1: Run the Full Evaluation
```bash
python run_evaluation.py
```
This will:
- Generate emails for all 10 scenarios using both models
- Evaluate each with 3 custom metrics
- Save `results/evaluation_results.csv` and `results/evaluation_results.json`

### Step 2: Generate the Final Report
```bash
python generate_report.py
```
This will:
- Read the evaluation results
- Produce `report/final_report.md` with comparative analysis

### Optional: Test the Generator Alone
```bash
python src/email_generator.py
```

---

## Custom Metrics

| # | Metric | Method | Scale |
|---|--------|--------|-------|
| 1 | **Fact Recall Score** | LLM-as-a-Judge (semantic) | 0.0 – 1.0 |
| 2 | **Tone Alignment Score** | LLM-as-a-Judge (1–5 scale, normalized) | 0.0 – 1.0 |
| 3 | **Email Structure Score** | Rule-based automated checks (5 components) | 0.0 – 1.0 |

---

## Advanced Prompting Technique

**Few-Shot Examples + Chain-of-Thought (CoT)**

The system prompt:
1. Assigns an **expert role** to the model
2. Instructs **step-by-step thinking** before writing (CoT)
3. Provides **2 complete input→output examples** (Few-Shot)

This combination ensures consistent structure, proper tone calibration, and reliable fact integration.

---

## Requirements

```
openai>=1.0.0
```

---

## Models Used

| Model | Endpoint |
|-------|----------|
| `gpt-4o` | GitHub Models (Azure inference) |
| `gpt-4o-mini` | GitHub Models (Azure inference) |

Evaluation judge model: `gpt-4o-mini` (for cost efficiency)
# Email-Assistant
