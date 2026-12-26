# Lab Proof — Reflection Skills Lesson

## Goal and client

This lab authors three reflection skills for Codex. The repository copies live
under [`.agents/skills`](./.agents/skills), and matching installed copies are
placed in the active user skills directory:

- `~/.agents/skills/post-task-retro/SKILL.md`
- `~/.agents/skills/error-autopsy/SKILL.md`
- `~/.agents/skills/weekly-skill-review/SKILL.md`

Each skill has YAML frontmatter with a discriminating `name` and `description`.

## Trigger tests and sample outputs

### Post-task retro

Positive trigger: “I finished refactoring the parser; help me capture what I learned.”

Negative trigger: “The parser throws a KeyError; help me find the cause.” This
belongs to Error Autopsy.

Sample output:

```text
Done: Split parsing from file I/O and verified the valid input path.
Worked: Small helpers made the parser testable without an API call.
Learned: Error messages need both the function and the input path.
Next: Add one test for malformed JSON before changing the prompt.
```

Description improvement: it says “after a task” and includes indirect phrases
such as “what I learned,” so the skill can trigger without the word “retro.”

### Error autopsy

Positive trigger: “The script failed with JSONDecodeError on line 4. I do not know why.”

Negative trigger: “Summarize the three things I practiced this week.” This
belongs to Weekly Skill Review.

Sample output:

```text
Failure: JSONDecodeError at products.json line 4.
Hypotheses: malformed comma; truncated file; wrong file selected.
Smallest check: inspect line 4 and run a JSON parser against that exact file.
Root cause / fix: a trailing comma was present; remove it and rerun validation.
```

Description improvement: it names stack traces, failed runs, and “this broke,”
which covers natural bug reports without attracting normal retros.

### Weekly skill review

Positive trigger: “Here are two retros and an error note from this week. What should I practice next week?”

Negative trigger: “The test failed just now; diagnose this traceback.” This
belongs to Error Autopsy.

Sample output:

```text
Themes: clearer boundaries; tests before integration; more useful diagnostics.
Focus: practice writing one smallest-check test before changing code.
Practice: for each bug, write the hypothesis and one distinguishing check.
Check: review whether next week’s notes contain that check before a rewrite.
```

Description improvement: it explicitly requires multiple notes or a week-end
review, keeping it quiet for one isolated task.

## Validation

All three `SKILL.md` files were checked for frontmatter, required fields, and
the absence of unfinished placeholders. The samples above are plausible
kick-off runs using the required output shapes.

## Learning insight

The hardest description was Weekly Skill Review because it must recognize a
collection of learning notes without stealing single-error or single-task work
from the other two skills.

## Limitation

The lab environment does not provide a built-in skill simulator, so the sample
runs verify the trigger language and output contract manually. A live Codex
session should be refreshed before relying on automatic discovery.

## Reusable rule

Keep each skill narrow: completed work, active failure, or multiple notes—but
never all three.
