# Post-task Retro Skill Test Evidence

## Skill and installation

- **Skill:** `post-task-retro`
- **Installation path:** `.agents/skills/post-task-retro/SKILL.md`

## Original test input (anonymized)

> I finished image generation for a watch-style Instagram carousel. The goal was six separate, photorealistic 4:5 images for a faceless editorial identity. The run had combined-grid outputs, visible faces, inconsistent type and branding, and unrealistic watch or wrist details. I expanded the prompt repeatedly; the images improved after corrections and I manually approved the final selection. I did not record production time or regeneration count. Help me review what worked, what went wrong, and what to carry into the next carousel. Do not generate content or modify the prompt.

This is a plausible lab test scenario based on real production challenges, not a fully measured production run. The specific account name, product reference, prompt text, and private project-document contents are omitted.

## Actual four-part retrospective output

### Outcome and Verification

- The image generation stage is complete, and you manually approved the final selection after several rounds of correction. You report that the images improved.
- I haven’t inspected the final six images, so I can’t independently verify that every image is separate, 4:5, face-free, consistently branded, or anatomically convincing. Production time and regeneration count are also unknown, so efficiency can only be assessed qualitatively.

### One Win

- You reviewed and approved the final selection rather than accepting the generated images as-is. That gave you a chance to catch problems during production.

### One Mistake or Risk

- Repeatedly expanding the prompt became a source of extra effort and complexity. The images improved, but there’s no evidence that longer instructions alone resolved the format, face, branding, or realism issues.

### One Reusable Rule

- Before generating the full carousel, use one slide as a proof: check its 4:5 format, face-free framing, watch and wrist realism, and typography and branding. Record the time and regeneration count as you go, then continue once the proof passes.

The proof-slide workflow is a proposed improvement to test, not a proven efficiency gain.

## Evidence of skill activation

- The user described a completed production stage and asked what worked, what went wrong, and what to carry forward. This matches the skill’s completed-task retrospective trigger.
- Before analyzing the scenario, the assistant stated: “I’ll use the post-task retrospective skill to structure the review.”
- The assistant then read the installed `SKILL.md`, consulted the stage-relevant Wristwatch Wardrobe reference notes and historical production materials, and returned the required four sections. The user approved the reflection before it was saved.
- This is observable evidence of activation and use in the conversation. No separate runtime dispatch log was available to verify an internal automatic-routing event.

## Activation description comparison

**Original baseline available in the lab template** (`instructions.md` starter example; not confirmed as a previous version of this skill’s frontmatter):

> Activate this skill when the user needs one clear outcome.

**Revised description in the installed skill’s current frontmatter:**

> Creates a compact learning retrospective when the user has completed or deliberately stopped a task, production stage, debugging session, research pass, review, or implementation and wants a wrap-up, debrief, lessons learned, or learning note. It should not activate for requests to troubleshoot an open issue, generate content, or review multiple tasks as a weekly synthesis.

The description was improved by naming completed-work contexts and recognizable retrospective requests while clearly excluding in-progress troubleshooting, content generation, and multi-task weekly reviews.

## Files accessed during execution

The following explicit reads and image views are confirmed by the visible tool-call history; the list is not an exhaustive operating-system file-access trace:

- Read: `.agents/skills/post-task-retro/SKILL.md`
- Read: `references/wristwatch-wardrobe/reference-notes.md`
- Read for historical context: `references/wristwatch-wardrobe/production-retrospective.md`
- Read for historical context only: `references/wristwatch-wardrobe/image-generation-prompt.md` (its proprietary contents are not reproduced here)
- Viewed approved visual examples: `references/wristwatch-wardrobe/first_foto.png`, `foto_2_3_4.png`, `foto_2_3_4 (2).png`, and `last_foto.png`
- Read during evidence preparation: `.gitignore`, `briefs/post-task-retro.md`, and `instructions.md`
- Checked that `learning/learning-log.md` did not exist before creating it

A repository-wide text search was also run while locating description history, so this explicit-read list may not capture every file that the search tool scanned. The exact complete file-loading sequence cannot be confirmed from an OS-level activity trace.

## Test result and limitations

- **Result:** Positive-trigger test passed. A request for reflection after a completed production stage activated the retrospective workflow and produced the four-part output; the approved retrospective was saved.
- The proposed proof-slide gate and recording of time and regeneration count remain to be tested in a future production run. No efficiency gain is established.
- This was a plausible scenario based on user-reported challenges, not a fully measured production run. No final generated images were inspected in this test, and time and regeneration count are unavailable.
- No negative-trigger test was run.
- The evidence contains an anonymized scenario and the retrospective, plus paths and access notes. It does not reproduce confidential project documents, proprietary prompt contents, or credentials.
