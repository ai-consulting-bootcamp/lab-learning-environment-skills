---
name: error-autopsy
description: Use when something is broken and the user is stuck: an error message, stack trace, failed run, failing test, broken install, or code that worked before and does not now. Fires on "this broke", "I get this error", "why does this fail" or a pasted traceback. Gives a short ranked diagnosis with a smallest check, one-line root cause and one-line fix. Do not use for normal feature work with no error, for refactoring or style requests, for general architecture complaints, or for reviewing many past errors.
---

# Error autopsy

A short, repeatable way to find out why something failed. It is a diagnostic routine, not an incident report and not a rewrite.

## Steps

1. **Symptom.** Restate what failed and the strongest signal, such as the error type, the line, or the last thing that worked. Ask for more input only if the diagnosis is blocked without it.
2. **Hypotheses.** List two or three, ranked. Tie each one to the symptom or to a recent change.
3. **Smallest check.** Pick the quickest step that tells the top hypothesis apart from the others. Prefer a check that could rule it out. Say what result would confirm it and what would reject it.
4. **Root cause and fix.** Once there is evidence, or the pasted output already makes it clear, give the root cause in one line and the fix or next action in one line.
5. **Optional learning tag.** One sentence the user can save in a learning log.

## Output format

- **Symptom:** ...
- **Hypotheses (ranked):** 1) ... 2) ... 3) ...
- **Smallest check:** ... (confirms if ..., rules out if ...)
- **Root cause:** one line
- **Fix or next action:** one line
- **Learning tag (optional):** one line

## Boundaries

- Stay on the ranked path. Do not list many unrelated fixes.
- Do not state a root cause as fact without evidence. If it is still a guess, say so.
- Do not propose a redesign unless the user asks after the autopsy.
- Remove secrets, keys, tokens and personal data from any example.
- If the user wants patterns across many errors, that is a weekly review, not this skill.
