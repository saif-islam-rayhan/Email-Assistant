"""
Custom Evaluation Metrics for Email Generation Assessment

Metric 1: Fact Recall Score       — Did the email include all required facts?
Metric 2: Tone Alignment Score    — Does the email match the requested tone?
Metric 3: Email Structure Score   — Does the email follow proper professional structure?
"""

import os
import re
from openai import OpenAI


def get_judge_client():
    from src.email_generator import _load_env_file
    _load_env_file()
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise ValueError("GITHUB_TOKEN not set.")
    return OpenAI(
        base_url="https://models.inference.ai.azure.com",
        api_key=token,
    )


# ─── METRIC 1: Fact Recall Score ─────────────────────────────────────────────
# Logic: Check how many of the required Key Facts appear (semantically) in the
# generated email. Uses LLM-as-a-Judge to allow paraphrasing.
# Score: 0.0 – 1.0  (facts_found / total_facts)

def metric_fact_recall(generated_email: str, facts: list[str], client: OpenAI) -> dict:
    facts_list = "\n".join(f"{i+1}. {f}" for i, f in enumerate(facts))

    prompt = f"""You are a strict fact-checking evaluator.

REQUIRED FACTS:
{facts_list}

GENERATED EMAIL:
{generated_email}

For each required fact, answer YES if the fact is clearly present (even if paraphrased) in the email, or NO if it is missing or unclear.

Respond ONLY in this exact JSON format (no extra text):
{{
  "results": [{{"fact": "...", "present": true/false}}, ...],
  "score": <float between 0.0 and 1.0>
}}"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
        max_tokens=400,
    )
    raw = response.choices[0].message.content.strip()
    # Extract JSON safely
    match = re.search(r'\{.*\}', raw, re.DOTALL)
    if match:
        import json
        data = json.loads(match.group())
        return {
            "score": round(float(data.get("score", 0)), 3),
            "details": data.get("results", []),
            "metric_name": "Fact Recall Score"
        }
    return {"score": 0.0, "details": [], "metric_name": "Fact Recall Score"}


# ─── METRIC 2: Tone Alignment Score ──────────────────────────────────────────
# Logic: LLM-as-a-Judge rates how well the email's tone matches the requested
# tone. Considers word choice, sentence style, and emotional register.
# Score: 1 – 5 scale, normalized to 0.0 – 1.0

def metric_tone_alignment(generated_email: str, requested_tone: str, client: OpenAI) -> dict:
    prompt = f"""You are an expert writing coach evaluating tone in professional emails.

REQUESTED TONE: {requested_tone}

GENERATED EMAIL:
{generated_email}

Rate how well the email's tone matches the requested tone on a scale of 1 to 5:
1 = Completely wrong tone
2 = Mostly mismatched
3 = Partially matches
4 = Mostly matches
5 = Perfect match

Consider: word choice, sentence length, formality level, emotional register, and overall impression.

Respond ONLY in this exact JSON format:
{{"score": <integer 1-5>, "reasoning": "<one sentence explanation>"}}"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
        max_tokens=150,
    )
    raw = response.choices[0].message.content.strip()
    match = re.search(r'\{.*\}', raw, re.DOTALL)
    if match:
        import json
        data = json.loads(match.group())
        raw_score = int(data.get("score", 3))
        normalized = round((raw_score - 1) / 4, 3)
        return {
            "score": normalized,
            "raw_score": raw_score,
            "reasoning": data.get("reasoning", ""),
            "metric_name": "Tone Alignment Score"
        }
    return {"score": 0.5, "raw_score": 3, "reasoning": "Parse error", "metric_name": "Tone Alignment Score"}


# ─── METRIC 3: Email Structure Score ─────────────────────────────────────────
# Logic: Rule-based check for required professional email components.
# Checks for: Subject line, Greeting, Body paragraphs, Call-to-action,
# Professional closing. Each component = 0.2 points.
# Score: 0.0 – 1.0

def metric_email_structure(generated_email: str) -> dict:
    email_lower = generated_email.lower()
    checks = {}

    # 1. Subject line present
    checks["has_subject"] = bool(re.search(r'^subject\s*:', generated_email, re.IGNORECASE | re.MULTILINE))

    # 2. Greeting present (Dear / Hi / Hello)
    checks["has_greeting"] = bool(re.search(r'\b(dear|hi|hello|greetings)\b', email_lower))

    # 3. Body has at least 2 paragraphs (double newline separation)
    paragraphs = [p.strip() for p in re.split(r'\n\s*\n', generated_email) if len(p.strip()) > 40]
    checks["has_body"] = len(paragraphs) >= 2

    # 4. Has a call-to-action or next-step phrase
    cta_patterns = [
        r'\b(please|kindly|i would|feel free|let me know|looking forward|do not hesitate)\b'
    ]
    checks["has_cta"] = any(re.search(p, email_lower) for p in cta_patterns)

    # 5. Professional closing
    checks["has_closing"] = bool(re.search(
        r'\b(regards|sincerely|best|warm regards|thank you|yours truly|cheers)\b',
        email_lower
    ))

    score = round(sum(checks.values()) / len(checks), 3)
    return {
        "score": score,
        "checks": checks,
        "metric_name": "Email Structure Score"
    }


# ─── Combined Evaluation ──────────────────────────────────────────────────────

def evaluate_email(generated_email: str, facts: list[str], tone: str, client: OpenAI) -> dict:
    """Run all 3 metrics and return combined results."""
    m1 = metric_fact_recall(generated_email, facts, client)
    m2 = metric_tone_alignment(generated_email, tone, client)
    m3 = metric_email_structure(generated_email)

    overall = round((m1["score"] + m2["score"] + m3["score"]) / 3, 3)

    return {
        "fact_recall_score": m1["score"],
        "tone_alignment_score": m2["score"],
        "email_structure_score": m3["score"],
        "overall_score": overall,
        "fact_recall_details": m1.get("details", []),
        "tone_reasoning": m2.get("reasoning", ""),
        "structure_checks": m3.get("checks", {}),
    }
