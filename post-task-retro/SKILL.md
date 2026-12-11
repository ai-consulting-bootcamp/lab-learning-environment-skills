---
name: post-task-retro
description: Writes a short learning note when one whole task has just been finished or submitted, even if the user only says "done". The note says what was done, how it was checked, and one lesson.
---

## When to use
- A lab is submitted.
- The user asks "what did I learn from this task?"

## When not to use
- The work is still going on.
- An error is still open (use Error Autopsy instead).

## Steps
1. Check that the task is really finished. If not, ask: "Do you want a short note now, or finish the task first?"
2. Say what was finished and how it was checked.
3. Take one thing that worked and one mistake, and turn them into ONE rule for next time. One rule = one action (one verb, like "check", "save" or "test").

## Output format
Unless the user asks for another shape, answer like this:

```markdown
## Outcome
- What I finished:
- How I verified it:

## What I Learned
- Worked:
- Risk or mistake:
- Reusable rule:
```

## Rules
- Do not invent lessons that were not in the work.
- Do not create files without asking.
- Do not retell the whole session.
