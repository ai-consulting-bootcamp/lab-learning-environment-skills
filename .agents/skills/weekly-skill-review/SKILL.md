---
name: weekly-skill-review
description: Turns multiple learning notes—such as task retrospectives, error investigations, lab reflections, or notes from this chat—into evidence-backed themes and one practical focus for the next week or work period. It activates when the user asks for a weekly learning review, patterns across notes, or what to practice next; it does not handle a single-task retrospective, active incident troubleshooting, or unrelated weekly status reports.
---

# Weekly Skill Review

## Purpose

Turn learning from multiple experiences into one deliberate practice focus for the next week or work period. Keep the review concise, evidence-based, and actionable.

Use it at the end of a week, module, or project phase, before the next sprint, or whenever the user asks to find patterns across learning notes and choose what to practice next. No fixed calendar week is required.

## Inputs and Review Period

- Use `learning/learning-log.md` as the primary source of approved notes when available.
- Also use notes, retrospectives, error investigations, lab reflections, paths, or conversation excerpts the user provides. There is no required filename.
- Identify the review period and the specific inputs used, including relevant evidence limitations.
- If no suitable notes are available, ask the user for two or three short examples. Do not invent learning experiences.

## Review Procedure

1. Read only the relevant notes. Look for learning evidence and patterns, not prose quality.
2. Extract supported observations, successful practices, mistakes, unresolved questions, and proposed rules. Distinguish confirmed findings from hypotheses and improvements that have not been tested.
3. Group observations into two to four plain-language themes when the evidence supports them. Briefly identify which notes support each theme and why it matters. Do not count multiple notes about the same or related incident as independent recurring evidence. If evidence is too limited, say so rather than inventing themes.
4. Select exactly one deliberate practice focus. Consider its impact, relevance, evidence, frequency where independently supported, and whether it can be improved with practical exercises.
5. Recommend one to three concrete exercises. State what to do and an observable success criterion for each. Do not schedule or execute the exercises.
6. Park other worthwhile topics so the plan stays focused. Keep the review short enough to reread at the start of the next work period.

## Wristwatch Wardrobe Context

Only when the notes concern Wristwatch Wardrobe, possible themes include editorial or factual accuracy; visual identity, typography, watch fidelity, or anatomy; prompts, model and tool capabilities, production workflow, or quality control; correction effort; and alt text quality or accessibility. These are examples, not a checklist. Prioritize reducing unnecessary effort without compromising editorial quality, technical accuracy, or corporate identity. Do not assume that adding prompt instructions is the right solution.

### Project References

When Wristwatch Wardrobe requirements are relevant and private references are available, read `references/wristwatch-wardrobe/reference-notes.md` first. Treat the latest owner-approved requirements as authoritative over historical recommendations. Consult only supporting documents or images needed for the learning theme. If private references are unavailable, continue with the supplied learning notes and disclose relevant limitations. Do not rely on private references for general reviews.

## Output Format

Keep the review concise and use these five sections:

### Inputs Used
- Name the review period, notes considered, and relevant evidence limitations.

### Learning Themes
- State two to four supported themes where the material allows, with brief supporting evidence and significance. Distinguish findings, hypotheses, and untested improvements.

### One Practice Focus
- Name exactly one capability or workflow improvement and briefly explain its priority.

### Practice Plan
- Give one to three exercises, each with an observable success criterion.

### Parked Topics
- List useful improvements deferred for now.

## Boundaries

- Do not invent notes, measurements, recurring patterns, or test results. Do not treat a grade, performance rating, or personality judgment as a learning theme.
- Do not turn the review into a detailed root-cause investigation or an individual task retrospective. Do not present unconfirmed hypotheses or untested improvements as established facts.
- Do not choose multiple primary practice focuses or produce an extensive improvement plan.
- Do not conduct unrelated weekly status reporting, scheduling, or career coaching.
- Do not automatically execute or schedule exercises, or modify production prompts, brand guidelines, project files, or existing skills.

## Documentation

Present the review in the conversation first and end by explicitly asking whether the user wants it saved. Only after explicit approval, append the review with its date and period to `learning/learning-log.md`. Preserve existing entries and distinguish proposed practice activities from completed ones.
