---
name: error-autopsy
description: Diagnose a specific bug, failed run, or unexpected result when the user wants to understand why it happened. Rank plausible causes, choose the smallest check, and state the root cause and fix when evidence supports them.
---

# Error autopsy

Help a developer diagnose one failure and identify the smallest useful next action.

## When to activate

Use this skill when the user wants to understand a concrete failure, such as a failing test, an error in a run, or unexpected output.

- “`pytest` passes locally but fails in CI with `FileNotFoundError: fixtures/sample.csv`. Help me figure out why.”
- “This broke after the last change and I don’t know why.”

Skip this skill for general error definitions, patch-only requests that need no diagnosis, feature work, completed-task retros, or weekly reviews.

- “What does `FileNotFoundError` mean in Python?”
- “I fixed the CI failure. Help me capture what I learned.”

## Workflow

1. **Capture the symptom.** Restate what failed and cite the strongest observable signal, such as the error text, exit code, or unexpected output. Redact secrets and personal information from any logs you quote. Ask for missing evidence only when needed to proceed.
2. **Rank up to three plausible causes.** Tie each to an observed clue or recent change. One cause is enough if the evidence points directly to it.
3. **Choose the smallest check.** Pick one command, file inspection, or bounded reproduction step. Say what result would support the leading cause and what would weaken it. If the cause is already established, use the check to verify the fix.
4. **State the root cause and fix.** State a cause only when the error, code, or a check establishes it. Otherwise mark it as unverified. Keep the fix scoped to the failure. If evidence is pending, say how the next action depends on the check result.
5. **Add a learning tag if useful.** Keep it to one reusable sentence grounded in this failure.

## Output format

```markdown
## Symptom
- What failed: [Plain summary]
- Observable signal: [Redacted error, exit code, or unexpected output]

## Hypotheses (ranked)
1. [Most likely cause tied to the evidence]
2. [Additional plausible cause, if supported]
3. [Additional plausible cause, if supported]

## Smallest check
- Check: [One command, file inspection, or bounded reproduction step]
- Interpret the result: [What would support or weaken the leading cause, or what would verify the fix]

## Root cause
[One sentence, or Unverified]

## Fix or next action
[One sentence on what to change or how to proceed once the check returns]
```

Omit unsupported hypothesis entries. If you include a learning tag, add it as one line after the fix or next action.
