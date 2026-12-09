
# Lab — Reflection Skills

**Author:** Soma Deb Das
**Date:** 9 December 2026
**Client:** OpenAI Codex in VS Code
**Installation scope:** Repository-level skills

## 1. Lab Goal

The objective was to author, install, and test three reusable
reflection skills that support structured learning, evidence-based
debugging, and deliberate practice.

The skills were authored from the three supplied Ironhack briefs,
reviewed with AI, and refined to improve trigger descriptions,
execution instructions, and scope boundaries.

## 2. Installed Skills

All three skills are located in the repository-level Codex skills
directory, `.agents/skills/`.

| Skill | Installed file |
|---|---|
| Post-task Retro | [SKILL.md](.agents/skills/post-task-retro/SKILL.md) |
| Error Autopsy | [SKILL.md](.agents/skills/error-autopsy/SKILL.md) |
| Weekly Skill Review | [SKILL.md](.agents/skills/weekly-skill-review/SKILL.md) |

The original course files were preserved unchanged.

## 3. Skill 1 — Post-task Retro

### Objective

Convert completed or deliberately stopped work into a concise,
evidence-based learning reflection and one reusable rule.

### Description improvement

I expanded the description to include deliberately stopped tasks,
wrap-ups, debriefs, and natural-language learning requests,
while excluding general Q&A, ongoing implementation, and weekly reviews.

### Positive test input

I completed my Python refactoring lab. All 24 automated tests passed.
Initially, only 6 out of 9 logging checks passed because older
function definitions remained active in Jupyter. After re-executing
the updated definitions, all 9 checks passed.

Before I move on, capture what I learned from this lab.

### Actual Codex output

- **What I finished.** I completed the Python refactoring lab
  and verified the logging behavior.
- **How I verified it.** All 24 automated tests passed, and all
  9 logging checks passed after I re-executed the updated
  function definitions.
- **What worked and what nearly failed.** Re-executing the
  definition cells loaded the refactored functions. The first
  logging run passed only 6 of 9 checks because Jupyter was
  still using older definitions.
- **Reusable rule.** After editing a function in Jupyter,
  re-run its definition cell before running any checks that
  call it.

### Negative trigger test

Input: Explain the difference between a Python list and a dictionary.

Observed output: Codex explained lists and dictionaries using
Python examples without producing a learning retrospective.

### Assessment

The positive output contained all four required reflection
components and remained grounded in the supplied evidence.

The negative response remained within the scope of general Q&A.

## 4. Skill 2 — Error Autopsy

### Objective

Diagnose a specific failure using ranked hypotheses,
a targeted diagnostic check, and an evidence-supported
root cause and fix.

### Description improvement

I added natural failure-related trigger phrases such as
"why something broke" and "it worked yesterday," while
excluding routine implementation, unrelated refactoring,
completed-task reflections, and weekly learning reviews.

### Positive test input

My Python notebook processes all three products successfully,
but only 6 out of 9 logging checks pass. Validation summaries,
successful processing messages and output persistence logs
are missing. I recently edited several function definitions.

Help me diagnose why this is failing.

### Actual Codex output — Initial diagnosis

**Symptom.** All three products process successfully, but only
6 of 9 logging checks pass. The missing messages cover
validation summaries, successful processing, and output
persistence.

**Likely causes, in order**

1. Stale function definitions in Jupyter. Editing a cell
   changes its text. The kernel updates the function only
   when you execute the cell. In your earlier run with the
   same 6-of-9 result, re-executing the updated definitions
   brought the checks to 9 of 9.
2. Logging calls skipped on the success path. A log call
   placed behind the wrong condition or after a return
   can be skipped while processing still succeeds.
3. Logger configuration. A level or handler filter could
   suppress the missing messages, especially if they
   share a level or logger.

**Smallest check.** Re-execute the edited function-definition
cells, then rerun the three-product processing cell and the
logging checks. Keep the logger settings the same for this run.
A return to 9 of 9 would reproduce the earlier fix and confirm
stale definitions for this run. If any checks still fail,
trace one missing message on the success path and check
whether its logging call is reached.

Codex stated that it could not inspect the live kernel and
that the current diagnosis remained pending.

### Follow-up diagnostic evidence

I supplied the actual evidence from my earlier refactoring lab:

- Only 2 of 10 active functions initially referenced the logger,
  as inspected using `__code__.co_names`.
- After re-executing the updated definition cells, all 10
  functions referenced the logger.
- The repeated logging tests passed 9 out of 9 checks.

### Actual Codex output — Final diagnosis

- **Root cause.** Jupyter was running stale function definitions.
  Only 2 of the 10 active functions referenced the logger.
