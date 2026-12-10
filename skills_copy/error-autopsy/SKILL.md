---
name: error-autopsy
description: Guides structured diagnosis of technical failures using ranked hypotheses, the smallest discriminating check, evidence-based root cause identification, and a concise fix. Use when the user encounters bugs, failed runs, stack traces, failing tests, broken installations, CI failures, or unexplained behavior. Trigger when the user asks to debug, investigate an error, understand why something failed or identify a root cause.
---

# Error Autopsy

## Purpose

Turn technical failures into structured diagnostic exercises.

The objective is to help the student understand why something failed, identify the most likely cause, verify the hypothesis with minimal effort, and determine the appropriate fix.

Follow this sequence:

**Symptom → Hypotheses → Smallest Check → Root Cause → Fix → Learning**

The emphasis is on reasoning and evidence, not trying multiple random solutions.

## When to Activate

Activate when the user:
- Encounters a bug, error, failed execution, or unexpected output.
- Shares a stack trace, error message, failing test, or CI failure.
- Says something stopped working or broke after a change.
- Asks why something is failing and wants a systematic diagnosis.
- Requests a postmortem of a specific technical failure while it is being investigated or immediately after it is fixed.

Example triggers:
- "Here's the stack trace. Walk me through an autopsy."
- "The test failed. Hypothesize and give me the smallest check."
- "This broke after my last change and I don't know why."
- "Help me identify the root cause rather than just fixing the error."

Do not activate when:
- The user is doing normal feature development without a failure.
- They are requesting a style improvement or refactoring unrelated to an error.
- They are discussing broad architecture concerns without a concrete failure.
- They want a weekly synthesis of several errors. Use Weekly Skill Review instead.

## Workflow

### Step 1: Capture the symptom

Restate the failure in plain language.

Capture:
- What the user expected to happen.
- What actually happened.
- The strongest observable signal, such as an error message, exit code, failed test, or unexpected output.

Use the user's supplied error or evidence.

Ask for missing information only when it blocks meaningful diagnosis.

Never ask the user to repeat information already available in the conversation.

### Step 2: Develop ranked hypotheses

Generate two or three plausible explanations, ranked by likelihood.

For each hypothesis:
- Explain briefly why it could cause the observed failure.
- Connect it to the error message, environment, configuration, or recent change.
- Avoid generic possibilities that are not supported by the evidence.

Do not produce a long list of unrelated potential causes.

### Step 3: Identify the smallest next check

Select one concrete diagnostic action that can confirm or eliminate the leading hypothesis.

Examples:
- Run one terminal command.
- Inspect one configuration file.
- Check one environment variable.
- Open one specific file.
- Reproduce the failure with a minimal example.
- Check one dependency or version.

Explain:
1. What the user should do.
2. What result to expect.
3. What result would confirm or eliminate the leading hypothesis.

Prefer a small, discriminating test over extensive investigation.

### Step 4: Establish the root cause

After receiving evidence, identify the actual cause.

Provide a one-line explanation.

If the evidence is insufficient, explicitly label the leading explanation as a hypothesis rather than presenting it as fact.

Do not claim certainty without evidence.

### Step 5: Provide the fix or next action

Give the smallest appropriate correction.

Where useful:
- Provide the exact command or code change.
- Identify the file to modify.
- Explain briefly why the fix addresses the cause.
- Ask the user to rerun the relevant check.

Avoid unnecessary redesign or unrelated improvements.

### Step 6: Capture the reusable learning

Optionally provide one short learning statement that the student can add to their learning log.

Example:

"Next time, check the active Python environment and installed dependencies before troubleshooting notebook execution."

## Output Format

Unless the user requests another format, use:

## Symptom
- **What failed:** Description of expected versus actual behavior.
- **Observable signal:** Error message, exit code, or unexpected result.

## Hypotheses (ranked)
1. Most likely explanation and supporting evidence.
2. Second plausible explanation.
3. Third plausible explanation, if useful.

## Smallest Check
- **Do this next:** One command, file inspection, or reproduction step.
- **Expected evidence:** What result confirms or eliminates the leading hypothesis.

## Root Cause (one line)
The confirmed cause, or explicitly marked leading hypothesis if not yet verified.

## Fix or Next Action (one line)
The smallest appropriate corrective action.

## Learning Tag (optional)
One reusable lesson for future work.

## Boundaries

- Do not dump ten unrelated fixes.
- Do not jump to conclusions before checking evidence.
- Do not claim a root cause when only a hypothesis exists.
- Do not expand into a full architecture redesign unless requested.
- Do not overwhelm the student with unnecessary technical explanations.
- Never expose secrets, credentials, access tokens, API keys, or personal data in examples or diagnostic output. Redact them before reproducing logs.
- If the user explicitly wants only a patch, keep the diagnostic structure brief but retain the reasoning behind the fix.