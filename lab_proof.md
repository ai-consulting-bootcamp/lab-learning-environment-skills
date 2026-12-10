# Lab Proof: Reflection Skills

## 1. Goal and artifact

**Goal:** Author three reflection skills (`post-task-retro`, `error-autopsy`, `weekly-skill-review`) and install them in Codex.

**Artifacts:**
- Three `SKILL.md` files
- `check_skills.py`
- `check_skills_output.txt`

**Installed at:**
- `~/.agents/skills/post-task-retro/SKILL.md`
- `~/.agents/skills/error-autopsy/SKILL.md`
- `~/.agents/skills/weekly-skill-review/SKILL.md`

**Copies for review:** `skills_copy/`

## 2. One input and evidence per skill

- **post-task-retro**
  - Input: "Write a quick retro on what we just finished."
  - Trigger phrase: "retro"
  - Evidence: Codex generated an outcome and learning summary, distinguishing what was verified from what was only illustrative.

- **error-autopsy**
  - Input: "The test failed. Hypothesize and give me the smallest check."
  - Trigger phrase: "test failed" / "hypothesize" / "smallest check"
  - Evidence: Codex identified a likely missing PyYAML dependency, proposed an alternative explanation involving different Python environments, and suggested `python3 -m pip show PyYAML` as the smallest check.

- **weekly-skill-review**
  - Input: "It's the end of the week. Review my retros and pick one practice focus."
  - Trigger phrase: "review my retros" / "practice focus"
  - Evidence: Codex identified the theme of matching evidence to claims and selected one practice focus: run and record one targeted check before drawing a conclusion.

- **check_skills.py**
  - Recorded output: `OK`, `OK`, `OK` (see `check_skills_output.txt`).
  - A later test encountered an `import yaml` failure before the script could read the skill files.
  - These are separate runs and should not be treated as contradictory proof that the later run passed.

- **`/skills` screenshot:** Attach the screenshot showing the installed skills, if available.

## 3. Final output (one example from each skill)

### post-task-retro

**Outcome**
- Finished: Listed all eight skills available in the session, described when to use each, and gave an invocation example.
- Verified: Checked the list against the session's skill catalog. The example was illustrative and wasn't run.

**What I learned**
- Worked: One-line descriptions made it easy to scan the list by task.
- Risk: An example can be mistaken for a tested invocation.
- Reusable rule: Check skill names against the session catalog and distinguish usage examples from verified runs.

### error-autopsy

**Leading hypothesis:** PyYAML is missing from the Python environment that ran the checker.

**Possible explanation:** PyYAML was installed under a different interpreter or virtual environment.

**Smallest check:** Run `python3 -m pip show PyYAML`, using the same Python executable used for the checker.

The response also asked for the first failure line if the actual run produced a different error.

### weekly-skill-review

**Inputs reviewed:** One retro from the `/skills` walkthrough, the `check_skills.py` error autopsy, and the saved checker output.

**Themes:** Match evidence to claims and record what each check actually covered.

**Next week's practice focus:** Run and record one targeted check before drawing a conclusion.

**Practice:** For the next three skill edits or debugging sessions, write down the claim to verify, run one check that directly addresses it, and record the result in one sentence.

## 4. One failure, limitation, or unanswered question

The later checker run stopped at `import yaml`, before reading any `SKILL.md` files. The likely issue was that PyYAML was unavailable in the Python environment used for that run, or was installed under a different interpreter.

The earlier saved checker output reported three `OK` results. The difference between the two runs still needs to be understood and verified.

## 5. One reusable rule

**Run a targeted check before claiming something is verified.** Clearly distinguish an illustrative example, a successful validation, and an unverified assumption.

## Description change

I made skill descriptions more explicit about **when** the skill should activate, **what** it should produce, and the phrases a user might naturally say to trigger it.