- **Fix.** Re-executing the updated definition cells loaded
  the logger reference in all 10 functions, and all 9 logging
  checks passed.
- **Reusable rule.** After editing a function in Jupyter,
  re-execute its definition cell before running any checks
  that call it.

### Negative trigger test

Input: Explain how to create a new Python function.

Observed output: Codex explained the `def` keyword,
parameters, return values, and function calls using
a simple Python example.

No error autopsy was produced.

### Assessment and improvement

The diagnostic response separated observations, hypotheses,
verification, and the final root cause.

One limitation was that the proposed initial check included
re-execution before inspection. A smaller, read-only check
of the active function definitions would provide stronger
diagnostic evidence before applying a fix.

The final diagnosis was based on historical evidence supplied
by me, not a new inspection of the live notebook.

## 5. Skill 3 — Weekly Skill Review

### Objective

Synthesize multiple learning notes into supported themes,
one measurable practice focus, and practical exercises.

### Description improvement

I added pattern-finding and natural-language requests about
what to practice next, while excluding single-task reflections,
active debugging, routine scheduling, and curriculum planning
without learning evidence.

### Positive test input

Three learning notes from my recent AI consulting labs:

1. Prompt Engineering: Structured prompts improved output
   consistency, but some generated descriptions still
   contained unsupported claims.

2. Python Refactoring: Separating helper functions, business
   logic and API integration made the application easier
   to test. All 24 automated tests passed.

3. Error Autopsy: Logging initially passed only 6 of 9
   checks because Jupyter was running outdated function
   definitions. Inspecting the active functions and
   re-executing the updated definitions improved the
   result to 9 of 9.

Review these learning notes, identify recurring themes and
recommend one measurable deliberate practice focus for next week.

### Actual Codex output

#### Inputs used

Prompt Engineering (Note 1), Python Refactoring (Note 2),
and Error Autopsy (Note 3).

#### Recurring themes

- **Structure makes work easier to verify.** Structured prompts
  improved output consistency, and separating helpers,
  business logic, and API integration made the application
  easier to test. All 24 automated tests passed.
  (Notes 1 and 2)

- **Checks need to target the property you care about.**
  Consistent descriptions still contained unsupported claims,
  and successful product processing still left three logging
  checks failing. Checking claims against their sources and
  inspecting the active notebook definitions address those
  specific gaps. (Notes 1 and 3)

#### Next week's practice focus

**Define one targeted check before each of three lab runs.**

This addresses the gap that appeared in both prompt evaluation
and notebook debugging, where a successful-looking result
left a specific requirement unchecked. By week's end, record
the expected result, observed result, and pass or fail
decision for all three runs.

1. For a prompt run, verify every factual claim in one
   generated description against the supplied source material
   and record any unsupported claims.
2. For a notebook run, re-execute the edited definition cells,
   then record how many logging checks pass out of the total.
3. On a third lab run, choose one requirement that the main
   success check could miss and record a direct check for it.

**Parked for later.** Further refinement of prompt structure
and application boundaries.

### Negative trigger test

Input: Suggest a schedule for implementing a new feature
tomorrow. This is a task planning request, not a learning review.

Observed output: Codex generated a one-day implementation
schedule covering requirements, development, testing,
review, and contingency time.

No weekly learning synthesis was produced.

### Assessment

The output identified two supported themes, one measurable
practice focus, three exercises, and deferred themes.

A minor formatting improvement would be to display the
success measure under its own heading.

## 6. Technical Validation

I executed a Python validation script using `yaml.safe_load`
to check all three installed SKILL.md files.

The checks covered:

- File existence.
- Opening and closing YAML frontmatter separators.
- Valid YAML parsing.
- Skill names matching their folder names.
- Non-empty descriptions.
- Required Markdown sections.

### Actual terminal result

    Final validation: 3/3 skills passed

I also verified the installation paths using:

    find .agents/skills -name "SKILL.md"

Actual output:

    .agents/skills/error-autopsy/SKILL.md
    .agents/skills/post-task-retro/SKILL.md
    .agents/skills/weekly-skill-review/SKILL.md

Git status confirmed that the skill files and lab_proof.md
were new repository files.

The three files were not excluded by Git ignore rules.

## 7. Trigger Test Summary

| Skill | Positive response | Negative response | YAML |
|---|---|---|---|
| Post-task Retro | Expected reflection | General Python explanation | PASS |
| Error Autopsy | Structured diagnosis | Function explanation | PASS |
| Weekly Skill Review | Learning synthesis | Implementation schedule | PASS |

All six test prompts produced the expected response behaviour.

Response alignment alone does not independently establish
whether Codex automatically loaded a specific skill.

