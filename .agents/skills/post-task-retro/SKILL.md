---
name: post-task-retro
description: Produces a concise four-part post-task learning note after finishing or deliberately stopping implementation, debugging, research, review, or a lab. Activate on requests for a retrospective, wrap-up, debrief, lessons learned, learning summary, or "what should I remember from this?" after completed work—even without the word "retro." Do not activate for in-progress tasks, open bug troubleshooting, pure Q&A, or weekly multi-note reviews.
---

# Post-Task Retro

## Steps
1. Confirm the task is closed enough to reflect. If work is still open, ask whether the user wants a mid-point note or to finish first—do not invent a fake "done."
2. State the concrete outcome: name what finished and reference the key file, command, system, or decision.
3. State how it was verified: specify the test, command, output, or manual check that proved "done."
4. Extract learning: identify one specific thing that worked and one specific risk or mistake, then turn both into one reusable rule or checklist item.
5. Keep it concise: roughly four short blocks, or collapse to one bullet per line if the task was trivial. Prefer concrete details over generic advice.

## Output Format
Unless the user requests another shape, respond with:

## Outcome
- What I finished:
- How I verified it:

## What I Learned
- Worked:
- Risk or mistake:
- Reusable rule:

## Boundaries
- Do not summarize the entire session transcript or list every click.
- Do not invent lessons that did not occur during the task.
- Do not create or modify course/repo files unless explicitly requested; the output is for personal notes or a learning log.
- Stay learning-focused rather than writing a stakeholder status report.
- Do not handle active failures (use `error-autopsy`) or multi-day note synthesis (use `weekly-skill-review`).