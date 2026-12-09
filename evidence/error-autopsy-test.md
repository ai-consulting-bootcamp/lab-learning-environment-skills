# Error Autopsy Skill Test Evidence

## Skill and installation

- **Skill:** `error-autopsy`
- **Installation path:** `.agents/skills/error-autopsy/SKILL.md`
- **Test date:** 2026-12-09
- **Scenario status:** Lab test based on user-reported production problems; not a newly reproduced generation failure.

## Actual test input (anonymized transcription)

> I am experiencing a problem with a watch editorial account's Instagram workflow. The goal is six separate 4:5 carousel images, but one request describing all six slides sometimes produces a single grid image. Explicit separate-image instructions and approved visual references have not prevented it. The prompt structure, image-generation tool capability, and submission method have not been tested systematically. Investigate the plausible causes, what to check first, and the best next action. Use project materials read-only; do not generate images, spend paid generation resources, modify files, or apply fixes.

This anonymizes the account name and omits all production prompt text.

## Actual diagnostic output

### Symptom

- The expected result is six separate portrait images; the reported failure is one image containing several slides in a grid, despite instructions against grids.
- The current project standard calls for separate 4:5 images and prohibits combined grids. The production retrospective also records grid outputs after detailed instructions were added.
- The approved examples inspected are individual slide images, so they illustrate the intended look but do not establish how the generator handles a six-slide request. The workspace has a historical four-slide prompt, not the current six-slide prompt.

### Hypotheses (ranked)

1. **The request combines six slide descriptions into one image-generation task.** The generator may interpret the slides as content to arrange on a single canvas. This fits the reported grid failure; adding more “no grid” wording would not necessarily resolve that ambiguity.
2. **The generator or its current submission mode may not return six independent images from one request.** The workspace does not identify the exact tool, its output-count settings, or the failed run's request and results, so this remains plausible but unverified.

### Smallest Check

Inspect the exact generator's documentation or the last grid-producing run's request details. Find out whether one submission was set up to return six separate images or one image, and how that tool defines its output-count setting.

- If it requested one image while describing six slides, that supports a request-structure or output-count mismatch.
- If it requested six separate outputs but returned a grid, that points toward the tool's behavior or submission mode; the prompt alone is not confirmed as the cause.

### Root Cause

**Unconfirmed.** The available materials establish the intended format and a history of grid outputs, but not the current six-slide prompt, exact generator, request settings, or output record.

### Fix or Next Action

Check the generator's output contract and the failed request before editing the prompt. If it returns only one canvas per request, the most direct workflow change to consider is one generation request per slide. If it supports independent multi-image output, a later authorized run could compare single-slide and six-slide submissions while holding the prompt wording constant. No images were generated and no files were changed during the investigation.

### Learning Tag

A clear instruction about the desired images does not establish that one generation request can return that many separate assets.

## Evidence of skill activation

- The test input asked for a structured diagnosis of a specific repeated output failure, matching the skill's stated activation scope.
- The assistant stated: “I’ll use the project’s error-autopsy workflow to assess the failure from the available evidence.”
- The installed `SKILL.md` was read, and the response followed its diagnostic sequence: symptom, ranked hypotheses, smallest check, unconfirmed root cause, and next action.
- No separate runtime dispatch or routing log was available. The visible trace confirms explicit skill use, but does not independently prove that an automatic router activated it.

## Reference files and images accessed

Confirmed by visible tool-call history:

- Read: `.agents/skills/error-autopsy/SKILL.md`
- Read: `references/wristwatch-wardrobe/reference-notes.md`
- Read: `references/wristwatch-wardrobe/image-generation-prompt.md` (historical four-slide prompt)
- Read: `references/wristwatch-wardrobe/production-retrospective.md`
- Requested read: `references/wristwatch-wardrobe/original-project-prompt.md`; the displayed result was truncated.
- Viewed: `references/wristwatch-wardrobe/first_foto.png`
- Viewed: `references/wristwatch-wardrobe/foto_2_3_4.png`
- Viewed: `references/wristwatch-wardrobe/foto_2_3_4 (2).png`
- Viewed: `references/wristwatch-wardrobe/last_foto.png`
- Also read for lab and workflow context: `briefs/error-autopsy.md`, `evidence/post-task-retro-test.md`, `instructions.md`, `README.md`, `rubric.md`, and `.gitignore`.

These accesses establish which files were opened or viewed, not that the unavailable current prompt or failed generation record was inspected.

## Activation description comparison

**Original baseline available in the lab starter template** (`instructions.md`; not confirmed as an earlier version of this skill's frontmatter):

> Activate this skill when the user needs one clear outcome.

**Revised description in the installed skill's current frontmatter:**

> Investigates a specific error or failure when the user asks to debug or understand why something broke, including failed runs or tests, stack traces, unexpected outputs, and repeated failures during one production task. It ranks evidence-based causes, selects the smallest useful check, and recommends a targeted fix without applying it. It covers one incident, including a just-fixed failure, not successful-task retrospectives or weekly synthesis across multiple notes.

The description replaces a generic outcome trigger with concrete failure signals, a bounded diagnostic task, and exclusions for completed-task retrospectives and multi-incident reviews.

## Test result and remaining limitations

- **Result:** The response followed the diagnostic procedure, ranked two plausible causes, recommended a read-only check, and left the root cause unconfirmed. It did not generate images, execute the proposed check, or apply a fix.
- The available historical prompt describes four slides, not the current six-slide scenario.
- The exact image generator, request settings, and failed output record were unavailable; therefore, the root cause remains unconfirmed.
- The approved visual examples confirm individual-slide design references, not generation-tool behavior.
- The assistant did not explicitly ask for approval to save the investigation. The user separately approved documentation only before these files were updated.
- Automatic routing cannot be independently verified without a dispatch log.

## Approval wording review

The installed skill says to “request approval separately” before saving an investigation or applying a change, and its Documentation section requires explicit approval before saving. It did not explicitly direct the assistant to end the investigation with a clear approval question. At the time this test was documented, no skill change had yet been made. The initial proposed clarification was:

> End the investigation with a clear question asking whether to save it and, separately, whether to apply the recommended change; treat each as a distinct approval.

## Public-evidence content check

This test evidence contains an anonymized scenario and diagnostic output, reference filenames, and no copied production prompt, confidential strategy text, or credentials. The private learning log remains excluded by the repository's `/learning/` ignore rule.

## Post-test improvement

- **Observation:** During the completed practical test, the skill followed the diagnostic procedure but did not explicitly request approval to save the investigation.
- **Change:** Added the approved clarification to ask explicitly whether to save, request separate approval before applying a proposed fix, and prioritize the recommended diagnostic check when the root cause is unconfirmed.
- **Retest status:** This revised behavior has not yet been tested.
