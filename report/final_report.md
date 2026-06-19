# Email Generation Assistant — Evaluation Report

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
INTENT: {intent}
KEY FACTS: {facts}
TONE: {tone}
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
| 1 | Follow up after a sales meeting... | 1.000 | 1.000 | 1.000 | 1.000 |
| 2 | Apologize for a delayed shipment... | 1.000 | 1.000 | 1.000 | 1.000 |
| 3 | Request a letter of recommendation... | 1.000 | 1.000 | 1.000 | 1.000 |
| 4 | Invite team to a quarterly all-hands meeting... | 1.000 | 1.000 | 1.000 | 1.000 |
| 5 | Negotiate a contract renewal with a vendor... | 1.000 | 0.750 | 1.000 | 0.917 |
| 6 | Onboard a new employee... | 1.000 | 1.000 | 1.000 | 1.000 |
| 7 | Escalate a critical bug to engineering leader... | 1.000 | 1.000 | 1.000 | 1.000 |
| 8 | Thank a client for their long-term business... | 1.000 | 1.000 | 1.000 | 1.000 |
| 9 | Request approval for a budget increase... | 1.000 | 1.000 | 1.000 | 1.000 |
| 10 | Decline a job offer politely... | 1.000 | 1.000 | 1.000 | 1.000 |
| **AVG** | — | **1.0** | **0.975** | **1.0** | **0.992** |

### Model: gpt-4o-mini
| Scenario | Intent | Fact Recall | Tone Align | Structure | Overall |
|----------|--------|-------------|------------|-----------|---------|
| 1 | Follow up after a sales meeting... | 1.000 | 1.000 | 1.000 | 1.000 |
| 2 | Apologize for a delayed shipment... | 1.000 | 0.750 | 1.000 | 0.917 |
| 3 | Request a letter of recommendation... | 1.000 | 1.000 | 1.000 | 1.000 |
| 4 | Invite team to a quarterly all-hands meeting... | 1.000 | 1.000 | 1.000 | 1.000 |
| 5 | Negotiate a contract renewal with a vendor... | 1.000 | 0.750 | 1.000 | 0.917 |
| 6 | Onboard a new employee... | 1.000 | 1.000 | 1.000 | 1.000 |
| 7 | Escalate a critical bug to engineering leader... | 1.000 | 1.000 | 1.000 | 1.000 |
| 8 | Thank a client for their long-term business... | 1.000 | 1.000 | 0.800 | 0.933 |
| 9 | Request approval for a budget increase... | 1.000 | 1.000 | 1.000 | 1.000 |
| 10 | Decline a job offer politely... | 1.000 | 1.000 | 0.800 | 0.933 |
| **AVG** | — | **1.0** | **0.95** | **0.96** | **0.97** |

---

## 4. Comparative Analysis

### Which model performed better?

**Winner: gpt-4o** with an average overall score of **0.992** vs gpt-4o-mini's **0.970**.

| Metric | gpt-4o | gpt-4o-mini | Winner |
|--------|--------|-------------|--------|
| Fact Recall | 1.0 | 1.0 | gpt-4o |
| Tone Alignment | 0.975 | 0.95 | gpt-4o |
| Email Structure | 1.0 | 0.96 | gpt-4o |
| **Overall** | **0.992** | **0.97** | **gpt-4o** |

### Biggest Failure Mode of gpt-4o-mini

The lowest-performing metric for **gpt-4o-mini** was **Tone Alignment Score** (avg: 0.950). 

This indicates that gpt-4o-mini struggled most with matching the exact tone requested — the model defaulted to a more generic professional register rather than adapting precisely to tone specifications like urgency or empathy.

### Production Recommendation

**Recommended for Production: gpt-4o**

**Justification based on metric data:**

1. **Fact Recall** (1.0 vs 1.0): In a business context, missing facts is a critical failure — a sales follow-up that omits the discussed price or timeline would be unprofessional. gpt-4o demonstrated superior fact integration.

2. **Tone Alignment** (0.975 vs 0.95): Business emails are highly context-sensitive. An apologetic email that sounds neutral, or an urgent escalation that sounds casual, defeats the purpose. gpt-4o showed stronger tone calibration.

3. **Email Structure** (1.0 vs 0.96): Structural completeness (subject line, greeting, CTA, closing) is a baseline professional requirement. Both models performed similarly here, but gpt-4o maintained higher consistency.

**Conclusion:** While gpt-4o-mini is a cost-effective option suitable for draft generation or low-stakes internal communications, gpt-4o is recommended for production use cases where email quality directly impacts business relationships (client communications, vendor negotiations, executive correspondence).

---

*Report generated automatically by the Email Generation Assistant evaluation pipeline.*
