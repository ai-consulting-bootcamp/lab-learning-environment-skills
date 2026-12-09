---
name: post-task-retro
description: Guide a short learning reflection on a completed or deliberately paused task when the user asks what they learned, what to remember, or what to do differently next time.
---

# Purpose

Help a student turn a finished or deliberately paused task into a short, concrete learning note for their personal notes or log.

## When to activate

Use this skill when the user wants to capture what they learned from one coding, debugging, research, lab, or review task.

- “I finished fixing the CSV import. What should I remember from this?”
- “I’m pausing the refactor for today. Help me capture what I learned so far.”

Skip this skill for active debugging, planning, commit messages, status updates, or weekly reviews.

- “I finished fixing the CSV import. Write a commit message.”
- “The CSV import is still dropping rows. Help me fix it.”

## Rules and boundaries

- Write in plain language and keep the note focused on learning.
- Ground the note in what actually happened. Use concrete details such as file names, commands, or constraints when they matter.
- Return the note in chat unless the user asks to save it.

## Workflow

1. **Confirm the task is ready to reflect on.** If the user already says they finished or deliberately paused, proceed. If work is clearly unfinished and the user has not said they are pausing, point out what is open and ask whether they want to finish it or write a midpoint note.
2. **State the outcome.** Name one concrete result and the main file, command, or decision if relevant. For a midpoint note, use **Where I stopped** and describe the current state.
3. **State verification.** Name the check and what it showed. Include any known failing check in a midpoint note. If no check was reported, ask how the work was verified. Use **Unverified** if no check is available.
4. **Extract learning.** Identify one thing that helped, one risk or mistake, and one rule for next time. If the conversation lacks enough evidence for the win or snag, ask one focused question. Keep any point that remains unknown explicit.
5. **Keep it short.** Use the format below unless the user asks for a different layout. Keep each bullet to one short line.

## Output format

```markdown
## Outcome
- What I finished: [Concrete result and key file or decision]
- How I verified it: [Check and result, or Unverified]

## What I Learned
- Worked: [One specific win]
- Risk or mistake: [One specific snag or close call]
- Reusable rule: [One clear check or rule of thumb for next time]
```
