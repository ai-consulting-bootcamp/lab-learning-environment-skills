## Start here

- [ ] Use this file as the review entry point.
- [ ] Open [post-task-retro/SKILL.md](.agents/skills/post-task-retro/SKILL.md) first.
- [ ] Before submitting, confirm the PR contains only lab files and no secrets.

## Lab goal

Build and test three Codex skills for reflecting on finished work, diagnosing failures, and choosing a weekly practice focus.
(screenshot: [proof_images/step1_folder_tree.png](proof_images/step1_folder_tree.png))

## Post-task retro

Installed at [`.agents/skills/post-task-retro/SKILL.md`](.agents/skills/post-task-retro/SKILL.md).

**Description improvement.** I replaced broad wrap-up keywords with a request to capture learning after completed or deliberately paused work.

**Test prompt**

> I fixed a CSV import that dropped blank rows. My first test missed the bug because the file had no blank rows. I made a three-row fixture with a blank middle row, reran the import after the fix, and confirmed all three rows came through. What should I remember from this?

**Actual output**
(screenshot: [proof_images/post_task_retro_test.png](proof_images/post_task_retro_test.png))
```markdown
## Outcome

- I fixed the CSV import so it preserves blank rows.
- I reran the import with a three-row fixture that had a blank middle row and confirmed all three rows came through.

## What I Learned

- The small fixture made it easy to see whether the import dropped the blank row.
- My first test missed the bug because its input had no blank rows.
- Next time, I’ll put the exact edge case in the smallest useful fixture and check that the test fails before the fix and passes after it.
```

**Result.** The response kept the two sections, captured the reported verification, and produced a reusable rule. It omitted the individual bullet labels from the template.

## Error autopsy

Installed at [`.agents/skills/error-autopsy/SKILL.md`](.agents/skills/error-autopsy/SKILL.md).

**Description improvement.** I replaced broad debugging keywords with a concrete failure and a request to understand why it happened.

**Test prompt**

> `pytest` passes locally but fails in CI with `FileNotFoundError: fixtures/sample.csv`. Help me figure out why.

**Actual output**
(screenshot: [proof_images/error_autopsy_test.png](proof_images/error_autopsy_test.png))
```markdown
## Symptom

`pytest` passes locally, but CI reports `FileNotFoundError: fixtures/sample.csv`. The current lab workspace contains no Python tests, CSV fixture, or CI workflow. The same error appears as an example in the `error-autopsy` skill.

## Hypotheses (ranked)

1. The CSV exists on your machine but is missing from the commit CI checked out.
2. CI starts pytest from a different working directory, so the relative path `fixtures/sample.csv` points somewhere else.

## Smallest check

In the repository that ran CI, check the exact failed commit. If the fixture should live at the repository root, run `git ls-tree -r --name-only <CI_SHA> -- fixtures/sample.csv`. Empty output means that commit does not contain the fixture at that path. If it prints the path, check the working directory of the CI step that runs pytest.

## Root cause

Unverified. The current workspace has no failing test or workflow to inspect.

## Fix or next action

If the fixture is missing from the commit, commit it at the expected path. If CI resolves the path from a different directory, anchor the fixture path to the test file using `Path(__file__).resolve().parent` and the relative path from there.
```

**Result.** The response ranked two plausible causes, proposed checking the exact CI commit first, and marked the root cause as unverified. The input was hypothetical, so the proposed check was not run against a failed CI commit.

## Weekly skill review

Installed at [`.agents/skills/weekly-skill-review/SKILL.md`](.agents/skills/weekly-skill-review/SKILL.md).

**Description improvement.** I replaced generic study-planning keywords with a request to review multiple notes from a week or module and choose one practice habit.

**Test prompt**

> Here are three notes from this week:
>
> 1. I edited before reading the traceback and spent ten minutes on the wrong file.
> 2. I guessed at a CI path before checking the working directory.
> 3. I fixed a CSV bug faster after making a three-row fixture that reproduced it.
>
> What should I practice next week?

**Actual output**
(screenshot: [proof_images/weekly_skill_review_test.png](proof_images/weekly_skill_review_test.png)) 
```markdown
## Inputs used

Your three notes on the traceback, the CI working directory, and the CSV fixture.

## Theme

The order mattered. Editing before reading the traceback cost you ten minutes in the wrong file. Guessing the CI path skipped a direct check of the working directory. Reproducing the CSV bug with three rows helped you fix it faster.

## Next week’s practice focus

**Do one small check before editing.** It’s the same habit that would have caught the first two assumptions and helped you move faster on the CSV bug.

## How I’ll practice

- **Cue** — A failure shows up and I’m about to change something.
- **Action** — Do the smallest check that can confirm or rule out my first guess.
- **Tracking** — For the next three failures, jot down the check I ran and mark whether I ran it before my first edit. Aim for 3 out of 3.
```

**Result.** The response tied one theme to all three notes and gave one practice focus with a cue, action, and a measurable target.

## Reusable rule for the next lab

When something fails, capture the exact symptom and run one small check before editing.
