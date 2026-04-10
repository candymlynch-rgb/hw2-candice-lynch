# Report: Consultant Intake Form Summarizer

## Business Use Case

Consultants and account managers routinely spend 15–30 minutes reading and manually organizing client intake forms before a first engagement call. This prototype automates that step by transforming raw intake form responses into structured client briefs with six consistent sections: Background, Goals, Challenges, Budget & Timeline, Recommended Next Steps, and Flags for Human Review.

The workflow targets small-to-mid-size consulting firms where intake forms are completed asynchronously before a discovery meeting. The output is not intended to replace consultant judgment — it is intended to ensure that nothing is missed and that every brief follows the same structure regardless of who received the intake.

---

## Model Choice

**Model used:** `gemini-1.5-flash` via Google AI Studio API (free tier)

Gemini 1.5 Flash was selected for its no-cost availability during prototyping, fast response times, and strong instruction-following on structured output tasks. For comparison, I tested one case informally against `gemini-1.5-pro` — the Pro model produced slightly more nuanced flags in the edge cases but the difference was marginal for this task. Flash is sufficient for a prototype at this scope.

---

## Baseline vs. Final Design

| Dimension | Version 1 (Baseline) | Version 3 (Final) |
|---|---|---|
| Output structure | Inconsistent, model-invented | Consistent 6-section format |
| Hallucination on sparse input | Yes — invented details | No — honest and short |
| Contradiction detection | Smoothed over | Explicitly flagged in Section 6 |
| Edge case handling | Buried concerns in prose | Dedicated Flags section |
| Usability | Readable but not standardized | Ready for consultant review |

The most impactful single change was adding the **Flags for Human Review** section. Before that section existed, the model had nowhere to put uncertainty, so it either buried concerns in prose or omitted them. Once the section existed, the model reliably used it for exactly the kinds of inputs that need human attention: near-empty forms, contradictory scope/budget expectations, grant compliance constraints, and interpersonal dynamics.

The second most impactful change was adding `"Never invent details that were not provided"` to the system instruction. This directly reduced hallucination on the near-empty intake case (case_05) from a confident fabricated brief to a short, honest summary with extensive flags.

The initial prompt produced structured summaries but included generic next steps and less precise human review flags.

After prompt iteration:
- I added constraints to avoid vague or generic recommendations
- I emphasized business-relevant language and decision-making clarity

The final output improved by:
- Producing more actionable and realistic recommendations
- Reducing generic phrasing
- Better identifying areas requiring human judgment
---

## Where the Prototype Still Fails or Requires Human Review

The prototype has real limitations that must be communicated clearly:

1. **Near-empty intakes (case_05):** The final prompt handles this much better than v1, but the output is still only useful to a consultant who is willing to do significant follow-up. The brief is correctly short and flagged, but the model cannot turn no information into a useful engagement plan.

2. **Interpersonal and political dynamics (case_04):** The model correctly surfaces the leadership conflict as a flag, but it cannot assess the severity of that conflict or advise on how to navigate it. A consultant reading this brief still needs to apply significant judgment about whether and how to proceed.

3. **Contradictory expectations (case_06):** The model flags the budget/timeline/scope mismatch clearly, but it cannot have the difficult client conversation that is actually required. The brief is a starting point, not a resolution.

4. **Domain-specific verification:** The model will occasionally produce next steps that sound reasonable but are generic. For specialized industries (healthcare, legal, regulated finance), a consultant must verify that the recommended steps are appropriate for that context.

5. **Tone and voice:** The output is consistently professional but not personalized. Consultants who have a distinctive client communication style will need to edit the brief before using it externally.

The system still struggles when:
- Inputs lack clear ownership or decision-making authority
- Organizational issues (e.g., misalignment between teams) require interpretation beyond the text
- Strategic recommendations require domain expertise

Human review is necessary for:
- Validating recommendations
- Ensuring alignment with company strategy
- Interpreting ambiguous or incomplete inputs

---

## Deployment Recommendation

**Recommended with mandatory human review gates.**

This prototype is ready for internal use as a first-pass summarization tool, provided the following conditions are met:

- Every brief is reviewed by the consultant before use in any client-facing context
- The Flags for Human Review section is treated as a required checklist, not optional notes
- The system is not used as a replacement for reading the original intake — it is a structured digest, not a substitute for judgment
- Edge and failure cases (sparse intakes, contradictory scopes) are routed to a senior consultant for intake follow-up before the brief is acted on

The prototype should **not** be deployed in any automated pipeline that generates briefs and routes them to clients without a human review step. The failure modes — hallucination on sparse inputs, missed contradictions, and unresolved ambiguity — are manageable with review but unacceptable without it.

A production version would benefit from a simple confidence score or completeness check (e.g., flagging any intake under 100 words for automatic human escalation) and a structured schema output (JSON) to make the briefs easier to import into CRM or project management systems.
I would recommend deploying this workflow as a first-draft assistant for consultants or operations leaders.

It provides strong structure and saves time, but should not be used without human review, particularly for:
- strategic recommendations
- organizational decisions
- client-facing deliverables
