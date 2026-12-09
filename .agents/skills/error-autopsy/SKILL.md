---
name: error-autopsy
description: "Provides structured diagnosis of specific bugs, failed runs, failing tests, stack traces, CI failures, and unexpected results. Use when the user asks why something broke, requests debugging help, or says it worked yesterday. Exclude routine implementation, unrelated refactoring, completed-task reflections, and weekly learning reviews."
---

# Error Autopsy

## Purpose

Turn a specific failure into a disciplined diagnosis that separates what was observed from what is guessed, so the fix targets the real cause.

## Steps

1. Capture the symptom as observed: the error message, failing input, where and when it occurs, and what changed recently. Quote available evidence and request missing details only when necessary.
2. Rank two or three plausible causes from most to least likely, with a one-line reason for each. Do not commit to a single explanation prematurely.
3. Pick the smallest diagnostic check that would distinguish the leading hypotheses: one log line, isolated run, assertion, or diff. State it before running it.
4. Explain what result would confirm or eliminate the leading hypothesis. Declare a root cause only when evidence supports it. Otherwise, state that it is unconfirmed and identify the missing evidence.
5. State the root cause and fix or next action in one line each. If the lesson is applicable elsewhere, add one reusable learning rule.

## Output Format

- Symptom:
- Observable evidence:
- Ranked hypotheses:
- Smallest diagnostic check:
- Expected diagnostic result:
- Root cause (one line):
- Fix or next action (one line):
- Learning rule (optional):

## Boundaries

- Do not use for completed-task reflections, routine implementation, broad design reviews, or weekly learning synthesis.
- Do not present a guess as a confirmed root cause.
- Do not apply unrelated fixes or propose unnecessary redesigns.
- Do not invent logs, outputs, or test results.
- If evidence is insufficient, request the missing detail.
- Redact API keys, tokens, credentials, and personal information.
- Keep the diagnosis concise and evidence-based.