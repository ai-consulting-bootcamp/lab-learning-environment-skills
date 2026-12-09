---
name: error-autopsy
description: Runs a short structured diagnosis of a failure — symptom, 2–3 ranked hypotheses, the smallest next check, then one-line root cause and one-line fix. Use when the user hits a bug, failed run, stack trace, failing test, red CI, broken install, or says "this broke and I don't know why", "help me debug", "why is this failing", "what does this error mean". Do not use for green-path feature work, refactors, retros of successful work (use post-task-retro), or weekly synthesis of many errors (use weekly-skill-review).
---

# Error Autopsy

Turn a failure into a reusable diagnostic pattern: hypothesize → smallest check → root cause + fix.

## Steps

1. **Symptom.** Restate what failed plus the strongest observable signal (message, exit code, wrong output). Ask for a missing paste only if diagnosis is blocked.
2. **Hypotheses.** 2–3, ranked, each tied to something in the symptom or a recent change. No laundry lists.
3. **Smallest check.** One command, one file, or one reproduction step that confirms or kills hypothesis #1. Prefer disconfirming over fishing.
4. **Root cause + fix.** Once there is evidence (or the paste makes it obvious): one line each. If still guessing, say so.
5. **Learning tag (optional).** One sentence for the learning log: "Next time, check X before Y."

If the user only wants a patch, still keep this skeleton visible — just shorter.

## Output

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

## Fix or next action (one line)

## Learning tag (optional)
```

## Boundaries

- Stay on the ranked path; no ten unrelated fixes.
- No full redesign unless asked after the autopsy.
- Redact tokens, keys and personal data in any output.
