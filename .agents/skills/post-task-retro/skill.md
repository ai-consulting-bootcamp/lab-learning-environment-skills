---
name: post-task-retro
description: Compact post-task learning note. Use when the user has finished, shipped, merged, or wrapped work (implementation, debugging, research, review, lab) and wants a retrospective, debrief, wrap-up, or lessons-learned capture before moving on.
---

# Post-Task Retro

Turn a **finished task** into a compact learning note the user can keep in personal notes or a learning log. Four short blocks: what finished, how it was verified, what worked / nearly failed, and one reusable rule. Not a diary, not a status report.

## When to use

Activate this skill when the user has **completed** (or deliberately wrapped) work and wants to capture the lesson. Typical signals:

- They ask for a retrospective, debrief, wrap-up, lessons learned, or "what should I remember from this?"
- They say the task is done / shipped / submitted / merged and want a short learning capture.
- They finish a lab, debug session, research pass, review, or implementation and want a structured close-out — even if they never say the word "retro."
- They ask to summarize "what I learned" before switching context.

## Trigger decision table

| Signal | Use skill? | Do instead |
|---|---|---|
| "Write a quick retro on what we just finished." | ✅ Yes | — |
| "Before I move on, capture what I learned from this lab." | ✅ Yes | — |
| "Debrief this debug session in four lines." | ✅ Yes | — |
| "Keep going — implement the next feature." | ❌ No | Still in-flight work; continue the task |
| "Help me plan the approach before I start." | ❌ No | Use a planning / goal skill |
| "Explain this error and fix it." | ❌ No | Use Error Autopsy; run a retro *after* the fix if wanted |
| Weekly / multi-day synthesis of many tasks | ❌ No | Use Weekly Skill Review |

## Steps

1. **Confirm the task is closed enough to reflect.** If work is still open, ask whether they want a mid-point note or to finish first — do not invent a fake "done."
2. **State the outcome.** Name what completed and the key file, system, or decision if it matters.
3. **State verification.** What check gave confidence (test, command, screenshot, acceptance criteria)?
4. **Extract learning.** One thing that worked; one risk or mistake; turn both into a single reusable rule or check.
5. **Keep it short.** If the task was trivial, collapse to one bullet per section. Prefer concrete over motivational fluff.

**Stop condition:** Stop after the four blocks (Outcome, What I Learned) are filled with specifics. Do not pad with a session transcript, a stakeholder status report, or generic advice.

## Output format

Unless the user requests another shape, use:

```markdown
## Outcome
- What I finished:
- How I verified it:

## What I Learned
- Worked:
- Risk or mistake:
- Reusable rule:
```

### Worked micro-example

```markdown
## Outcome
- What I finished: Added token refresh to `app/auth/session.py`; expired sessions now rotate instead of logging out.
- How I verified it: `pytest tests/test_auth.py -k refresh` (4 passed) + manual check that a 2-hour-old session stayed alive.

## What I Learned
- Worked: Reading the existing `SessionStore` interface before writing the refresh path — avoided a duplicate TTL helper.
- Risk or mistake: First attempt refreshed on every request; caught it only when the test for "no refresh within TTL" failed.
- Reusable rule: Before adding a timer/refresh path, write the "should *not* trigger" test first — it catches eager-fire bugs the happy path hides.
```

## Boundaries

- Do not rewrite the whole session transcript.
- Do not invent lessons that were not in the work.
- Do not create durable course files unless the user asks; the retro is for *their* notes or log.
- Stay learning-focused: this is not a status report for a stakeholder.