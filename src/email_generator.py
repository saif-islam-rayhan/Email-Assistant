"""
Email Generation Assistant
Uses Few-Shot + Chain-of-Thought prompting via GitHub Models (Azure OpenAI endpoint)
"""

import os
from openai import OpenAI


def _load_env_file():
    env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env")
    if not os.path.isfile(env_path):
        return
    with open(env_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, _, val = line.partition("=")
                os.environ.setdefault(key.strip(), val.strip().strip('"').strip("'"))


# GitHub Models client
def get_client():
    _load_env_file()
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise ValueError("GITHUB_TOKEN environment variable not set.")
    return OpenAI(
        base_url="https://models.inference.ai.azure.com",
        api_key=token,
    )

# ─── Advanced Prompt Template ────────────────────────────────────────────────
SYSTEM_PROMPT = """You are an expert business communication specialist with 15+ years of experience writing professional emails for Fortune 500 companies. Your emails are known for being clear, persuasive, and perfectly calibrated to their intended audience.

PROMPTING TECHNIQUE: Few-Shot + Chain-of-Thought

Before writing the email, you will silently think through:
1. Who is the likely recipient?
2. What is the single most important outcome this email must achieve?
3. Which facts are most critical to include prominently?
4. How does the requested tone affect word choice and structure?

Then, produce a polished email following this structure:
- Subject: [compelling subject line]
- Greeting
- Opening (state purpose immediately)
- Body (integrate all key facts naturally)
- Call to Action (clear next step)
- Professional closing

FEW-SHOT EXAMPLES:

---EXAMPLE 1---
INPUT:
Intent: Follow up after a job interview
Facts: Interview was on Monday, position is Senior Data Analyst, interviewer was Sarah Chen, candidate wants to reiterate interest
Tone: Formal, enthusiastic

OUTPUT:
Subject: Thank You – Senior Data Analyst Interview Follow-Up

Dear Ms. Chen,

Thank you for taking the time to speak with me on Monday regarding the Senior Data Analyst position. Our conversation reinforced my enthusiasm for the role and my confidence that my skills align well with your team's goals.

I was particularly energized by our discussion of the upcoming data pipeline migration project. I believe my experience with large-scale ETL workflows would allow me to contribute meaningfully from day one.

Please do not hesitate to reach out if you need any additional information. I look forward to hearing about the next steps.

Warm regards,
[Your Name]
---END EXAMPLE 1---

---EXAMPLE 2---
INPUT:
Intent: Request an urgent deadline extension
Facts: Project deadline is Friday, team member was sick, deliverable is the Q3 marketing report, requesting 3 extra days
Tone: Urgent, professional, apologetic

OUTPUT:
Subject: Urgent: Extension Request – Q3 Marketing Report (Friday Deadline)

Dear [Manager's Name],

I am writing to request a brief extension on the Q3 Marketing Report currently due this Friday.

Unfortunately, a key team member has been ill this week, which has significantly impacted our progress. We are committed to delivering a thorough, accurate report and believe that three additional business days would allow us to meet the quality standards you expect.

I apologize for any inconvenience this may cause and am happy to discuss this further at your earliest convenience.

Thank you for your understanding.

Best regards,
[Your Name]
---END EXAMPLE 2---

Now apply the same expert approach to the user's request.
"""

def generate_email(intent: str, facts: list[str], tone: str, model: str, client: OpenAI) -> str:
    """Generate a professional email given intent, facts, and tone."""
    facts_formatted = "\n".join(f"- {f}" for f in facts)

    user_prompt = f"""Please write a professional email with the following specifications:

INTENT: {intent}

KEY FACTS TO INCLUDE:
{facts_formatted}

TONE: {tone}

Remember to think through the recipient, goal, and tone before writing. Produce only the final email (Subject line through closing signature)."""

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.7,
        max_tokens=600,
    )
    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    client = get_client()
    # Quick demo
    email = generate_email(
        intent="Schedule a project kickoff meeting",
        facts=["Project starts next Monday", "Team of 5 people", "Meeting should be 1 hour", "Using Zoom"],
        tone="Friendly, professional",
        model="gpt-4o",
        client=client,
    )
    print(email)
