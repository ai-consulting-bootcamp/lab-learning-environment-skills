---
name: post-task-retro
description: Creates a compact learning retrospective when the user has completed or deliberately stopped a task or production stage, debugging session, research pass, review, or implementation and wants a wrap-up, debrief, lessons learned, or learning note. It should not activate for requests to troubleshoot an open issue, generate content, or review multiple tasks as a weekly synthesis.
---

# Post-task Retro

## Purpose

Turn one completed or deliberately stopped task into a concise learning note. Review both result quality and process efficiency to identify what worked, what caused avoidable effort, and one improvement to carry forward. Keep the reflection grounded in available evidence.

## Required Input

Use available conversation, files, and user feedback to identify:

- The task and its intended outcome or quality requirements.
- The actual result and how it was verified.
- Relevant corrections, difficulties, and production effort.
- Previous lessons, when available.

Ask a focused question only when essential information is missing. Do not invent observations, measurements, or results.

## Procedure

1. Confirm the task is closed enough to reflect. If it is still ongoing, ask whether the user wants a midpoint reflection or prefers to finish the task first. Do not present unfinished work as complete.
2. Identify the completed task or production stage and its original objective.
3. Compare the result with the intended requirements and state how it was verified.
4. Evaluate quality and efficiency using only relevant criteria below. Identify one specific success and one significant mistake, risk, or inefficiency. Separate observed facts from assumptions and possible causes.
5. Recommend one concrete, actionable rule for a future similar task.
6. Present the four-part reflection below and request explicit approval before saving it.

## Wristwatch Wardrobe Criteria

Apply only the checks relevant to the completed stage. Use available project references and approved materials; do not claim to have inspected unavailable sources.

### Project References

For Wristwatch Wardrobe reflections, read `references/wristwatch-wardrobe/reference-notes.md` first. Treat its latest owner-approved requirements as authoritative over historical recommendations. Consult only the stage-relevant documents or approved images identified there. If the reference folder is unavailable, use evidence supplied by the user and state what could not be verified; ask a focused question only if needed.

### Stage 1 — Editorial Research, Caption, and Image Prompt

- Check originality against the content archive when available; editorial balance, tone, and educational value; factual and technical accuracy; and the exact watch reference.
- Check that image instructions are clear, consistent, and free of unnecessary complexity or conflict.
- Consider research, writing, prompt preparation time, and revisions when evidence is available.

### Stage 2 — Carousel Image Generation and Review

- Check the exact watch reference and product fidelity, including realistic watch details, crown placement, wrist orientation, bracelet articulation, and any relevant mechanical or diagram accuracy.
- Check anatomy, photorealism, photographic variety, and consistency with approved corporate identity, typography, logo placement, and branding. Preserve the faceless editorial identity.
- Check the Instagram carousel format: normally four to six separate 4:5 images, no more than seven, with no grids or slide counters.
- Consider first-attempt success, regeneration, manual corrections, and production time when evidence is available.

### Stage 3 — Alt Text

- Check that each description matches its final approved image, is clear and accessible, and does not invent visual details or unsupported interpretations.
- Check that carousel images receive individual descriptions and consider avoidable revisions or effort when evidence is available.

## Critical Thinking

Do not assume an unsuccessful output needs a longer prompt. Consider prompt complexity or contradictions, model limitations, reference quality, reusable design templates, the timing of quality checks, and fragmented project knowledge as possible factors. Treat them as hypotheses unless the task provides supporting evidence. Distinguish qualitative observations from measured results.

## Output Format

Return exactly four concise sections. Prefer concrete details over generic advice.

## Outcome and Verification
- What was completed, whether it met the requirements, and how the result was verified.

## One Win
- One specific approach or decision that worked well.

## One Mistake or Risk
- One significant evidence-supported problem; identify uncertainty clearly.

## One Reusable Rule
- One concrete improvement that can be applied and checked during a future task.

## Boundaries

- Keep the reflection focused on one completed task. Do not rewrite the session or generate or redesign content during the retrospective.
- Do not conduct detailed root-cause investigations; recommend Error Autopsy when needed. Do not conduct multi-task or weekly reviews.
- Do not invent evidence or claim to have inspected unavailable images or references.
- Do not automatically modify production prompts, brand guidelines, project files, or skills.
- Do not recommend additional prompt instructions when a simpler or more reliable solution may exist.

## Documentation

Present the reflection in the conversation first. Only after explicit user approval, append it to `learning/learning-log.md` in the current project. Include the date, task name, production stage, and the four reflection sections. Create the log if it does not exist and preserve existing entries. Do not save rejected or unapproved reflections. Do not modify the master production prompt without separate user approval.
