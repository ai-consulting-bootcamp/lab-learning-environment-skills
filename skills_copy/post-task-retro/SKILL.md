---
name: post-task-retro
description: <Produces a compact post-task learning retrospective that captures the completed outcome, verification method, specific wins, risks or mistakes, and one reusable lesson. Use after finishing implementation, debugging, research, reviews, labs, or other completed work. Trigger when the user asks for a retrospective, wrap-up, debrief, lessons learned, learning summary, or reflection after finishing a task.>
---

# Post-Task Retro

## Purpose

Turn a completed task or deliberately stopped piece of work into a short, reusable learning note.

The goal is to help the student retain practical knowledge and improve how they approach similar tasks in the future.

Focus on what happened, how completion was verified, what worked, what nearly failed, and what should be done differently next time.

This is a learning note, not a project status report or session transcript.

## When to Activate

Activate when the user:
- Asks for a retrospective, debrief, wrap-up, or lessons learned.
- Says a task, lab, implementation, or debugging session is finished and wants to capture the learning.
- Wants to summarize what they learned before moving to another task.
- Asks for a short reflection on completed work.

Example triggers:
- "Write a quick retro on what we just finished."
- "Before I move on, capture what I learned from this lab."
- "Debrief this debugging session in four lines."
- "What should I remember from completing this task?"

Do not activate when:
- The user is still implementing or debugging and wants to continue.
- They only want an explanation or technical fix.
- They are asking for a weekly or multi-day learning synthesis.
- A specific failure is still being investigated. Use Error Autopsy instead.

## Workflow

### Step 1: Confirm the task is sufficiently complete

Determine whether the task is finished or deliberately stopped.

If work is still in progress, ask whether the user wants a midpoint reflection or prefers to finish first.

Never describe unfinished work as completed.

### Step 2: Capture the outcome

Identify one concrete result:
- What was created, changed, fixed, tested, or decided?
- Which file, repository, tool, system, or deliverable was involved?

Avoid describing every action taken during the session.

### Step 3: Capture verification

Identify the evidence that supports completion.

Examples:
- A successful command or test.
- A clean Git status.
- A successful execution.
- A passing test suite.
- A verified output or screenshot.
- Confirmation against acceptance criteria.

Do not claim something was verified if it was not.

### Step 4: Extract practical learning

Capture two specific observations:

**Worked:** Identify one approach, decision, or action that was effective.

**Risk or mistake:** Identify one mistake, misunderstanding, inefficient step, or potential failure.

Then convert these observations into one reusable rule or checklist item.

The reusable rule should be actionable and applicable to similar future tasks.

### Step 5: Keep the retro compact

Target four short blocks or approximately four concise lines for a small task.

Prioritize specific details over generic motivational advice.

## Output Format

Unless the user requests another format, use:

## Outcome
- **What I finished:** One concrete completed result.
- **How I verified it:** The command, test, check, or evidence.

## What I Learned
- **Worked:** One specific approach that was effective.
- **Risk or mistake:** One specific issue or potential failure.
- **Reusable rule:** One practical lesson to apply next time.

## Boundaries

- Do not rewrite the entire conversation or task history.
- Do not invent outcomes, verification evidence, or lessons.
- Do not turn the retro into a stakeholder status report.
- Do not create or modify permanent course files unless explicitly requested.
- Keep the tone practical, constructive, and learning-focused.
- If information is missing, acknowledge the gap rather than filling it with assumptions.