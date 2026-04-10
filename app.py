"""
app.py — Consultant Intake Form Summarizer
Uses OpenAI to convert raw intake form responses into structured client briefs.

Usage:
    python app.py

Requirements:
    pip install openai

Environment:
    OPENAI_API_KEY — your OpenAI API key (platform.openai.com)
"""

import os
import json
from pathlib import Path
from openai import OpenAI

# ─── Configuration ────────────────────────────────────────────────────────────

API_KEY    = os.environ.get("OPENAI_API_KEY")
MODEL_NAME = "gpt-4o-mini"   # swap to "gpt-4o" for higher quality
EVAL_SET_PATH = "eval_set.json"
OUTPUT_DIR    = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

# ─── Prompt (edit this to iterate) ────────────────────────────────────────────
# See prompts.md for version history and reasoning.

SYSTEM_INSTRUCTION = """You are a senior business consultant preparing internal client briefs.
Your job is to read raw intake form responses and produce a concise, structured client brief.
Always be professional, specific, and honest. If information is missing or vague, flag it clearly.
Never invent details that were not provided."""

PROMPT_TEMPLATE = """Below is a client's intake form response. Transform it into a structured client brief using exactly these sections:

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

Write the brief now. Be concise. Each section should be 2–5 lines unless the intake warrants more."""

# ─── Core Functions ───────────────────────────────────────────────────────────

def build_prompt(intake_text: str) -> str:
    return PROMPT_TEMPLATE.format(intake_text=intake_text.strip())


def call_openai(intake_text: str) -> str:
    """Send intake text to OpenAI and return the model's response."""
    client = OpenAI(api_key=API_KEY)
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": SYSTEM_INSTRUCTION},
            {"role": "user",   "content": build_prompt(intake_text)},
        ],
    )
    return response.choices[0].message.content


def save_output(case_id: str, intake: str, brief: str):
    """Save the intake + brief to a text file in outputs/."""
    outfile = OUTPUT_DIR / f"brief_{case_id}.txt"
    with open(outfile, "w", encoding="utf-8") as f:
        f.write(f"=== CASE: {case_id} ===\n\n")
        f.write("--- INTAKE FORM ---\n")
        f.write(intake.strip() + "\n\n")
        f.write("--- GENERATED BRIEF ---\n")
        f.write(brief.strip() + "\n")
    print(f"  Saved → {outfile}")


def run_eval_set():
    """Run all cases in eval_set.json and save outputs."""
    if not API_KEY:
        raise EnvironmentError(
            "OPENAI_API_KEY not set. Run: export OPENAI_API_KEY='your_key_here'"
        )

    with open(EVAL_SET_PATH, "r", encoding="utf-8") as f:
        eval_set = json.load(f)

    print(f"\nRunning {len(eval_set)} eval cases with model: {MODEL_NAME}\n")
    print("=" * 60)

    for case in eval_set:
        case_id        = case["id"]
        intake         = case["intake"]
        expected_notes = case.get("expected_behavior", "")

        print(f"\n[{case_id}] {case.get('label', '')}")
        print(f"  Type:     {case.get('type', 'unknown')}")
        print(f"  Expected: {expected_notes}")
        print("  Calling OpenAI...", end=" ", flush=True)

        try:
            brief = call_openai(intake)
            print("✓")
            save_output(case_id, intake, brief)

            preview_lines = brief.strip().split("\n")[:6]
            print("  Preview:")
            for line in preview_lines:
                print(f"    {line}")

        except Exception as e:
            print(f"✗ ERROR: {e}")

    print("\n" + "=" * 60)
    print(f"Done. All outputs saved to ./{OUTPUT_DIR}/")


# ─── Entry Point ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    run_eval_set()