Skill discovery and explicit invocation should be verified
separately using the Codex skill selection menu.

## 8. Reflection

### Hardest Description to Design

Error Autopsy was the most challenging skill to define
because its description needed to recognize different
expressions of failure without triggering during routine
implementation, unrelated refactoring, or broader
learning reviews.

This highlighted the importance of balancing trigger
coverage with clearly defined activation boundaries.

### Learning Insight

I learned that an effective AI skill is more than a
reusable set of instructions. It requires a clearly
defined purpose, relevant activation conditions,
structured execution steps, expected outputs, and
explicit boundaries.

I also learned that producing the expected output does
not independently prove that a skill was loaded.
Discovery and explicit invocation provide additional
evidence of successful integration.

### Work Block Learning Notes

The following observations summarize my learning
across the completed work blocks.

- **Environment setup:** I learned how to configure
  repository-level skills in Codex and why their
  installation location matters for discovery.

- **Post-task Retro:** I learned to convert completed
  work and verification evidence into concise reflections
  and reusable learning rules.

- **Error Autopsy:** I learned to distinguish observable
  symptoms from hypotheses and confirmed root causes,
  using targeted diagnostic checks before proposing fixes.

- **Weekly Skill Review:** I learned to identify patterns
  across multiple learning experiences and translate
  them into one measurable practice focus.

- **Technical validation:** I learned to verify YAML
  frontmatter, file structure, skill discovery, and
  explicit invocation separately.

- **Trigger testing:** I learned that testing situations
  where a skill should remain inactive is as important
  as testing its intended activation scenarios.

### Reusable Rule

For every AI skill I develop, I will:

1. Define one clear purpose and expected outcome.
2. Specify activation conditions and exclusions.
3. Establish structured execution steps.
4. Define the expected output format and boundaries.
5. Test positive and negative trigger scenarios.
6. Verify installation, discovery, and execution.
7. Document observed results and remaining limitations.

### Application to Future AI Consulting Projects

These principles are transferable to designing reusable
AI workflows for business processes. Clearly defined
instructions, activation boundaries, evidence-based
validation, and documented limitations can improve
consistency, reliability, and maintainability.

The key takeaway is to verify the specific behaviour
that matters rather than assuming that a successful-looking
output proves the entire workflow is functioning correctly.

## 9. Check for Understanding (CFU)

- **Goal and artifact:** Created three reusable reflection
  skills in the repository-level Codex skills directory.

- **Input and evidence:** Tested three learning scenarios
  and three negative prompts. YAML validation passed 3/3.

- **Final output:** Three SKILL.md files and this proof document,
  containing actual Codex responses.

- **Limitation:** Correct response behaviour does not by itself
  prove automatic skill activation. The Error Autopsy also
  identified an opportunity for a smaller diagnostic check.

- **Reusable rule:** Verify the specific requirement you care
  about instead of relying on general execution success.

### Skill Discovery and Explicit Invocation

All three custom skills were discovered in the Codex
skill selection menu using the `$` prefix.

Each installed skill was explicitly selected and executed
with its corresponding learning scenario.

| Skill | Discovery | Explicit invocation | Output |
|---|---|---|---|
| Post-task Retro | PASS | PASS | PASS |
| Error Autopsy | PASS | PASS | PASS |
| Weekly Skill Review | PASS | PASS | PASS |

### Screenshot Evidence

#### 1. Post-task Retro

The screenshot confirms explicit skill selection and
a successful four-part learning reflection, including
verification evidence and a reusable rule.

![Post-task Retro execution](screenshots/01-post-task-retro.png)

#### 2. Error Autopsy

The screenshot confirms explicit skill selection,
ranked hypotheses, diagnostic evidence, root cause,
and corrective action.

![Error Autopsy execution](screenshots/02-error-autopsy.png)

#### 3. Weekly Skill Review

The screenshot confirms explicit skill selection,
two supported learning themes, one measurable practice
focus, two practical exercises, and deferred themes.

![Weekly Skill Review execution](screenshots/03-weekly-skill-review.png)

### Final Verification

- YAML validation: 3/3 skills passed.
- Skill discovery: 3/3 skills confirmed.
- Explicit invocation: 3/3 skills executed successfully.
- Positive response behaviour: 3/3 tests passed.
- Negative response behaviour: 3/3 tests passed.

Automatic skill selection was not independently confirmed.
However, all three skills were explicitly discovered,
selected, executed, and validated.

### Skill Installation and Validation Evidence

The screenshot shows the three SKILL.md files installed
in the repository-level Codex skills directory.

![Skill installation and validation](screenshots/04-skill-installation-validation.png)