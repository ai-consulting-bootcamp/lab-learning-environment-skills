# Lab Proof: Reflection Skills

**Student:** Anca Irimia
**Client:** Claude Code (VS Code extension), Windows
**Date:** 9 December 2026

## 1. Lab goal and artifacts

**Goal:** Turn three skill briefs (post-task retro, error autopsy, weekly skill review) into installable skills, then prove that each one triggers and runs once on a real learning moment.

**Artifacts changed:** three `SKILL.md` files. The tests ran with the skills installed at the user level, so Claude Code loads them in every project:

```
C:\Users\Anca\.claude\skills\
├── post-task-retro\SKILL.md
├── error-autopsy\SKILL.md
└── weekly-skill-review\SKILL.md
```

A project-level copy is also in this submission, at `.claude\skills\` in this repo, which Claude Code loads when it is opened in this folder (see `folder structure.png`):

```
lab-learning-environment-skills\.claude\skills\
├── post-task-retro\SKILL.md
├── error-autopsy\SKILL.md
└── weekly-skill-review\SKILL.md
```

To make the skills easy to review (the `.claude` folder is hidden in some file browsers), the same three files are also at the root of this repo:

- [`post-task-retro/SKILL.md`](post-task-retro/SKILL.md)
- [`error-autopsy/SKILL.md`](error-autopsy/SKILL.md)
- [`weekly-skill-review/SKILL.md`](weekly-skill-review/SKILL.md)

Each file has YAML frontmatter with `name` and `description`, followed by the steps, the output format and the boundaries from its brief.

**Evidence that the skills are installed and discovered:** `skills print screen.png`. In a new session, Claude Code lists all three skills from `~/.claude/skills`.

## Lab steps completed

| Step | What I did | Evidence |
|---|---|---|
| Step 1: Choose your stack and create the folder tree | Chose Claude Code (VS Code extension) and created `post-task-retro/`, `error-autopsy/` and `weekly-skill-review/` in `C:\Users\Anca\.claude\skills\` | `folder structure.png`, section 1 |
| Step 2: Skill 1 — Post-task retro | Turned the brief into [`post-task-retro/SKILL.md`](post-task-retro/SKILL.md) (frontmatter + 5 steps + output format + boundaries). Kick-off test: finished a tiny task (`hello.py`), then asked "Done, it works. Before I move on, what should I remember from this?" without saying "retro". The skill loaded and produced the 4-part retro. | `post task retro.png`, example output 2 |
| Step 3: Skill 2 — Error autopsy | Turned the brief into [`error-autopsy/SKILL.md`](error-autopsy/SKILL.md). Kick-off test: a real "Python was not found" error. The skill loaded, ran the smallest checks and found the root cause. | `error autopsy.png`, example output 1 |
| Step 4: Skill 3 — Weekly skill review | Turned the brief into [`weekly-skill-review/SKILL.md`](weekly-skill-review/SKILL.md). Kick-off test: three short notes from this week. The skill loaded, clustered themes and picked one practice focus. | `weekly skills review.png`, example output 3 |
| Step 5: Validate YAML and discovery | Checked that each file starts with `---` frontmatter containing `name` and `description`, opened a new session, and asked which skills are available. All three were listed and each one later loaded on its own. | `skills print screen.png` |

## 2. Test runs (one real input per skill)

All three tests ran in one Claude Code session, on a real problem that came up during the lab. Each skill loaded on its own (a green `<skill-name> skill` line), without being called by name.

| Skill | Trigger phrase I used | Loaded? | Screenshot |
|---|---|---|---|
| error-autopsy | "This broke and I don't know why: 'Python was not found; run without arguments to install from the Microsoft Store'" | Yes | `error autopsy.png` |
| post-task-retro | "Done, it works. Before I move on, what should I remember from this?" (the word "retro" is not used) | Yes | `post task retro.png` |
| weekly-skill-review | "It's the end of the week. Here are my notes, what should I practise next week?" + 3 short notes | Yes | `weekly skills review.png` |

### Example output 1: error-autopsy

**Symptom:** `python hello.py` failed with "Python was not found; run without arguments to install from the Microsoft Store".

**Smallest checks the skill ran:**
1. Listed every `python` on PATH (`Get-Command python -All`). The only result was `C:\Users\Anca\AppData\Local\Microsoft\WindowsApps\python.exe`, a 0-byte Windows Store shortcut.
2. Searched the usual install folders. A full Python was found in `C:\Users\Anca\anaconda3\python.exe`.
3. Ran the script with that Python directly. Output: `Hello, Ironhack!`

**Root cause:** Python (Anaconda) was installed, but not on PATH, so Windows answered with its Store shortcut instead.
**Fix:** Run Python from Anaconda (Anaconda Prompt, or `conda init powershell` once) instead of reinstalling.

### Example output 2: post-task-retro

```markdown
## Outcome
- What I finished: hello.py (in Ironhack LABS\week 2\day 3) runs and prints
  "Hello, Ironhack!". My Anaconda Python now works when I type python.
