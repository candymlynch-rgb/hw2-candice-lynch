# Prompt Version History

This file tracks all versions of the system instruction and prompt template used in `app.py`, with notes on what changed and why.

---

## Version 1 — Initial Draft

### System Instruction
```
You are a helpful assistant. Summarize the following client intake form.
```

### Prompt Template
```
Here is a client intake form. Please summarize it in a professional way.

{intake_text}
```

### What I Was Trying to Do
Get a quick baseline. Just ask for a summary and see what structure the model invents on its own.

### What Happened
The model produced summaries that were readable but inconsistent. Each one had a different structure — sometimes bullet points, sometimes paragraphs, sometimes a mix. There was no "Flags for Human Review" section, so the model would confidently write detailed briefs even for the near-empty intake (case_05), essentially hallucinating goals and context that weren't there. The contradictory expectations in case_06 were smoothed over rather than flagged.

---

## Version 2 — Added Structure and Sections

### System Instruction
```
You are a senior business consultant preparing internal client briefs.
Your job is to read raw intake form responses and produce a concise, structured client brief.
Be professional and specific. If information is missing, say so.
```

### Prompt Template
```
Read the intake form below and produce a client brief with these sections:

1. Background
2. Primary Goals
3. Key Challenges
4. Budget & Timeline
5. Recommended Next Steps

---
INTAKE FORM:
{intake_text}
---
```

### What Changed
Added explicit section headers so outputs would be comparable across cases. Changed the system instruction to give the model a clearer role and a baseline instruction to flag missing info.

### What Improved
Structure became consistent across all 6 cases. The normal cases (case_01, case_02) looked genuinely usable. Budget and timeline were now always addressed in a dedicated section.

### What Stayed the Same / Got Worse
Still no explicit "Flags for Human Review" section, so the model buried concerns inside other sections or omitted them. For case_05 (near-empty intake), the model still padded the brief with inferred details. For case_06 (contradictory expectations), it mentioned the budget was tight but didn't clearly call out the contradiction as a risk requiring human judgment.

---

## Version 3 — Final (Used in app.py)

### System Instruction
```
You are a senior business consultant preparing internal client briefs.
Your job is to read raw intake form responses and produce a concise, structured client brief.
Always be professional, specific, and honest. If information is missing or vague, flag it clearly.
Never invent details that were not provided.
```

### Prompt Template
```
Below is a client's intake form response. Transform it into a structured client brief using exactly these sections:

**Client Brief**

**1. Background**
[Who the client is and their context]

**2. Primary Goals**
[What they want to achieve — use bullet points]

**3. Key Challenges**
[Obstacles or pain points they mentioned — use bullet points]

**4. Budget & Timeline**
[What they stated; flag if missing or vague]

**5. Recommended Next Steps**
[2–3 concrete actions the consultant should take before or during the first meeting]

**6. Flags for Human Review**
[Anything ambiguous, missing, contradictory, or that requires the consultant's judgment]

---
INTAKE FORM:
{intake_text}
---

Write the brief now. Be concise. Each section should be 2–5 lines unless the intake warrants more.
```

### What Changed
- Added a dedicated **Section 6: Flags for Human Review** — this was the most important change
- Added `"Never invent details that were not provided"` to the system instruction — directly targets hallucination in sparse cases
- Added `[description hints]` inside each section to guide formatting
- Added a length constraint ("2–5 lines") to prevent over-verbose output

### What Improved
- case_05 (near-empty intake): Model now produces a short, honest brief and populates Section 6 heavily instead of hallucinating
- case_06 (contradictions): Model explicitly flags the budget/timeline/scope mismatch in Section 6 and recommends a re-scoping conversation
- case_03 (nonprofit): Model correctly identifies grant compliance as a constraint in Section 6
- case_04 (internal conflict): Model surfaces the leadership tension as a flag rather than ignoring it

### What Stayed the Same
- Normal cases (case_01, case_02) remained high quality throughout all versions — the main improvements were in edge and failure cases
- The model still occasionally uses slightly formal language that a consultant might want to personalize before sending to a client
