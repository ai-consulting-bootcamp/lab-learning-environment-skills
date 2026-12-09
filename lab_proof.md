# Lab Proof: Reflection Skills

**Client:** Claude Code (VS Code extension)
**Skills location:** user level, `~/.claude/skills/`, so the skills load in every project rather than only in this repo.

## 1. Installed skills

```text
$ ls -l ~/.claude/skills/*/SKILL.md
-rw-r--r--  1811  ~/.claude/skills/post-task-retro/SKILL.md
-rw-r--r--  2279  ~/.claude/skills/error-autopsy/SKILL.md
-rw-r--r--  1885  ~/.claude/skills/weekly-skill-review/SKILL.md
```

The installed files live outside this repo, so copies are in [`skills/`](./skills/) for review. `diff` confirms they match the installed versions byte for byte:

| Skill | Installed path | Copy in this repo |
|---|---|---|
| Post-task retro | `~/.claude/skills/post-task-retro/SKILL.md` | [skills/post-task-retro/SKILL.md](./skills/post-task-retro/SKILL.md) |
| Error autopsy | `~/.claude/skills/error-autopsy/SKILL.md` | [skills/error-autopsy/SKILL.md](./skills/error-autopsy/SKILL.md) |
| Weekly skill review | `~/.claude/skills/weekly-skill-review/SKILL.md` | [skills/weekly-skill-review/SKILL.md](./skills/weekly-skill-review/SKILL.md) |

## 2. Validation (Step 5)

- **Discovery:** Claude Code listed each skill as available straight after its `SKILL.md` was saved, with no restart needed. Each was then invoked successfully.
- **YAML:** I parsed each frontmatter with PyYAML in a throwaway virtual environment.

| Check | post-task-retro | error-autopsy | weekly-skill-review |
|---|---|---|---|
| Exactly one `SKILL.md` in the folder | ✅ | ✅ | ✅ |
| Frontmatter parses as YAML | ✅ | ✅ | ✅ |
| Has `name` and `description` | ✅ | ✅ | ✅ |
| `name` matches the folder name | ✅ | ✅ | ✅ |
| Description length (limit 1024 characters) | 519 | 627 | 553 |
| No links to course materials | ✅ | ✅ | ✅ |

## 3. What I changed in each `description` so it triggers

