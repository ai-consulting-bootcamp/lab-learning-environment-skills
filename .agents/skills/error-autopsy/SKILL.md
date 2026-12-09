---
name: error-autopsy
description: Guides methodical diagnosis of concrete failures (bugs, failed runs or tests, stack traces, CI failures, broken installs, or unexpected output) with ranked hypotheses and the smallest useful check. Use for debug or root-cause requests, pasted errors needing diagnosis, or a postmortem of one specific incident; skip weekly synthesis.
metadata:
  author: Patricia Luengo
---

# Error Autopsy

Turn a concrete failure into a short, evidence-based diagnosis. Apply this when the user wants to understand or methodically investigate a failure. For patch-only requests, use the checks internally as needed and keep the response focused on the direct fix.

Do not use this for green-path feature work, style or refactor requests without a failure, architecture reviews without a concrete symptom, summaries of successful work, or synthesis of many incidents.

## Workflow

1. Capture the failure in the user's terms and the strongest observable signal (error text, exit code, or wrong result). Ask for missing information only when it prevents choosing a useful next check.
2. Give 2-3 ranked hypotheses tied to the symptom or a recent change.
3. Choose one smallest next check that can confirm or rule out the leading hypothesis. Prefer a targeted command, file inspection, or reproduction over broad fishing.
4. If the check rules out the leading hypothesis, revise the ranking using that result and choose the next smallest discriminating check. Ask for more information when the evidence needed to proceed is unavailable.
5. Once evidence is available, or the supplied error makes the cause clear, state the root cause and fix or next action in one line each. If the cause is still uncertain, label it as a hypothesis. Keep any patch limited to the direct cause; do not expand into redesign or unrelated changes unless asked.
6. Optionally add one learning-log sentence.

## Default response shape

```markdown
## Symptom
- What failed:
- Observable signal:

## Hypotheses (ranked)
1.
2.
3.

## Smallest check
- Do this next:
- What result would confirm or rule out #1:

## Root cause (one line)
...

## Fix or next action (one line)
...

## Learning tag (optional)
...
```

Do not claim a root cause without evidence. Stay on the ranked path, and redact tokens, keys, and personal data from any reproduced output.
