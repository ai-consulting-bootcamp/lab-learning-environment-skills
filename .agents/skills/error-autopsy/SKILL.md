---
name: error-autopsy
description: Diagnoses a failure, bug, or unexpected result with a structured autopsy. Use when something broke and you do not know why, when you want to understand the root cause, or when you want to capture a reusable diagnostic pattern. Do not use mid-task, for successful work (use post-task-retro), or for weekly synthesis (use weekly-skill-review).
---

# Error Autopsy
## Steps

1. **Capture the symptom.** Restate failure + the strongest observable (message, code, wrong result). Ask for a missing paste only if diagnosis is blocked.
2. **List 2–3 hypotheses**, ranked. Tie each to something in the symptom or recent change.
3. **Pick the smallest check** that distinguishes the top hypothesis (one command, one file, one reproduction). Prefer disconfirming over fishing.
4. **After evidence (or if the paste is enough):** state **root cause** in one line and **fix / next action** in one line.
5. **Optional learning tag:** one sentence the user could drop into a learning log (“Next time, check X before Y”).

If the user only wants a patch, still keep the autopsy skeleton short so the pattern stays visible.

## Output Format

Unless the user requests another shape, use:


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

- Do not dump ten unrelated fixes; stay on the ranked path.
- Do not claim root cause without evidence unless the paste makes it obvious—and say when you are still guessing.
- Do not expand into a full redesign unless the user asks after the autopsy.
- Avoid secrets: redact tokens, keys, and personal data in any example output.