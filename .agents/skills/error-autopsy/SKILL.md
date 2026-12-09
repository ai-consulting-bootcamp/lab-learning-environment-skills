---
name: error-autopsy
description: Investigates a specific error or failure when the user asks to debug or understand why something broke, including failed runs or tests, stack traces, unexpected outputs, and repeated failures during one production task. It ranks evidence-based causes, selects the smallest useful check, and recommends a targeted fix without applying it. It covers one incident, including a just-fixed failure, not successful-task retrospectives or weekly synthesis across multiple notes.
---

# Error Autopsy

## Purpose

Understand why one specific task failed before changing its prompt, code, tool, or workflow. Reduce unnecessary experimentation, repeated corrections, and avoidable effort by investigating the evidence before recommending a solution.

## Required Information

Use available evidence to establish:

- The expected outcome and what actually happened.
- The observable failure signal, such as an error message, exit code, or incorrect result.
- Relevant instructions, tools, and references used in the task.
- Recent changes and corrective attempts, when available.

Ask a focused question only when missing information prevents meaningful diagnosis. Do not ask for material already available.

## Procedure

1. Isolate one specific failure and summarize its expected outcome, actual result, and strongest observable symptom.
2. Review the evidence and trace the relevant workflow. Consider instructions and prompts, model or tool capability, reference materials, conflicting requirements, process design, output review, and human decisions as relevant. Do not assume the prompt caused the problem.
3. Identify and rank two or three plausible causes, tying each to the available evidence. Do not invent or add hypotheses merely to fill the list.
4. Recommend the smallest useful diagnostic check that distinguishes the leading hypotheses. State what result would support or disprove the leading hypothesis. Change one relevant variable at a time where practical.
5. Confirm a root cause only when the evidence supports it. Otherwise, state that it remains unconfirmed and preserve the unresolved hypotheses. A successful workaround alone does not prove the cause.
6. Recommend one targeted fix or next action without applying it automatically. Present the compact output below and request approval separately before saving the investigation or applying a change.

End the investigation by explicitly asking whether the user wants to save it to the learning log. If an actionable fix is proposed, request separate approval before applying it. If the root cause remains unconfirmed, prioritize the recommended diagnostic check.

## Wristwatch Wardrobe Context

The skill applies to any specific task failure. For Wristwatch Wardrobe, relevant examples include incorrect watch details or anatomy; inconsistent typography, branding, or corporate identity; combined grids instead of separate carousel slides; incorrect logo placement; factual or mechanical inaccuracies; repetitive photography; excessive generation or correction effort; and inaccurate or unsupported alt text. These examples are not a checklist for every investigation.

Do not assume every failure needs a longer prompt. Consider the model, tool capabilities, reference materials, conflicting instructions, production sequence, and expectations where relevant to the evidence.

### Project References

For Wristwatch Wardrobe investigations, read `references/wristwatch-wardrobe/reference-notes.md` first when available. Treat the latest owner-approved requirements as authoritative over historical recommendations. Consult only supporting documents and approved images relevant to the specific failure; do not load unrelated materials. If private references are unavailable, continue with user-provided evidence and clearly state what could not be verified.

## Output Format

Keep the investigation concise and focused on one incident. Use these sections:

### Symptom
- State what failed and the observable evidence.

### Hypotheses (ranked)
- Give two or three plausible causes with brief evidence-based reasoning. Do not pad the list.

### Smallest Check
- Recommend one specific diagnostic action and state what result would support or disprove the leading hypothesis.

### Root Cause
- In one concise statement, identify the confirmed cause or state that it remains unconfirmed.

### Fix or Next Action
- Give one targeted recommendation. Do not apply it automatically.

### Learning Tag
- Optionally give one short reusable lesson when supported by evidence.

## Boundaries

- Do not invent observations, test results, or confirmed root causes. Preserve uncertainty and distinguish hypotheses from findings.
- Do not claim to have inspected unavailable files, references, or images. Redact secrets and personal data in examples.
- Do not automatically modify prompts, code, tools, brand guidelines, project files, or skills.
- Do not expand one diagnosis into an unrelated investigation or broad project redesign. Recommend the smallest useful check before extensive changes.
- Do not conduct successful-task retrospectives or synthesize multiple incidents into a weekly review.
- Get separate approval before executing checks that consume paid resources, generate images, or modify files. Keep approval to apply a fix separate from approval to save the investigation.
- If the user only wants a patch after this skill has activated, keep the diagnostic structure brief and do not apply the patch without approval.

## Documentation

Present the investigation in the conversation first. Only after explicit user approval, append it to `learning/learning-log.md`. Include the date, task or production stage, symptom, ranked hypotheses, diagnostic check and result, root-cause status, recommended fix, and learning tag when applicable. Preserve unresolved hypotheses and verification limitations, preserve existing entries, and do not save rejected or unapproved investigations. Approval to save does not authorize applying the recommended fix, and approval to apply a fix does not authorize saving the investigation.
