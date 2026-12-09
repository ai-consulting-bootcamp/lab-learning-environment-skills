---
name: error-autopsy
description: Runs a structured error autopsy on one concrete failure. It captures the symptom, ranks 2-3 hypotheses, picks the smallest check, then gives the root cause and fix in one line each. Use it when something broke and the user wants to understand why, for example with bugs, failed runs, failing tests, stack traces, tracebacks, red CI, broken installs, "it worked yesterday", "this broke and I don't know why", "help me debug", "what does this error mean", "why is this failing", or a request for an autopsy or root cause. Do not use it for feature work with no failure, style or refactor requests, broad architecture debates with no concrete symptom, learning notes on finished work (use post-task-retro), or multi-day synthesis (use weekly-skill-review).
---

# Error Autopsy

Turn a failure into a short, reusable diagnostic pattern: hypothesize, check the smallest thing, then name the root cause and fix in one line each. Keep it to the diagnosis, not a long incident report.

## When not to use
- Normal build work with no error to investigate.
- Style or refactor requests unrelated to a failure.
- "What's wrong with our system" debates with no concrete symptom.
- Clustering many past errors: use weekly-skill-review. Use this skill once per incident.

## Steps
1. **Capture the symptom.** Restate what failed and the strongest observable signal: error message, exit code or wrong output. Ask for a missing paste only if diagnosis is blocked without it.
2. **Rank 2-3 hypotheses.** Tie each one to something in the symptom or a recent change. Do not list every possible bug.
3. **Pick the smallest check.** Choose one command, one file to open or one reproduction step that separates the top hypothesis from the others. Prefer a check that can rule it out over open-ended searching.
4. **Root cause and fix.** Once there is evidence, or the paste makes it obvious, give the root cause in one line and the fix or next action in one line. If you are still guessing, say so.
5. **Learning tag (optional).** Add one sentence the user could put in a learning log, such as "Next time, check X before Y."

If the user only wants a patch, still include a short autopsy outline so the pattern stays visible.

## Output format
Use this shape unless the user asks for another:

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

## Boundaries
- Stay on the ranked path. Do not list ten unrelated fixes.
- Do not claim a root cause without evidence unless the paste makes it obvious.
- Do not expand into a redesign unless the user asks after the autopsy.
- Redact tokens, keys and personal data in any output.
