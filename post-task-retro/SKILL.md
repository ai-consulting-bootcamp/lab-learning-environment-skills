---
name: post-task-retro
description: Writes a short post-task learning retro (outcome, verification, lessons, one reusable rule) after the user has finished or deliberately stopped a piece of work such as an implementation, a lab, a research pass, a review, or a debug session once the fix works. Use it when the user asks for a retrospective, retro, wrap-up, debrief, lessons learned, learning summary, or "what should I remember from this?", or says the task is done, shipped, submitted or merged and wants to capture what they learned. Not for in-progress work, planning, or an error that is still open (use error-autopsy); for multi-day synthesis use weekly-skill-review.
---

# Post-Task Retro

Turn a finished task into a compact learning note the student can keep in a personal log.

## Steps
1. **Check the task is closed.** If work is still open, ask whether the user wants a mid-point note or wants to finish first. Never invent a "done". If an error is still open, suggest error-autopsy instead.
2. **Outcome.** Name the one concrete thing that was finished (an artifact, a decision or a verified behavior), plus the key file, system or decision if it matters.
3. **Verification.** State the check that made "done" believable: a test, command, screenshot, acceptance criterion or manual proof. If there was none, say so plainly.
4. **Learning.** Give one thing that worked and one risk or mistake, then turn them into a single reusable rule or checklist item.
5. **Keep it short.** Use about four short blocks, or one line per item for a tiny task. Prefer specifics (files, commands, constraints) to generic advice.

## Output format
Use this shape unless the user asks for another:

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
- Do not retell the session transcript.
- Only use lessons that actually came up in the work. Never invent them.
- Do not create files unless the user asks. The retro goes in their notes or log.
- Keep it about learning. It is not a status report for a stakeholder.