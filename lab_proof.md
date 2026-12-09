# LAB | Reflection Skills for an AI-Assisted Editorial Workflow

**Author:** Ha Son Phuong  
**Date:** December 9, 2026  
**Path:** Core path — Codex project-level skills

## 1. Lab Goal

The goal of this lab was to create and test three reflection skills for Codex. I applied them to an AI-assisted wristwatch editorial workflow: learning from completed work, diagnosing a specific failure, and reviewing learning notes to choose a practice focus.

I used AI to draft, review, and refine the skills based on my project requirements and design decisions.

## 2. Code and Supporting Files

- [Post-task Retro skill](.agents/skills/post-task-retro/SKILL.md)
- [Error Autopsy skill](.agents/skills/error-autopsy/SKILL.md)
- [Weekly Skill Review skill](.agents/skills/weekly-skill-review/SKILL.md)
- [Post-task Retro test evidence](evidence/post-task-retro-test.md)
- [Error Autopsy test evidence](evidence/error-autopsy-test.md)
- [Weekly Skill Review test evidence](evidence/weekly-skill-review-test.md)

## 3. Input and Execution

I used Visual Studio Code and Codex in this repository. I tested each skill once with a real or plausible learning moment and recorded the input and result in its evidence file.

The Post-task Retro input described a completed wristwatch carousel image-generation stage. The Error Autopsy input described a request for six separate images that sometimes returned a single grid. The Weekly Skill Review input asked Codex to synthesize two approved learning notes for a coming production cycle.

## 4. Execution Evidence

- **Post-task Retro:** The plausible completed-task scenario produced the skill’s four-part reflection. The output identified manual review as a win, repeated prompt expansion as a risk, and a one-slide proof as a reusable rule. [Detailed test evidence](evidence/post-task-retro-test.md).
- **Error Autopsy:** The plausible image-generation failure produced ranked hypotheses and a small diagnostic check. The cause remained unconfirmed because the exact generator, request settings, prompt, and failed output were unavailable. [Detailed test evidence](evidence/error-autopsy-test.md).
- **Weekly Skill Review:** The review used two approved notes and produced its five-part output, including one proposed practice focus. It did not claim a recurring pattern or measured efficiency gain. [Detailed test evidence](evidence/weekly-skill-review-test.md).

All three SKILL.md frontmatter blocks were parsed with PyYAML 6.0.4 from an existing environment. Each `name` matches its skill folder, each `description` is a non-empty string, and no placeholders or unintended backslashes were found. No packages were installed.

## 5. Final Output

The three installed skills are:

- `.agents/skills/post-task-retro/SKILL.md`
- `.agents/skills/error-autopsy/SKILL.md`
- `.agents/skills/weekly-skill-review/SKILL.md`

Examples from their outputs:

- **Post-task Retro — reusable rule:** “Before generating the full carousel, use one slide as a proof” and check its format, framing, watch realism, typography, and branding.
- **Error Autopsy — root cause:** “Unconfirmed.” The suggested next step was to check the generator’s output contract before editing the prompt.
- **Weekly Skill Review — one focus:** “Check the generation setup and validate one slide before producing the full carousel.” This was proposed for testing, not presented as a proven efficiency gain.

**Description improvements:**

- **Post-task Retro:** I made the trigger specific to completed work and learning-note requests, with boundaries for active troubleshooting and weekly synthesis; the starter’s generic example was not a verified earlier installed description.
- **Error Autopsy:** I made the trigger specific to one failure, recognizable signals, diagnostic work, and boundaries from successful-task retrospectives and weekly reviews; the starter’s generic example was not a verified earlier installed description.
- **Weekly Skill Review:** Before testing, I refined my initial following-week design line into the installed description with specific note types, request triggers, and exclusions. The evidence’s “original” matches the installed description; its later session/project-phase alternative is proposal-only and was not installed.

## 6. Failure and Limitations

The exact cause of the image-generation failure remains unconfirmed. The available evidence did not include the generator, current prompt, request settings, or failed output. Production time and regeneration counts were not measured, so no efficiency gain is established.

The Post-task Retro test did not include a negative trigger. The Weekly Skill Review exercises were not performed, and automatic skill routing was not independently verified. After the Error Autopsy test, I clarified that saving an investigation and applying a fix require approval; that revised approval behavior has not been retested.

The examples are anonymized and contain enough context to understand the tests without access to private project references or the learning log. The evidence records the limits on available production details and source notes.

## 7. Learning Reflection and Reusable Rule

**Proposed personal reflection for my review:** The Weekly Skill Review description may have been hardest to define because it needed to cover different review periods while staying quiet for status reports and single-task requests. This is an inference from the authoring changes, not a claim about my personal experience.

The tests support separating evidence from hypotheses, checking a small diagnostic point before expanding prompts, and measuring effort before claiming an efficiency improvement.

My reusable rule for future AI projects is to record the test input, actual output, activation evidence, and limitations, then retest meaningful changes before claiming that revised behavior works.

## Completion Status

All mandatory lab steps are complete: three skills were installed in Codex’s project-level skills directory, each was run at least once, and the outputs and description changes were documented. YAML frontmatter was validated. The testing limitations above remain part of the submission. No optional skills were created.
