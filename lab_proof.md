# Lab proof: Reflection Skills

## 1. Goal and the artifact I changed

**Goal:** install three reflection skills in my own coding assistant and run each once on a real learning moment.

**Client:** Claude Code (VS Code extension). Claude Code loads user-level skills from `~/.claude/skills/<name>/SKILL.md`, so the skills work in every project, not only in this repo.

| Skill | Installed at (live copy the agent loads) | Copy in this repo |
|---|---|---|
| Post-task retro | `~/.claude/skills/post-task-retro/SKILL.md` | [skills/post-task-retro/SKILL.md](./skills/post-task-retro/SKILL.md) |
| Error autopsy | `~/.claude/skills/error-autopsy/SKILL.md` | [skills/error-autopsy/SKILL.md](./skills/error-autopsy/SKILL.md) |
| Weekly skill review | `~/.claude/skills/weekly-skill-review/SKILL.md` | [skills/weekly-skill-review/SKILL.md](./skills/weekly-skill-review/SKILL.md) |

The repo copies are for review only. The agent does not read them or the course briefs at runtime.

```text
$ ls ~/.claude/skills/
error-autopsy   post-task-retro   weekly-skill-review   ...
```

Screenshots:

- [`screenshots/skills_installed.png`](./screenshots/skills_installed.png): the skills folder in Finder or the terminal
- [`screenshots/skill_triggered.png`](./screenshots/skill_triggered.png): Claude Code showing "Launching skill: …" for one skill

## 2. Step 5: YAML and discovery check

```text
$ python3 -c "yaml.safe_load(frontmatter)"  # run for each SKILL.md
skills/error-autopsy/SKILL.md        OK  error-autopsy        515 chars
skills/post-task-retro/SKILL.md      OK  post-task-retro      521 chars
skills/weekly-skill-review/SKILL.md  OK  weekly-skill-review  481 chars
$ diff -r skills/post-task-retro ~/.claude/skills/post-task-retro   # no output: identical
```

- [x] Three folders, each with one `SKILL.md`, in `~/.claude/skills/`
- [x] Each has `name` and `description` frontmatter that parses as YAML
- [x] Discovery: after a restart, Claude Code lists all three in its available skills, with my descriptions
- [x] No runtime link to course materials

## 3. Test runs (one per skill)

### 3.1 Post-task retro

**Input (trigger phrase, no word "retro"):** "I just finished yesterday's lab: refactored a hacky product description generator into small testable functions with clear error messages. What should I remember from this?"

**Evidence:** Claude Code printed `Launching skill: post-task-retro`. It re-ran the tests to check the "verified" line (`20 passed in 0.33s`).

**Output:**

```markdown
## Outcome
- What I finished: refactored product_generator.py into small single-purpose functions with WHAT/WHERE/what-to-do error messages; OpenAI calls isolated in one injected wrapper class.
- How I verified it: `python -m pytest -q` → 20 passed in 0.33s (fake client, no API key), plus captured runs on malformed / wrong-key / invalid-product inputs in evidence/.

## What I Learned
- Worked: keeping the network in one injected class made every other function testable in milliseconds.
- Risk or mistake: a run where every product failed still exited 0, so CI would have called it success. Fixed with exit code 2 and a test.
- Reusable rule: after the happy path passes, run an "everything fails" input and check the exit code, not just the printed messages.
```

### 3.2 Error autopsy

**Input (real error from the day-2 lab):** "This broke and I don't know why. `python -m pytest` crashed at collection with: ModuleNotFoundError: No module named 'httpx'. openai is installed and `python product_generator.py` itself starts fine."

**Evidence:** `Launching skill: error-autopsy`. The skill ran its smallest check for real:

```text
$ pip show openai | grep Requires
Requires: anyio, httpx2, jiter, pydantic, sniffio, typing-extensions
$ python3 -c "import httpx"
ModuleNotFoundError: No module named 'httpx'
```

**Output:**

