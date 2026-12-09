# Lab Proof: Reflection Skills

## 1. Installed Skill Paths & Discovery
- **Stack:** OpenAI Codex (VS Code)
- **Paths:**
  - `.agents/skills/post-task-retro/SKILL.md`
  - `.agents/skills/error-autopsy/SKILL.md`
  - `.agents/skills/weekly-skill-review/SKILL.md`
- **Discovery Verification:** Verified all three skills appear under `Project` skills when typing `$` in Codex, and confirmed a plain coding prompt (`Write a simple Python function to reverse a string`) does not false-trigger them.

---

## 2. Skill 1: `post-task-retro`
- **What was set/changed in `description` so it triggers correctly:** Added explicit trigger phrases ("after finishing work, wrapping up a lab, debriefing, or capturing lessons learned") alongside clear exclusions ("Do not use mid-task, for open bugs, or for weekly reviews") so it only activates at task closure.
- **Example Output:**

![Post-Task Retro Test Output](<./Test 1.png>)

> ### Outcome
> - What I finished: Authored and saved all three `SKILL.md` files: `error-autopsy`, `post-task-retro`, and `weekly-skill-review`.
> - How I verified it: Confirmed all three files exist and have valid YAML frontmatter with exactly one `name` and `description`.
>
> ### What I Learned
> - Worked: Clear skill separation makes each workflow easy to discover and apply.
> - Risk or mistake: Valid headers alone do not guarantee the instructions behave as intended.
> - Reusable rule: Validate frontmatter programmatically, then test each skill against its intended use case.

---

## 3. Skill 2: `error-autopsy`
- **What was set/changed in `description` so it triggers correctly:** Specified failure-diagnosis triggers ("when something broke and you do not know why, when you want to understand the root cause") and routed completed work to `post-task-retro` so it activates reliably on unexpected errors.
- **Example Output:**

![Error Autopsy Test Output](<./Test 2.png>)

> ### Symptom
> - What failed: Python raised `KeyError: 'user_id'` after the API payload parser changed.
> - Observable signal: the code accessed a dictionary key named `user_id` that was absent at that moment.
>
> ### Hypotheses (ranked)
> 1. The parser now returns a different shape, such as `{"user": {"user_id": ...}}` instead of `{"user_id": ...}`.
> 2. The API response uses a different field name or omits `user_id` for some responses.
> 3. The parser is receiving an error payload, list, or wrapper object rather than the expected user record.
>
> ### Smallest check
> Print `type(payload)` and `payload.keys()` immediately before the failing lookup.
>
> ### Root cause (one line)
> Not established yet; the evidence currently only proves that `user_id` is missing from the dictionary being indexed.
>
> ### Fix or next action (one line)
> Compare the parser's returned shape with the failing lookup and update one side to use the same nesting and field name.
>
> ### Learning tag
> Next time, inspect the parsed object's type and keys immediately before indexing a changed API payload.

---

## 4. Skill 3: `weekly-skill-review`
- **What was set/changed in `description` so it triggers correctly:** Anchored the description on multi-note synthesis triggers ("end of a week, module, or day-block, or when someone wants to turn scattered retros/errors into a single practice focus") to distinguish it from single-task retros.
- **Example Output:**

![Weekly Skill Review Test Output](<./Test 3.png>)

> ### Inputs used
> - Retro: Skill files need frontmatter validation and real use-case testing.
> - Error Autopsy: Inspect parsed payload types and keys before indexing changed data.
>
> ### Themes
> 1. Validate assumptions at boundaries (supported by both notes).
> 2. Test behavior, not just structure (supported by the Retro).
> 3. Inspect data before using it (supported by the Error Autopsy).
>
> ### Next week's practice focus (one)
> - Focus: Add a "check before trust" step whenever a format, interface, or payload changes.
> - Why this one: It combines both lessons into one reusable habit and is easy to practice.
>
> ### How I'll practice
> 1. Before indexing or consuming changed data, inspect its type and available keys.
> 2. After changing instructions or schemas, run one realistic intended-use test.
> 3. Record a brief Error Autopsy or Post-Task Retro when an assumption fails.
>
> ### Parked for later
> - Improving the depth and coverage of test cases.
> - Developing more systematic validation checklists.
