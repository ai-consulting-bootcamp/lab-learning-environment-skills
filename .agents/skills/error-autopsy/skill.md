---
name: error-autopsy
description: Structured diagnosis of a specific failure. Use when the user is stuck on a bug, failed test, stack trace, or broken install and wants a methodical path to root cause and fix.
---

# Error Autopsy

Diagnose **one concrete failure** methodically. This skill turns a confusing error into a ranked investigation with a clear root cause and next action. It is not for green-path feature work, refactors, or vague "what's wrong with our system" debates.

## When to use

Activate this skill when the user is stuck on a **failure** and needs structured diagnosis — not when they only want "just fix it silently" without understanding.

Typical signals:

- Bugs, failed runs, failing tests, stack traces, red CI, broken installs, or "it worked yesterday."
- "This broke and I don't know why," "help me debug," "what does this error mean," "why is this failing."
- They paste an error / traceback / unexpected output and want a methodical path, not a random shotgun fix.
- They ask for a postmortem *of a specific failure* while still debugging (or right after a fix, to lock the lesson).


## Trigger decision table
| Signal | Use skill? | Do instead |
|---|---|---|
| Pasted stack trace + "why?" | ✅ Yes | — |
| "Just fix it, don't explain" | ⚠️ Minimal skeleton | Keep autopsy short but visible |
| "Refactor this module" | ❌ No | Handle as normal refactor |
| "What's wrong with our architecture?" (no symptom) | ❌ No | Ask for one concrete failure |
| Weekly synthesis of past errors | ❌ No | Weekly Skill Review (per incident) |

## Steps

1. **Capture the symptom.** Restate the failure + the strongest observable (message, code, wrong result). Ask for a missing paste **only if diagnosis is blocked**.
2. **List 2–3 hypotheses**, ranked. Tie each to something in the symptom or a recent change.
3. **Pick the smallest check** that distinguishes the top hypothesis (one command, one file, one reproduction). Prefer disconfirming over fishing. If no check is possible without more info, **ask exactly one question and stop** — do not speculate further.
4. **After evidence (or if the paste is enough):** state **root cause** in one line and **fix / next action** in one line.
5. **Optional learning tag:** one sentence the user could drop into a learning log ("Next time, check X before Y").

**Stop condition:** Stop when the root cause is stated with evidence **or** the next action is a single concrete check the user can run. Do not loop hypotheses after that.

If the user only wants a patch, still keep the autopsy skeleton short so the pattern stays visible.

## Output format

Unless the user requests another shape, use:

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
- What result would confirm / kill #1:

## Root cause (one line)
…

## Fix or next action (one line)
…

## Learning tag (optional)
…
```

### Worked micro-example

```markdown
## Symptom
- What failed: `pytest tests/test_api.py`
- Observable signal: `KeyError: 'user_id'` at line 42

## Hypotheses (ranked)
1. Payload schema changed upstream (recent commit touched serializer)
2. Test fixture missing the field
3. Typo in key name

## Smallest check
- Do this next: `git log -1 --stat -- app/serializers.py`
- What result would confirm / kill #1: confirms if the last commit changed `user_id` → `id` in the serializer

## Root cause (one line)
(hypothesis — unverified) Upstream serializer renamed `user_id` to `id`.

## Fix or next action (one line)
Run the check above; if confirmed, update the test to read `payload["id"]`.

## Learning tag (optional)
Next time, check the last commit on the serializer before assuming a fixture bug.
```

## Boundaries

- Do not dump ten unrelated fixes; stay on the ranked path.
- Do not claim root cause without evidence unless the paste makes it obvious. If you are still guessing, label the root cause line as `(hypothesis — unverified)` and put the confirming check in **Fix or next action**.
- Do not expand into a full redesign unless the user asks after the autopsy.
- Redact secrets: tokens, keys, and personal data in any example output. If the user pastes a secret, warn once and redact it in your restatement.