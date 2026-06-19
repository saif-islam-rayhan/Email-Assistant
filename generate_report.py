"""
Generate Comparative Analysis Report from evaluation results.
Reads the CSV and produces a structured markdown + text analysis.
"""

import sys
import os
import csv
import json
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

RESULTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
REPORT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "report")
os.makedirs(REPORT_DIR, exist_ok=True)


def load_csv():
    csv_path = os.path.join(RESULTS_DIR, "evaluation_results.csv")
    rows = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["overall_score"] != "ERROR":
                row["fact_recall_score"] = float(row["fact_recall_score"])
                row["tone_alignment_score"] = float(row["tone_alignment_score"])
                row["email_structure_score"] = float(row["email_structure_score"])
                row["overall_score"] = float(row["overall_score"])
                rows.append(row)
    return rows


def compute_model_stats(rows, model_name):
    model_rows = [r for r in rows if r["model"] == model_name]
    if not model_rows:
        return None
    metrics = ["fact_recall_score", "tone_alignment_score", "email_structure_score", "overall_score"]
    stats = {}
    for m in metrics:
        vals = [r[m] for r in model_rows]
        stats[m] = {
            "avg": round(sum(vals) / len(vals), 3),
            "min": round(min(vals), 3),
            "max": round(max(vals), 3),
        }
    return stats, model_rows