```markdown
## Symptom
- What failed: pytest collection of test_product_generator.py
- Observable signal: ModuleNotFoundError: No module named 'httpx', but the main script, which also uses openai, runs fine.

## Hypotheses (ranked)
1. The installed OpenAI SDK no longer depends on `httpx`, so it is not installed; only the test file imports it directly.
2. pytest runs under a different Python/venv than `python product_generator.py`.
3. httpx is installed but shadowed by a local file/folder named httpx.

## Smallest check
- Do this next: `pip show openai | grep Requires` and `python -c "import httpx"`
- Result: Requires lists `httpx2` (openai 3.63.0), and `import httpx` fails → confirms #1, kills #2.

## Root cause (one line)
The test imported `httpx` to build fake API errors, but openai 3.x depends on `httpx2`, so `httpx` was never installed.

## Fix or next action (one line)
Import whichever is available (`try: import httpx2 as httpx / except ImportError: import httpx`).

## Learning tag
Next time, check what the library actually depends on (`pip show`) before assuming a transitive package is there.
```

### 3.3 Weekly skill review

**Input:** "It's the end of week 2. What patterns keep showing up and what should I practice next week?" plus three notes: the retro above, the autopsy above, and one plausible note (nearly missing a rubric item because I only read `instructions.md`).

**Evidence:** `Launching skill: weekly-skill-review`

**Output:**

```markdown
## Inputs used
- Retro: day-2 lab (exit code 0 on all-fail run)
- Error autopsy: httpx vs httpx2 ModuleNotFoundError
- Note: rubric.md vs instructions.md

## Themes
1. Assuming "it ran" means "it worked" (supported by: 1, 2): exit code 0 hid failures; a dependency was assumed to exist.
2. Checking the real acceptance criteria (supported by: 3, partly 1): the grader reads rubric.md, CI reads exit codes.

## Next week's practice focus (one)
- Focus: verify against the real "done" check before I call something finished.
- Why this one: it appears in all three notes and a 2-minute habit fixes it.

## How I'll practice
1. Before starting each lab: open rubric.md first and copy its items into a checklist in lab_proof.md.
2. Before committing: run one failure-path input and check `echo $?`, not only the printed output.
3. When an import fails: run `pip show <package>` first, then error-autopsy.

## Parked for later
- Saving partial results during long batch runs (from the day-2 still-open list).
```

## 4. What I changed in each `description` so it triggers

| Skill | Change |
|---|---|
| Post-task retro | I added the phrases people actually say after a task ("wrap-up", "debrief", "lessons learned", "what should I remember from this?") and the words "even if they never say 'retro'", because the test phrase above never says "retro" and still triggered it. |
| Error autopsy | I listed concrete failure signals (stack trace, failing test, red CI, broken install, "this broke and I don't know why") instead of only "bugs", so a pasted traceback is enough to load it. |
| Weekly skill review | I made it about *several* notes ("multiple notes", "end of a week or module", "Friday review"), so a single finished task goes to post-task-retro instead. |

All three descriptions also end with a "Do not use for …" sentence that names the sibling skill, so the three stay apart.

### Positive and negative triggers

| Skill | Should trigger | Should NOT trigger |
|---|---|---|
| Post-task retro | "Done with the lab, what should I remember?" | "Plan the steps for tomorrow's lab" |
| Error autopsy | "pytest fails with ModuleNotFoundError, why?" | "Add a --model flag to the script" |
| Weekly skill review | "Here are my notes from this week, what should I practice?" | "Write a retro for the task I just finished" |

## 5. Explain: hardest description

**Weekly skill review** was the hardest. "What did I learn?" sounds like a retro, and an error list sounds like an autopsy. The fix was to make the trigger about *several* notes and a *time boundary* (end of week or module), and to point the other cases to the sibling skills in the description.

## 6. CFU

- **Goal and artifact:** three `SKILL.md` files in `~/.claude/skills/`, copied to [`skills/`](./skills/).
- **Input and evidence:** one real input per skill (section 3); each run printed `Launching skill: <name>`.
- **Final output:** the three outputs in section 3.
- **Failure / limitation:** skill selection depends on the model reading the description, so I cannot prove a skill will *never* trigger by mistake. I only tested one positive phrase per skill for real; the negative phrases in section 4 are not yet tested. The third weekly-review note is plausible, not real.
- **Reusable rule:** write the description from the user's real words ("what should I remember from this?"), not from the skill's name, and end it with "Do not use for …".

## 7. Insight about how I learn

My mistakes this week were not about writing code. They were about calling something "done" before I checked it against the real check (exit code, dependency, rubric). A skill that asks "how did you verify it?" catches this better than rereading my code.
