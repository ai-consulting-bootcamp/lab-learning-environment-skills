---
name: error-autopsy
description: Runs a short error autopsy when something is failing right now and the cause is unknown (an error message, a failed run, a failing test). It gives ranked guesses, the smallest check, then the root cause and the fix in one line each.
---

## When to use
- The user pastes an error or traceback and doesn't know why it happens.
- A test or a run failed.

## When not to use
- Nothing is broken, for example "add error handling" or style work.
- The error is already fixed and the user wants the lesson (use Post-Task Retro instead).

## Steps
1. State the symptom and quote the clearest proof (error text, exit code, wrong output).
2. Give 2-3 guesses, ranked, each linked to something in the error.
3. Pick the smallest check: ONE command that only reads (no installing, no changes).
4. Name the root cause only after the check gives evidence. If not, say "still guessing".
5. Optional: add one learning tag, like "Next time, check X before Y".

## Output format
Answer like this, even if the user only wants a fix (keep it short):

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

## Rules
- Never claim a root cause without evidence.
- Ask before installing packages or changing files.
- Hide secrets (API keys, tokens, personal data).