- How I verified it: I ran Anaconda's python.exe directly and it printed the
  right output. After the fix I ran python in my own terminal and it worked.

## What I Learned
- Worked: Checking which python the terminal actually runs settled it in one
  step. The only one on PATH was the 0-byte Windows Store shortcut, while the
  real Python was in anaconda3.
- Risk or mistake: Python was assumed to be missing after searching only the
  usual install folders. I nearly reinstalled Python when it was already there.
- Reusable rule: When Windows says "Python was not found", run where python
  (or Get-Command python -All) before installing anything. If it only shows
  WindowsApps\python.exe, Python isn't on PATH. Use the Anaconda Prompt or run
  conda init powershell once.
```

### Example output 3: weekly-skill-review

**Input notes:**
- Mon: Lab M2.02, forgot that sets don't keep order, test failed.
- Wed: "Python was not found". Anaconda wasn't on PATH, Windows used the Store shortcut.
- Fri: Skills lab. My skills didn't load because they were in the wrong folder.

**Output (shortened):**
- **Themes:** (1) Where the computer looks for things: the code was fine, but the tool looked somewhere else (Wed, Fri). (2) Assumptions about how Python types behave (Mon).
- **Next week's practice focus (one):** Before debugging the code itself, check where the tool is looking: which program runs and which folder it reads from.
- **How I'll practise:** run `where python` and `pwd` first on any "not found" or "didn't load" error; once a day at lab start, confirm `python --version` points to Anaconda; with every new error-autopsy, include "wrong location or path" as a hypothesis and count how often it is the cause.
- **Parked for later:** Python type behaviour (order, duplicates in sets, dicts and lists).

## 3. Trigger tests (positive and negative)

| Skill | Should load | Should not load |
|---|---|---|
| post-task-retro | "Done, it works. Before I move on, what should I remember from this?" | "Keep going, add a second function to hello.py." (work still in progress) |
| error-autopsy | "This broke and I don't know why: …" | "Write a quick retro on what we just finished." (the work is done and nothing is broken) |
| weekly-skill-review | "It's the end of the week. Here are my notes, what should I practise next week?" | "Explain this error and fix it." (one open error, not a week of notes) |

## 4. What I changed in each description so it would trigger correctly

- **post-task-retro:** I changed "debug session" to "a debug session **once the fix works**" and replaced "Error Autopsy" / "Weekly Skill Review" with the exact skill names (`error-autopsy`, `weekly-skill-review`), so the retro does not fire while a bug is still open and the agent knows exactly which skill to send the user to.
- **error-autopsy:** I replaced "Post-Task Retro" / "Weekly Skill Review" with the exact skill names and kept concrete phrases users really type, such as "this broke and I don't know why" and "why is this failing", so it loads on a pasted error even when the user never says "autopsy" (this is the phrase that triggered it in my test).
- **weekly-skill-review:** I replaced "Post-Task Retro" / "Error Autopsy" with the exact skill names and listed "end of a week", "Friday review" and "what to practice next", so one fresh retro or error goes to the other two skills and only a set of notes triggers the weekly review.

**Hardest description:** `post-task-retro`. It has to trigger without the word "retro" (e.g. "what should I remember from this?"), but stay quiet mid-task and not compete with `error-autopsy`, because "debug session" fits both skills.

## 5. Failure, limitation or open question

- **Failure on the way:** At first the skills didn't load at all, because the `SKILL.md` files were in the lab folder (`week 2\day 3`) instead of the skills folder (`C:\Users\Anca\.claude\skills`). Copying them there and starting a new session fixed it.
- **Limitation:** All three tests ran in the same session and on the same problem (Python not on PATH), so the skills were tested on a narrow set of inputs. The next step is to test each one on a different task and to run the negative phrases above to confirm they stay quiet.

## 6. Reusable rule for the next lab

**Before saying "it's missing" or "it's broken", check where the tool is looking:** which program runs (`where python`), which folder I'm in (`pwd`), and whether the files are where the client loads them from.

## 7. Insight about how I learn

My mistakes this week weren't in the code, but in assumptions about the environment (paths, folders, which program runs). Writing a retro right after the fix turned a lost hour into a one-line rule I can reuse.

## Screenshots

**Skills discovered in a new session**

![Skills listed in Claude Code](skills%20print%20screen.png)

**Folder structure**

![Skill folders](folder%20structure.png)

**error-autopsy loaded on a real error**

![error-autopsy run](error%20autopsy.png)

**post-task-retro loaded after a finished task**

![post-task-retro run](post%20task%20retro.png)

**weekly-skill-review loaded on a week of notes**

![weekly-skill-review run](weekly%20skills%20review.png)

## AI use

I wrote the skill drafts from the briefs and used AI (Claude) to review them (trigger risks, cuts, a clearer description line) and to help put this proof together, as the lab's "Prompt Discipline" section allows.
