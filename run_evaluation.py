"""
Evaluation Runner
Runs gpt-4o and gpt-4o-mini on all 10 test scenarios,
evaluates with 3 custom metrics, and saves results to CSV + JSON.
"""

import sys
import os
import json
import csv
import time
from datetime import datetime

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PROJECT_ROOT)

from src.email_generator import generate_email, get_client
from src.metrics import evaluate_email
from data.test_scenarios import TEST_SCENARIOS

MODELS = {
    "gpt-4o": "gpt-4o",
    "gpt-4o-mini": "gpt-4o-mini",
}

OUTPUT_DIR = os.path.join(PROJECT_ROOT, "results")
os.makedirs(OUTPUT_DIR, exist_ok=True)


def run_evaluation():
    client = get_client()
    all_results = []
    csv_rows = []

    print(f"\n{'='*60}")
    print("  EMAIL GENERATION ASSISTANT — EVALUATION RUN")
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}\n")

    for model_key, model_id in MODELS.items():
        print(f"\n▶ Running Model: {model_key}")
        print("-" * 40)

        model_scores = []

        for scenario in TEST_SCENARIOS:
            sid = scenario["id"]
            print(f"  Scenario {sid:2d}/10 — {scenario['intent'][:50]}...", end=" ", flush=True)

            try:
                # Generate email
                generated = generate_email(
                    intent=scenario["intent"],
                    facts=scenario["facts"],
                    tone=scenario["tone"],
                    model=model_id,
                    client=client,
                )
                time.sleep(0.5)  # rate limit safety

                # Evaluate
                scores = evaluate_email(
                    generated_email=generated,
                    facts=scenario["facts"],
                    tone=scenario["tone"],
                    client=client,
                )
                time.sleep(0.5)

                print(f"✓  Overall: {scores['overall_score']:.3f}")

                result = {
                    "model": model_key,
                    "scenario_id": sid,
                    "intent": scenario["intent"],
                    "tone": scenario["tone"],
                    "generated_email": generated,
                    **scores,
                }
                all_results.append(result)
                model_scores.append(scores["overall_score"])

                csv_rows.append({
                    "model": model_key,
                    "scenario_id": sid,
                    "intent": scenario["intent"],
                    "tone": scenario["tone"],
                    "fact_recall_score": scores["fact_recall_score"],
                    "tone_alignment_score": scores["tone_alignment_score"],
                    "email_structure_score": scores["email_structure_score"],
                    "overall_score": scores["overall_score"],
                    "tone_reasoning": scores.get("tone_reasoning", ""),
                    "structure_checks": json.dumps(scores.get("structure_checks", {})),
                })

            except Exception as e:
                print(f"✗  ERROR: {e}")
                csv_rows.append({
                    "model": model_key,
                    "scenario_id": sid,
                    "intent": scenario["intent"],
                    "tone": scenario["tone"],
                    "fact_recall_score": "ERROR",
                    "tone_alignment_score": "ERROR",
                    "email_structure_score": "ERROR",
                    "overall_score": "ERROR",
                    "tone_reasoning": str(e),
                    "structure_checks": "{}",
                })

        if model_scores:
            avg = round(sum(model_scores) / len(model_scores), 3)
            print(f"\n   {model_key} Average Overall Score: {avg}")

    # ─── Save JSON ────────────────────────────────────────────────────────────
    json_path = os.path.join(OUTPUT_DIR, "evaluation_results.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(all_results, f, indent=2, ensure_ascii=False)
    print(f"\n JSON saved: {json_path}")

    # ─── Save CSV ─────────────────────────────────────────────────────────────
    csv_path = os.path.join(OUTPUT_DIR, "evaluation_results.csv")
    fieldnames = [
        "model", "scenario_id", "intent", "tone",
        "fact_recall_score", "tone_alignment_score", "email_structure_score",
        "overall_score", "tone_reasoning", "structure_checks"
    ]
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(csv_rows)
    print(f" CSV saved: {csv_path}")

    # ─── Print Summary Table ──────────────────────────────────────────────────
    print(f"\n{'='*60}")
    print("  SUMMARY")
    print(f"{'='*60}")
    print(f"{'Model':<15} {'Fact Recall':>12} {'Tone Align':>12} {'Structure':>12} {'Overall':>10}")
    print("-" * 60)

    for model_key in MODELS:
        model_rows = [r for r in csv_rows if r["model"] == model_key and r["overall_score"] != "ERROR"]
        if model_rows:
            def avg(key): return round(sum(float(r[key]) for r in model_rows) / len(model_rows), 3)
            print(f"{model_key:<15} {avg('fact_recall_score'):>12.3f} {avg('tone_alignment_score'):>12.3f} {avg('email_structure_score'):>12.3f} {avg('overall_score'):>10.3f}")

    print(f"\n{'='*60}\n")
    return csv_path, json_path


if __name__ == "__main__":
    run_evaluation()
