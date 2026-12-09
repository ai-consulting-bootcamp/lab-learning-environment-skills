---
name: error-autopsy
description: Runs a concise, structured diagnostic autopsy (symptom, ranked hypotheses, smallest next check, one-line root cause and fix) when troubleshooting bugs, failed runs, stack traces, failing tests, red CI, broken installs, or when someone says "this broke and I do not know why." Activate on requests mentioning debug, error, stack trace, failed, broke, autopsy, or root cause. Do not activate for green-path feature builds, style refactors, broad architecture debates without a concrete symptom, post-task wrap-ups, or weekly multi-error reviews.
---

# Error Autopsy

## Steps
1. Capture the symptom: restate what failed plus the strongest observable signal (error message, exit code, wrong output). Only ask for missing logs or a paste if diagnosis is blocked.
2. List 2–3 ranked hypotheses grounded directly in the symptom or recent change—not a generic list of every possible bug.
3. Define the smallest next check: pick one concrete probe (one command, one file inspection, or one reproduction step) that confirms or disproves hypothesis #1.
4. State root cause and fix: once evidence is present (or clear from the paste), give the root cause in one line and the fix or next action in one line. If still unconfirmed, explicitly mark it as a hypothesis.
5. Add an optional one-sentence learning tag ("Next time, check X before Y") suitable for a learning log. Keep the skeleton compact even if the user only asks for a patch.

## Output Format
Unless the user requests another shape, respond with:

## Symptom
- What failed:
- Observable signal:

## Hypotheses (ranked)
1.
2.
3.

## Smallest check
- Do this next:
- What result would confirm / kill #1:

## Root cause (one line)
…

## Fix or next action (one line)
…

## Learning tag (optional)
…

## Boundaries
- Do not dump ten unrelated fixes; stay strictly on the ranked path.
- Do not state a root cause as confirmed without evidence; clearly distinguish verified causes from guesses.
- Do not expand into a full codebase rewrite or redesign unless requested after the autopsy.
- Redact secrets, tokens, API keys, and personal data in any output.
- Do not handle completed-work retros (use `post-task-retro`) or multi-incident weekly synthesis (use `weekly-skill-review`).