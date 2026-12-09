---
name: error-autopsy
description: Diagnoses bugs, failed runs, stack traces, and unexpected outputs. Identifies possible causes, suggests the smallest next check, and establishes the root cause and fix based on evidence. Do not use for completed-task reflections or weekly learning reviews.
---

# Error Autopsy

## Steps

1. Identify the symptom and describe what failed, including the observable error message or unexpected output.
2. List and rank two or three possible causes based on the observed symptom.
3. Suggest the smallest next check to confirm or eliminate the leading hypothesis.
4. Identify the root cause only when sufficient evidence is available.
5. Provide a concise fix or next action in one sentence.

## Output Format

- Symptom:
- Top hypotheses:
- Smallest next check:
- Root cause:
- Fix or next action:

## Boundaries

- Do not invent a root cause without evidence.
- Do not rewrite the entire codebase.
- Do not list unnecessary possible causes.
- Focus on diagnosing active errors rather than completed-task reflections.