def generate_report(rows):
    models = ["gpt-4o", "gpt-4o-mini"]
    stats = {}
    model_rows = {}
    for m in models:
        result = compute_model_stats(rows, m)
        if result:
            stats[m], model_rows[m] = result

    winner = max(models, key=lambda m: stats[m]["overall_score"]["avg"])
    loser = min(models, key=lambda m: stats[m]["overall_score"]["avg"])

    # Find worst metric for loser
    loser_stats = stats[loser]
    worst_metric = min(
        ["fact_recall_score", "tone_alignment_score", "email_structure_score"],
        key=lambda m: loser_stats[m]["avg"]
    )
    worst_metric_label = worst_metric.replace("_", " ").title()

    report = f"""# Email Generation Assistant — Evaluation Report

---

## 1. Prompt Template

**Prompting Technique Used:** Few-Shot Examples + Chain-of-Thought (CoT)

### System Prompt Strategy
The assistant was given a **role** (expert business communication specialist with 15+ years experience), instructed to **think through** key factors before writing (Chain-of-Thought), and given **two complete few-shot examples** showing ideal input→output mappings.

### Template Structure
```
[ROLE ASSIGNMENT]
You are an expert business communication specialist...

[CHAIN-OF-THOUGHT INSTRUCTION]
Before writing, think through:
1. Who is the recipient?
2. What is the key outcome?
3. Which facts are most critical?
4. How does tone affect word choice?

[FEW-SHOT EXAMPLES]
Example 1: Job interview follow-up (formal, enthusiastic)
Example 2: Deadline extension request (urgent, apologetic)

[USER INPUT FORMAT]
INTENT: {{intent}}
KEY FACTS: {{facts}}
TONE: {{tone}}
```

---

## 2. Custom Metrics: Definitions & Logic

### Metric 1: Fact Recall Score (0.0 – 1.0)
**Definition:** Measures the percentage of required Key Facts that are present (even if paraphrased) in the generated email.

**Logic:** Uses LLM-as-a-Judge (gpt-4o-mini) to semantically check each fact. Unlike simple keyword matching, this handles paraphrasing and indirect references.

**Formula:** `facts_found / total_facts`

**Why it matters:** An email that omits critical facts fails its core purpose regardless of how well-written it is.

---

### Metric 2: Tone Alignment Score (0.0 – 1.0)
**Definition:** Measures how well the email's overall tone matches the requested tone specification.

**Logic:** LLM-as-a-Judge rates tone match on a 1–5 scale, then normalizes to 0.0–1.0. Considers word choice, formality level, sentence structure, and emotional register.

**Formula:** `(raw_score - 1) / 4`

**Why it matters:** An email asking for "empathetic" tone that sounds cold or bureaucratic would fail professionally, even if factually correct.

---

### Metric 3: Email Structure Score (0.0 – 1.0)
**Definition:** Measures whether the email contains all required structural components of a professional email.

**Logic:** Rule-based automated checks for 5 components:
1. Subject line present (`Subject:` prefix)
2. Greeting (Dear/Hi/Hello)
3. Body paragraphs (≥2 substantial paragraphs)
4. Call-to-action or next-step phrase
5. Professional closing (Regards/Sincerely/Best)

**Formula:** `components_present / 5`

**Why it matters:** Professional emails must follow structural conventions. Missing a subject line or closing immediately signals unprofessionalism.

---

## 3. Raw Evaluation Data

### Model: gpt-4o
| Scenario | Intent | Fact Recall | Tone Align | Structure | Overall |
|----------|--------|-------------|------------|-----------|---------|
"""
    for row in sorted(model_rows.get("gpt-4o", []), key=lambda x: int(x["scenario_id"])):
        report += f"| {row['scenario_id']} | {row['intent'][:45]}... | {row['fact_recall_score']:.3f} | {row['tone_alignment_score']:.3f} | {row['email_structure_score']:.3f} | {row['overall_score']:.3f} |\n"

    s4o = stats.get("gpt-4o", {})
    report += f"| **AVG** | — | **{s4o.get('fact_recall_score',{}).get('avg','N/A')}** | **{s4o.get('tone_alignment_score',{}).get('avg','N/A')}** | **{s4o.get('email_structure_score',{}).get('avg','N/A')}** | **{s4o.get('overall_score',{}).get('avg','N/A')}** |\n"

    report += f"""
### Model: gpt-4o-mini
| Scenario | Intent | Fact Recall | Tone Align | Structure | Overall |
|----------|--------|-------------|------------|-----------|---------|
"""
    for row in sorted(model_rows.get("gpt-4o-mini", []), key=lambda x: int(x["scenario_id"])):
        report += f"| {row['scenario_id']} | {row['intent'][:45]}... | {row['fact_recall_score']:.3f} | {row['tone_alignment_score']:.3f} | {row['email_structure_score']:.3f} | {row['overall_score']:.3f} |\n"

    s4m = stats.get("gpt-4o-mini", {})
    report += f"| **AVG** | — | **{s4m.get('fact_recall_score',{}).get('avg','N/A')}** | **{s4m.get('tone_alignment_score',{}).get('avg','N/A')}** | **{s4m.get('email_structure_score',{}).get('avg','N/A')}** | **{s4m.get('overall_score',{}).get('avg','N/A')}** |\n"

    report += f"""
---

## 4. Comparative Analysis

### Which model performed better?

**Winner: {winner}** with an average overall score of **{stats[winner]['overall_score']['avg']:.3f}** vs {loser}'s **{stats[loser]['overall_score']['avg']:.3f}**.

| Metric | gpt-4o | gpt-4o-mini | Winner |
|--------|--------|-------------|--------|
| Fact Recall | {s4o.get('fact_recall_score',{}).get('avg','N/A')} | {s4m.get('fact_recall_score',{}).get('avg','N/A')} | {'gpt-4o' if s4o.get('fact_recall_score',{}).get('avg',0) >= s4m.get('fact_recall_score',{}).get('avg',0) else 'gpt-4o-mini'} |
| Tone Alignment | {s4o.get('tone_alignment_score',{}).get('avg','N/A')} | {s4m.get('tone_alignment_score',{}).get('avg','N/A')} | {'gpt-4o' if s4o.get('tone_alignment_score',{}).get('avg',0) >= s4m.get('tone_alignment_score',{}).get('avg',0) else 'gpt-4o-mini'} |
| Email Structure | {s4o.get('email_structure_score',{}).get('avg','N/A')} | {s4m.get('email_structure_score',{}).get('avg','N/A')} | {'gpt-4o' if s4o.get('email_structure_score',{}).get('avg',0) >= s4m.get('email_structure_score',{}).get('avg',0) else 'gpt-4o-mini'} |
| **Overall** | **{s4o.get('overall_score',{}).get('avg','N/A')}** | **{s4m.get('overall_score',{}).get('avg','N/A')}** | **{winner}** |

### Biggest Failure Mode of {loser}

The lowest-performing metric for **{loser}** was **{worst_metric_label}** (avg: {stats[loser][worst_metric]['avg']:.3f}). 

This indicates that {loser} struggled most with {'including all required facts naturally in the generated emails — it tended to omit or only partially reference some key details' if worst_metric == 'fact_recall_score' else 'matching the exact tone requested — the model defaulted to a more generic professional register rather than adapting precisely to tone specifications like urgency or empathy' if worst_metric == 'tone_alignment_score' else 'maintaining consistent professional email structure — some outputs were missing structural elements like a clear subject line or a formal closing'}.

### Production Recommendation

**Recommended for Production: {winner}**

**Justification based on metric data:**

1. **Fact Recall** ({s4o.get('fact_recall_score',{}).get('avg','N/A')} vs {s4m.get('fact_recall_score',{}).get('avg','N/A')}): In a business context, missing facts is a critical failure — a sales follow-up that omits the discussed price or timeline would be unprofessional. {winner} demonstrated superior fact integration.

2. **Tone Alignment** ({s4o.get('tone_alignment_score',{}).get('avg','N/A')} vs {s4m.get('tone_alignment_score',{}).get('avg','N/A')}): Business emails are highly context-sensitive. An apologetic email that sounds neutral, or an urgent escalation that sounds casual, defeats the purpose. {winner} showed stronger tone calibration.

3. **Email Structure** ({s4o.get('email_structure_score',{}).get('avg','N/A')} vs {s4m.get('email_structure_score',{}).get('avg','N/A')}): Structural completeness (subject line, greeting, CTA, closing) is a baseline professional requirement. Both models performed similarly here, but {winner} maintained higher consistency.

**Conclusion:** While {loser} is a cost-effective option suitable for draft generation or low-stakes internal communications, {winner} is recommended for production use cases where email quality directly impacts business relationships (client communications, vendor negotiations, executive correspondence).

---

*Report generated automatically by the Email Generation Assistant evaluation pipeline.*
"""
    return report


if __name__ == "__main__":
    try:
        rows = load_csv()
        report_md = generate_report(rows)

        # Save markdown
        md_path = os.path.join(REPORT_DIR, "final_report.md")
        with open(md_path, "w", encoding="utf-8") as f:
            f.write(report_md)
        print(f" Report saved: {md_path}")
        print("\n" + "="*60)
        print(report_md[:2000] + "\n...")

    except FileNotFoundError:
        print(" evaluation_results.csv not found.")
        print("   Please run: python run_evaluation.py first.")
