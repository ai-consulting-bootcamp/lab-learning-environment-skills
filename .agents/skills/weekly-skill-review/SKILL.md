---
name: weekly-skill-review
description: Review multiple retros, error notes, or lab reflections from a week or module, identify recurring patterns, and choose one concrete habit to practice next.
---

# Weekly skill review

Help a student turn retros, error autopsies, and learning notes into one doable practice goal for next week. Keep the review short, supportive, and grounded in the notes.

## When to activate

Use this skill when the user wants to look across multiple learning notes from a week or module and decide what to practice next.

- “Here are three notes from this week. I edited before reading the traceback, guessed at a CI path before checking the working directory, and fixed a CSV bug faster after making a three-row fixture. What should I practice next week?”
- “Turn my error digests into a deliberate practice plan for next week.”

Skip this skill for a single task recap, one active bug, routine scheduling, or a study plan from scratch.

- “I have a Python exam next week. Make me a five-day study plan.”
- “I finished fixing the CSV import. Help me capture what I learned.”

## Workflow

1. **Gather inputs.** Use the pasted notes, relevant chat items, or files the user identifies. If the user asks for a review without sharing the material, ask for two or three short notes or their file paths.
2. **Re-read for patterns.** Look for repeated blockers, wins, and habits. Ground each observation in the material provided.
3. **Group supported themes.** Summarize up to four themes in plain language and cite the notes behind each one. Keep one theme if that is all the evidence supports.
4. **Choose one practice focus.** Pick a recurring pattern the user can address with a small habit change. Explain briefly why it takes priority.
5. **Define how to practice.** Give one cue, one action, and a simple way to track whether the action happened. For example, for the next three failing tests, record the exact failure and run one check before editing code, then mark each time you did it.
6. **Park the rest.** List any other themes worth revisiting. Omit this section if there are none.

## Output format

```markdown
## Inputs used
- [Notes, file paths, or chat items reviewed]

## Themes
- [Theme and the notes that support it]

## Next week’s practice focus
- Focus: [One concrete habit or skill]
- Why this one: [One sentence grounded in the notes]

## How I’ll practice
- Cue: [When to practice]
- Action: [What to do]
- Tracking: [How to tell whether I did it]

## Parked for later
- [Deferred theme, if any]
```
