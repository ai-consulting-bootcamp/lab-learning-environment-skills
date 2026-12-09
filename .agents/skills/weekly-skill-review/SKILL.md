---
name: weekly-skill-review
description: >-
  Synthesizes multiple retros, error autopsies, lab notes, or learning logs into
  2-4 themes and one deliberate-practice focus. Use at the end of a week or module,
  for Friday reviews or before a sprint, when users want to turn scattered notes
  into practice, find recurring patterns, or prioritize what to learn next. Trigger
  on requests like "It's the end of the week - review my retros and pick one practice
  focus," "Here are three short notes from this week; cluster themes and tell me what
  to train," or "Turn my error digests into a deliberate practice plan for next
  week." Do not trigger on "Write a retro for the task we just finished"; use
  Post-Task Retro for a single task.
---

# Weekly Skill Review

Turn the user's own learning notes into a short plan for the next stretch of work. Use this for synthesis across multiple learning moments, not a single task retro, one active error, or ordinary task planning.

## Workflow

1. Gather the notes the user provides, names, or points to. They may be pasted, in this chat, or in files; there is no required filename. State which inputs you actually used. If none are available, ask for 2-3 short items instead of inventing a curriculum.
2. Skim for recurring blockers, wins, and time-pressure cues. Look for patterns, not writing quality.
3. Group the evidence into 2-4 plain-language themes and lightly identify which notes support each one.
4. Choose one practice focus for next week: prefer a recurring theme that can improve through a small, observable drill.
5. Suggest 1-3 concrete practice actions, then name themes to park for later.

## Default response shape

```markdown
## Inputs used
- ...

## Themes
1. ... (supported by: ...)
2. ...
3. ...

## Next week's practice focus (one)
- Focus:
- Why this one:

## How I'll practice
1. ...
2. ...
3. ...

## Parked for later
- ...
```

Keep the review brief enough to reread at the start of the week. Do not invent notes, grade the user, or turn the review into career coaching. Keep one primary focus unless the user explicitly asks for a ranked shortlist; make #1 clear if they do.
