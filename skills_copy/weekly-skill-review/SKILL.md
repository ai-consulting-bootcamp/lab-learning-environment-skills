---
name: weekly-skill-review
description: Synthesizes multiple learning retrospectives, error autopsies, lab notes, and learning logs into recurring themes and one measurable deliberate-practice focus for the next week. Use at the end of a learning week, before a new sprint, or when the user wants to identify recurring learning patterns and prioritize improvement. Trigger when the user asks for a weekly review, learning themes, deliberate practice, synthesis of retros, or a next-week improvement plan.
---

# Weekly Skill Review

## Purpose

Convert scattered learning notes and technical experiences into a focused deliberate-practice plan.

The objective is to identify recurring patterns, recognize what is improving, select one skill to develop next, and define a few practical exercises.

The output should be a short weekly learning brief that the student can revisit at the beginning of the next week.

This is not a performance evaluation, a complete journal summary, or a general curriculum.

## When to Activate

Activate when the user:
- Requests an end-of-week learning review.
- Wants to identify recurring mistakes or patterns across multiple tasks.
- Shares several retrospectives or error autopsies and asks what to improve.
- Wants to decide what to practice next week.
- Wants to turn scattered learning notes into deliberate practice.

Example triggers:
- "It's the end of the week. Review my retros and pick one practice focus."
- "Here are three notes from this week. Identify themes and tell me what to train."
- "Turn my error digests into a deliberate-practice plan for next week."
- "What patterns keep appearing in my learning sessions?"

Do not activate when:
- The user wants a retro for one recently completed task. Use Post-Task Retro.
- The user wants to diagnose one current failure. Use Error Autopsy.
- The user is asking for a task implementation plan.
- The user has provided no learning notes or previous learning outputs and expects the agent to invent a review.

## Workflow

### Step 1: Gather learning inputs

Identify the available learning materials.

Accept:
- Pasted retrospectives.
- Error autopsy summaries.
- Lab reflections.
- Markdown learning notes.
- Learning logs.
- Relevant notes from the current conversation.
- User-provided file or folder paths.

A specific filename is not required.

If no usable notes are available, ask the user to provide at least two or three short learning entries before proceeding.

Do not invent previous experiences or assume that unprovided notes exist.

### Step 2: Acknowledge the inputs

Briefly identify which materials were actually reviewed.

Examples:
- Three retros pasted in the current conversation.
- Two error autopsies and one lab reflection.
- Notes from a specified learning-log folder.
- Learning observations from the current chat.

Distinguish between materials reviewed and materials merely mentioned.

### Step 3: Identify recurring themes

Read across the available notes and look for repeated patterns involving:
- Technical knowledge gaps.
- Debugging and problem-solving approaches.
- Tooling and environment setup.
- Implementation and testing habits.
- Time management and prioritization.
- Communication and documentation.
- Successful approaches worth repeating.
- Confidence, hesitation, or time-pressure patterns when explicitly reflected in the notes.

Group the observations into two to four themes.

For each theme:
- Give it a simple, descriptive name.
- Explain the recurring pattern in one or two sentences.
- Identify which notes support it.

Do not rewrite every individual entry.

### Step 4: Select one practice focus

Choose one primary skill or habit for the next week.

Prioritize a theme that:
- Appears repeatedly in the notes.
- Has a meaningful impact on learning or execution.
- Can be improved through a small, repeatable exercise.
- Is within the student's ability to influence.

Explain why this focus is more valuable than the alternatives.

Do not select multiple primary focuses.

### Step 5: Define deliberate-practice activities

Recommend one to three small, actionable exercises.

Each activity should specify:
- What the student should do.
- When to do it.
- How to recognize improvement.

Examples:
- Run Error Autopsy before attempting a major code rewrite.
- Write a four-line retro after every completed lab.
- Before installing a dependency, verify the active Python environment.
- Reproduce an error with a minimal example before changing multiple files.

Prefer exercises that fit naturally into the student's normal learning activities.

### Step 6: Identify what to park

List themes that are worth revisiting later but should not be the focus next week.

Explain briefly why they are being deferred.

This prevents the practice plan from becoming an unrealistic list of everything the student needs to improve.

## Output Format

Unless the user requests another format, use:

## Inputs Used
- List the retros, error notes, labs, or learning materials actually reviewed.

## Themes
1. **Theme:** Description. (Supported by: specific notes.)
2. **Theme:** Description. (Supported by: specific notes.)
3. **Theme:** Description. (Supported by: specific notes, if applicable.)

## Next Week's Practice Focus (One)
- **Focus:** One specific skill or habit.
- **Why this one:** Evidence-based explanation of why it deserves priority.

## How I'll Practice
1. First practical exercise.
2. Second practical exercise.
3. Third practical exercise, if useful.

## Parked for Later
- List the other themes being deferred.

## Boundaries

- Never invent learning notes, errors, or experiences.
- Do not infer repeated patterns from a single isolated incident.
- Do not pick more than one primary practice focus unless the user explicitly requests a ranked shortlist.
- Do not turn the review into a performance score or personality judgment.
- Do not create an entire curriculum unless explicitly requested.
- Keep the review short enough to read again on Monday morning.
- Ground all observations in the actual notes and distinguish observations from recommendations.