- **post-task-retro:** I added "even if they never say 'retro'" and listed the moments that count as finished work (implementation, debugging, a lab, research, a review). I also added a "Do not use" clause that sends unfinished work to `error-autopsy` and multi-day synthesis to `weekly-skill-review`.
- **error-autopsy:** I listed the concrete failure signals (stack trace, failing test, red CI, broken install, wrong output, "it worked yesterday") instead of the word "debug" alone. I also excluded feature work, refactors, finished work and multi-error reviews, so it doesn't fire on every coding request.
- **weekly-skill-review:** I tied it to time cues (week's end, Friday review, before a new sprint) and to synthesis cues ("what patterns keep showing up", "what to practice next"). A single task or a single error is excluded and sent to the other two skills.

## 4. One example output per skill

### Post-task retro
![post-task-retro loaded by a natural-language phrase in a fresh session](screenshots/post-task-retro-trigger.png)

```markdown
Outcome
What I finished: I installed three reflection skills (post-task-retro, error-autopsy, weekly-skill-review) in ~/.claude/skills/, so they load in every project. Copies are in skills/, and a diff showed they match the installed files exactly. The evidence is written up in lab_proof.md.
How I verified it: Claude Code listed each skill as soon as its SKILL.md was saved, with no restart, and each one ran when called directly. PyYAML in a throwaway virtual environment parsed all three frontmatters. Each has a name that matches its folder and a description under the 1024-character limit (519, 627 and 553 characters).
What I Learned
Worked: Each description names the moments it should fire on and has a "Do not use" clause that hands those cases to the other two skills. That keeps the three from overlapping. error-autopsy was the hardest because almost any coding request could look like debugging.
Risk or mistake: I assumed my environment instead of checking it. The first YAML check failed with ModuleNotFoundError: No module named 'yaml' because the python3 first on my PATH is miniconda 3.14, which has no PyYAML. Separately, the tests only called each skill directly, so they don't prove that natural wording picks the right skill.
Reusable rule: Run which -a python3 before assuming a package is installed. When something you make lives outside the repo, plan the evidence from the start: copy it in, diff the copy against the original, and record the paths.
Two things are still open in lab_proof.md:

Section 5 Result column: your request just now was the post-task-retro "should load" phrase, and that skill loaded. You can mark that row ✅. The other five trigger tests still need a fresh session.
"AI use" section: it still says _TODO_ where your own review and edits should go.
I haven't written this retro to any file. Tell me if you want it added to lab_proof.md.
```

### Error autopsy

![error-autopsy loaded by a natural-language phrase in a fresh session](screenshots/error-autopsy-trigger.png)

```
Symptom
What failed: Python code that runs import yaml.
Observable signal: ModuleNotFoundError: No module named 'yaml'. Python can't find the package at all. It isn't a code error inside the package.
Hypotheses (ranked)
PyYAML isn't installed for the python3 that actually runs. Your PATH has several Pythons.
PyYAML is installed, but under a different interpreter (Homebrew, miniconda or the system Python).
A local file or folder named yaml is hiding the real package. This is unlikely, because that usually causes an attribute error, not "not found".
Smallest check
What I ran: which -a python3; python3 --version; python3 -m pip show pyyaml
Result: python3 runs the python.org 3.12.10 at /Library/Frameworks/Python.framework/Versions/3.12/bin/python3, and pip show pyyaml reports Package(s) not found. #1 is confirmed.
which -a lists six python3 paths (four different locations, two of them listed twice). That's why hypothesis #2 keeps coming up.
Root cause (one line)
The python3 that runs first on your PATH (python.org 3.12 in this shell) doesn't have PyYAML installed.

Fix or next action (one line)
Run python3 -m venv .venv && .venv/bin/pip install pyyaml && .venv/bin/python your_script.py. This installs PyYAML in a project virtual environment and runs your script with that environment's Python.

Learning tag
Next time, run which python3 before assuming a package is installed. Which Python runs first depends on the shell. In the lab notes, miniconda 3.14 was first on the PATH. In this shell, python.org 3.12 is first. The cause is the same, but the interpreter is different.

Lab side note: this was the error-autopsy "should load" test from section 5 of lab_proof.md, and error-autopsy loaded. You can mark that row ✅ along with the post-task-retro row. Four of the six trigger tests (the three "should not load" phrases and weekly-skill-review) still need to be run.

I haven't installed anything. I can create the virtual environment for you if you'd like.
```

**Fix applied:** the Step 5 validation used a scratch virtual environment with PyYAML, and it passed.

### Weekly skill review
![weekly-skill-review loaded by a natural-language phrase in a fresh session](screenshots/weekly-skill-review-trigger.png)

```markdown
I read the three notes from section 4 of lab_proof.md myself, so there's nothing for you to paste. One thing to know first: section 4 has two real notes. The third item is the earlier weekly review, and part of it is based on the Day 2 note that section 4 says was invented. I've marked that below.

Inputs used
Note 1: the Day 3 retro for lab steps 0–1 (pulling the skill briefs and creating the folders under ~/.claude/skills/).
Note 2: the Day 3 error autopsy for the PyYAML ModuleNotFoundError (python3 pointed to miniconda 3.14, which has no PyYAML).
Note 3: the earlier weekly review. Its "Day 2 401 from unloaded .env" input is invented, so I gave it less weight.
Also from this chat: today's retro, and the autopsy I just ran, where python3 pointed to python.org 3.12 instead of miniconda.
Themes
I assumed the environment instead of checking it (Note 2, Note 3, today's autopsy). The same ModuleNotFoundError came from two different Pythons depending on the shell. Even without the invented Day 2 note, this theme has two real examples.
I didn't plan how to show proof for work outside the repo (Note 1, today's retro). The skills live in ~/.claude/skills, so I had to copy them into the repo and diff them before a reviewer could see them.
My testing stopped one step short of what counts (today's retro). I called each skill directly, but the real check is whether ordinary wording triggers it. Section 5 still says _TODO_.
Next week's practice focus (one)
Focus: check the environment before I debug: which interpreter is running, which packages it has, and which config files and environment variables are loaded.
Why this one: it has the most real evidence, with two examples, and it cost the most time. A one-minute check would have prevented it.
How I'll practice
Start every Python session with a check: run which python3 && python3 -m pip show <package> before running anything. Also do it whenever I open a new terminal, because the answer depends on the shell.
Use one virtual environment per project: create .venv at the start of each lab, so it doesn't matter which python3 comes first on the PATH.
Count at the end of the week: run error-autopsy on every error and tag the environment-related ones. On Friday, count them. If there are none, the drill worked.
Parked for later
Proof for out-of-repo work: keep the "copy it in, diff it, record the paths" rule as a lab checklist item. It doesn't need weekly practice.
Finishing the tests: this is a to-do, not a habit to practise yet. Run the three "should not load" phrases in a fresh session and fill in section 5.
Lab note: your request was the weekly-skill-review "should load" phrase from section 5, and the skill loaded. All three "should load" rows can now be marked ✅. That leaves only the three "should not load" rows and the "AI use" _TODO_.
```

## 5. Trigger phrases (should / should not)

These come from each brief. The tests above invoked each skill directly. The natural-language results are filled in from a fresh session.

| Skill | Should load | Should not load | Result |
|---|---|---|---|
| post-task-retro | "Before I move on, capture what I learned from this lab." | "Keep going, implement the next feature." | _TODO_ |
| error-autopsy | "This broke after the last change and I don't know why." | "Summarize what I learned from today's successful deploy." | _TODO_ |
| weekly-skill-review | "It's the end of the week, review my retros and pick one practice focus." | "Write a retro for the task we just finished." | _TODO_ |

## 6. CFU check

1. **Lab goal and the files I changed:** the goal was to install three reflection skills in my own assistant and prove each one runs. I created `~/.claude/skills/{post-task-retro,error-autopsy,weekly-skill-review}/SKILL.md`, the copies in `skills/`, and this `lab_proof.md`.
2. **One input and its evidence:** the input was the real `ModuleNotFoundError: No module named 'yaml'`. The evidence is the error autopsy output in section 4. I ran the check it proposed (`which -a python3; python3 -m pip show pyyaml`), which confirmed hypothesis #1: miniconda's Python 3.14 is first on PATH and has no PyYAML.
3. **Final output:** three installed skills that Claude Code found and that parse as valid YAML, each with one real example output (section 4).
4. **Failure or limitation:**
   - The first attempt to validate the YAML failed because the `python3` on my PATH has no PyYAML. I got around it with a throwaway virtual environment.
   - The kick-off tests invoked each skill directly. They don't prove that natural phrasing triggers the right skill; section 5 covers that.
   - One weekly-review input is invented.
5. **Reusable rule for the next lab:** when an artifact lives outside the repo (here `~/.claude/skills`), plan how to show it from the start: copy it into the repo, `diff` the copy against the original, and paste the paths.

## 7. Explain: which description was hardest?

**error-autopsy.** Almost every coding request involves something not working, so a broad "use when debugging" description would fire constantly. I had to limit it to a *single, concrete failure signal* (trace, failing test, red CI, wrong output). I also had to state where it should not run: finished work goes to post-task-retro, and many past errors go to weekly-skill-review.

## 8. One insight about how I learn

My real error this lab came from assuming my environment (which Python, which packages) instead of checking it. A 30-second `which` check would have saved the detour, so next week's practice is checking the environment before debugging.

## AI use

Claude Code (in this session) drafted the three `SKILL.md` files from the course briefs and ran the kick-off tests and validation. _TODO: describe your own review and edits here._
