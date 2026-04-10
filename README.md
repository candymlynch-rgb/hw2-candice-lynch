# HW2: Consultant Intake Form Summarizer

## Overview
This prototype uses Google Gemini to transform raw consultant client intake forms into structured, professional client briefs. It reduces the manual effort of reading and organizing intake responses before a first client meeting.

## Business Workflow
- **Workflow:** Consultant intake form → structured client brief
- **User:** A consultant or account manager preparing for a new client engagement
- **Input:** Free-text or semi-structured answers from a client intake form (goals, challenges, budget, timeline, etc.)
- **Output:** A concise, structured brief with sections for Background, Goals, Challenges, Budget & Timeline, and Recommended Next Steps
- **Value:** Saves 15–30 minutes per intake, ensures nothing is missed, and produces a consistent format across all client files

## Setup

### Requirements
```
pip install google-generativeai
```

### API Key
Set your Google AI Studio API key as an environment variable:
```bash
export GEMINI_API_KEY="your_key_here"
```
Get a free key at: https://aistudio.google.com

### Run
```bash
python app.py
```
Outputs are saved to `outputs/` as `.txt` files.

## Repository Structure
```
hw2/
├─ README.md
├─ app.py
├─ prompts.md
├─ eval_set.json
└─ report.md
```

## Video Walkthrough
[Add YouTube link here after recording]

## Commit History Highlights
1. Initial repo setup
2. Eval set defined
3. app.py prototype working
4. Prompt iteration v1 and v2
5. Report + final cleanup
