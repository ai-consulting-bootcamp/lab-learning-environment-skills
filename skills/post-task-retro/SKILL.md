---
name: post-task-retro
description: Writes a short four-part learning retro (outcome, verification, what worked / what nearly failed, one reusable rule) after a task is finished or deliberately stopped. Use when the user has completed a lab, implementation, debug session, research pass or review and wants a wrap-up, debrief, retrospective, lessons learned, or "what should I remember from this?" — even if they never say "retro". Do not use mid-task, for planning, for an open bug (use error-autopsy), or for multi-day synthesis (use weekly-skill-review).
---

# Post-Task Retro

Turn a finished task into a compact note the user can keep in their learning log.

## Steps

1. **Check the task is closed.** If work is still open, ask: mid-point note, or finish first? Never invent a fake "done".
2. **Outcome.** Name the one concrete thing that finished (artifact, decision, verified behaviour) and the key file or system.
3. **Verification.** Name the check that made "done" believable: test, command, screenshot, acceptance criterion. If there was none, say so.
4. **Learning.** One thing that worked, one risk or mistake, and one reusable rule built from them.
5. **Keep it short.** Trivial task → one line per bullet. Concrete beats motivational.

## Output

```markdown
## Outcome
- What I finished:
- How I verified it:

## What I Learned
- Worked:
- Risk or mistake:
- Reusable rule:
```

## Boundaries

- No transcript rewrite; no lessons that were not in the work.
- Do not write files unless asked — the retro is for the user's own notes.
- Learning note, not a stakeholder status report.
