# Weekly Skill Review Test Evidence

## Skill and installation

- **Skill:** `weekly-skill-review`
- **Installation path (workspace-relative):** `.agents/skills/weekly-skill-review/SKILL.md`

## Actual test prompt (anonymized)

The project name has been replaced with `[project name]`; the rest of the prompt is reproduced as submitted.

> I have reached the end of my current [project name] learning and workflow improvement session.
>
> During this session, I documented several observations about my AI-assisted Instagram content production process, including a completed-task reflection and an investigation of a specific production failure.
>
> Use the existing approved learning notes in my workspace to help me understand what I have learned so far and what I should deliberately practice during my next production cycle.
>
> Identify meaningful connections between the observations and prioritize the improvement that could provide the greatest practical benefit without compromising content quality.
>
> Keep the review focused and actionable. I do not want to address every possible improvement simultaneously.
>
> Do not assume that related observations represent independent recurring incidents. Distinguish confirmed findings from hypotheses and proposed improvements that have not yet been tested.
>
> Do not invent production metrics or claim that the suggested improvements have already been proven successful.
>
> Do not generate content, execute practice exercises or modify any files yet.

## Actual five-part review output

### Inputs Used

- Review period: December 9, 2026.
- The two approved entries in `learning/learning-log.md`: the carousel image-generation reflection and the separate carousel image failure investigation.
- Both describe lab-test scenarios based on reported production problems. Time, regeneration counts, exact request details, and the final images are unavailable. The investigation mentions current reference requirements, but those reference files weren’t available here to check.

### Learning Themes

- **Human review is a useful quality check.** You manually approved the final selection after corrections. That’s a confirmed action, though the images weren’t independently inspected, so the final quality can’t be verified from these notes.
- **More prompt detail may not address a request or tool limitation.** The reflection records extra effort from expanding the prompt, without evidence that longer instructions fixed the issues. The investigation proposes request granularity and generator settings as possible causes, but confirms neither. These entries concern related carousel problems, so they don’t establish a recurring pattern or root cause.

### One Practice Focus

**Check the generation setup and validate one slide before producing the full carousel.** This could catch an output-format or visual problem early while preserving a review point for content quality. It’s a proposed workflow to test, not a proven efficiency gain.

### Practice Plan

1. Before the next run, check the generator’s output documentation or request details. **Success criterion:** you can establish whether the request returns independent images or one canvas, and what output-count setting was used—or record that it remains unknown.
2. Use one slide as a proof before generating the rest. Check portrait 4:5 format, face-free framing, watch and wrist realism, typography, and branding. **Success criterion:** the proof passes those checks before you continue. Record time and regeneration count for later review; no targets are established yet.

### Parked Topics

- Rewriting or expanding the full prompt.
- Comparing single-slide and six-slide submissions. Revisit after the output contract is understood.
- Drawing conclusions about efficiency until a production run provides time and regeneration records.

No exercises were performed and no files were changed.

## Skill activation and file-access evidence

- The test prompt asked for patterns across approved learning notes and a deliberate practice focus for the next production cycle, matching the skill’s stated trigger.
- In the activity trace, the assistant stated that it would use the weekly skill review workflow, then read `.agents/skills/weekly-skill-review/SKILL.md` before reviewing notes.
- The trace shows `rg --files learning references` returning only `learning/learning-log.md`, followed by reading that log. This established that the private reference file was not present in the searched workspace paths during this test. The review continued from the approved log entries.
- The trace supports deliberate selection and use of the skill. It does **not** independently verify automatic skill routing.

## Activation description

**Original description (installed at test time):**

> Turns multiple learning notes—such as task retrospectives, error investigations, lab reflections, or notes from this chat—into evidence-backed themes and one practical focus for the next week or work period. It activates when the user asks for a weekly learning review, patterns across notes, or what to practice next; it does not handle a single-task retrospective, active incident troubleshooting, or unrelated weekly status reports.

**Revised description (documentation proposal only; SKILL.md was not changed):**

> Use this skill when a user reaches the end of a session, week, or project phase and asks to synthesize two or more learning records—such as retrospectives, error investigations, lab reflections, or notes from the conversation—into evidence-backed themes and one practice focus for a coming work period. Keep related incidents from being counted as independent evidence; distinguish findings from hypotheses and untested improvements. Do not use it for a single-task retrospective, active incident troubleshooting, or general weekly status reporting.

This revision makes the end-of-session trigger and the evidence-handling boundary explicit, reducing reliance on the word “weekly” when no calendar week is involved.

## Test result and limitations

- **Result:** The review used the two approved learning entries, connected their related observations, chose one practice focus, and kept its exercises proposed rather than executed.
- The two entries derive from related lab scenarios, not a full week of independently measured production activities. They do not establish a recurring pattern.
- The private reference materials were reported as unavailable in the searched workspace paths during this test; the review proceeded using `learning/learning-log.md`.
- The proposed practice plan has not been executed, and efficiency benefits remain unverified. Production time, regeneration counts, failed-run request settings, and final images were unavailable.
- Automatic skill routing was not independently verified.
- This evidence records the test and review only. It contains no private reference documents, proprietary production prompt, or credentials. The project name in the test prompt is anonymized.
