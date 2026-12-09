---
name: weekly-skill-review
description: Cluster learning notes into themes and pick one deliberate practice focus. Use at the end of a week or module, when turning retros, error autopsies, or lab notes into next-week practice, or when asking what patterns keep showing up in your own notes.
---

# Weekly Skill Review

Turn **scattered retros and error notes** into one deliberate-practice plan for the next stretch of work. Synthesize many learning moments into 2–4 themes, one focus, and a short practice plan — not a performance review essay, not a second copy of the journal.

## When to use

Activate this skill when the user wants to **synthesize** multiple learning moments into next-week focus. Typical signals:

- End of week / end of module day-block / "Friday review" / "before next sprint."
- They want to turn scattered retros, error autopsies, or lab notes into deliberate practice.
- They ask what to practice next, what patterns keep showing up, or how to prioritize learning from their own notes.
- They paste two or more short retros/errors and ask for themes + one focus.

Point the agent at **whatever notes they actually keep** — there is no required filename. Chat paste, a folder of markdown, or a learning log all work.

## Trigger decision table

| Signal | Use skill? | Do instead |
|---|---|---|
| "It's the end of the week — review my retros and pick one practice focus." | ✅ Yes | — |
| "Here are three short notes from this week; cluster themes and tell me what to train." | ✅ Yes | — |
| "Turn my error digests into a deliberate practice plan for next week." | ✅ Yes | — |
| "Write a retro for the task we just finished." | ❌ No | Use Post-Task Retro (single task) |
| "This stack trace just failed; run an autopsy." | ❌ No | Use Error Autopsy (single incident) |
| "Plan tomorrow's implementation steps for feature X." | ❌ No | Task planning, not learning synthesis |
| "Invent a curriculum from scratch" (no notes provided) | ❌ No | Ask for 2–3 short notes/retros first |

## Steps

1. **Gather inputs.** Ask for or use pasted retros, error autopsies, lab reflections, or linked note paths. If nothing is provided, ask for 2–3 short items before proceeding.
2. **Re-read for patterns.** Skim for repeated blockers, wins, and emotional/time pressure cues — not for prose quality.
3. **Cluster into 2–4 themes.** Name each theme in plain language; cite which notes support it (lightly).
4. **Pick one deliberate practice focus** for the next week. Prefer the theme that is frequent *and* improvable with a small drill.
5. **Define practice:** 1–3 concrete actions (when to trigger Post-Task Retro / Error Autopsy, a constraint, a check).
6. **Park the rest:** list themes explicitly deferred so the user does not feel everything is "failing."

**Stop condition:** Stop after the five blocks (Inputs used, Themes, Next week's practice focus, How I'll practice, Parked for later) are filled. Do not grade the user, do not pick more than one primary focus, do not expand into a curriculum.

## Output format

Unless the user requests another shape, use:

```markdown
## Inputs used
- …

## Themes
1. … (supported by: …)
2. …
3. …

## Next week's practice focus (one)
- Focus:
- Why this one:

## How I'll practice
1.
2.
3.

## Parked for later
- …
```

### Worked micro-example

```markdown
## Inputs used
- 3 retros pasted in chat (auth refresh, RAG eval, CI flake)
- 2 error autopsies (KeyError in serializer, flaky Redis timeout)

## Themes
1. Debugging under time pressure — jumping to fixes before restating the symptom (supported by: serializer autopsy, CI flake retro).
2. Missing "should not trigger" tests on timers/refresh logic (supported by: auth retro, RAG eval retro).
3. Eval gaps for retrieval quality — no baseline before tuning (supported by: RAG eval retro).

## Next week's practice focus (one)
- Focus: Write the "should not trigger" test before adding any timer/refresh/cache path.
- Why this one: Shows up in 2 of 5 notes, is concrete, and is trainable in one week with a small drill.

## How I'll practice
1. Before touching any timer/refresh/cache code, write the negative test first and watch it pass on current behavior.
2. Run Error Autopsy on the first failure of the week before proposing any fix.
3. End each lab with a four-line Post-Task Retro; note whether the negative test existed.

## Parked for later
- Retrieval eval baselines (theme 3) — revisit after the timer-test habit is stable.
- Time-pressure debugging (theme 1) — partially covered by the Error Autopsy drill above.
```

## Boundaries

- Do not invent notes the user did not provide.
- Do not pick more than one primary focus unless the user explicitly asks for a ranked shortlist (still keep #1 obvious).
- Do not turn the review into a grade or personality judgment.
- Keep output short enough to reread on Monday morning.