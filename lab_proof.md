# Lab proof: Reflection Skills

Client: **Claude Code** (VS Code extension, Windows)

## Files in this repo

| File | What it is |
|---|---|
| `post-task-retro/SKILL.md` | Skill 1: a short learning note after one finished task |
| `error-autopsy/SKILL.md` | Skill 2: a short diagnosis when something is failing |
| `weekly-skill-review/SKILL.md` | Skill 3: themes and ONE practice focus from several notes |
| `*/TESTS.md` | My tests for each skill: phrases that should load it and should not, weak spots, fixes, re-tests |

---

## 1. Installed skills (paths)

Claude Code loads personal skills from `C:\Users\blest\.claude\skills\`. Proof (Git Bash):

```text
$ ls ~/.claude/skills/post-task-retro ~/.claude/skills/error-autopsy ~/.claude/skills/weekly-skill-review
/c/Users/blest/.claude/skills/error-autopsy:
SKILL.md

/c/Users/blest/.claude/skills/post-task-retro:
SKILL.md

/c/Users/blest/.claude/skills/weekly-skill-review:
SKILL.md
```

The installed copies are the same as the SKILL.md files in this repo. The agent does not link to course materials.

---

## 2. What I changed in each `description`, and why

- **post-task-retro:** I started the description with the moment (one whole task just finished), so it also loads when I only say "done", not only when I say "retro".
- **error-autopsy:** I started the description with the situation (something failing now, cause unknown), so a request like "add error handling" doesn't load it.
- **weekly-skill-review:** I started the description with the input (several learning notes), so "It's Friday, plan my tasks" doesn't load it.

---

## 3. One example output per skill

### post-task-retro
Input: "Done, I just submitted the lab." (a test phrase: the lab was not submitted yet at that moment)

```markdown
## Outcome
- What I finished: The Week 2 Day 3 reflection skills lab. I rewrote three skills (post-task-retro, error-autopsy, weekly-skill-review) in my own words from the reviewer notes, then submitted.
- How I verified it: I ran 13 test phrases on the first versions to find weak spots. After the rewrite I tested again, with one phrase that should load each skill and one that should not.

## What I Learned
- Worked: Starting each description with when the skill is needed made the triggers sharper: the moment for the retro, the situation for the autopsy, the input for the weekly review. Matching on words like "retro" or "error" was weaker.
- Risk or mistake: In the first versions, some rules could be obeyed word for word and still go wrong. "One sentence" came back with 3 actions in it, and "smallest check" turned into "test every Python on the computer."
- Reusable rule: Write every limit in a skill as something you can count, like "one verb" or "one command."
```

### error-autopsy
Input: "My script crashed with KeyError: 'price' and I don't know why." (a plausible error)

```markdown
## Symptom
- What failed: Your script stopped with a crash.
- Observable signal: `KeyError: 'price'`. Python looked for the key 'price' in a dictionary (or a pandas table) and it wasn't there.

## Hypotheses (ranked)
1. The name is spelled differently in the data ('Price', 'price ' or 'unit_price').
2. Only some items are missing 'price', so the script crashes when it reaches that row.
3. The script reads a different file or object than you think.

## Smallest check
- Do this next: Find the line in the traceback that says `File "...", line N`, and send that line and the first record of your data.
- What result would confirm / kill #1: 'Price' or 'price ' confirms #1. Exactly 'price' rules out #1, and #2 becomes the main suspect.

## Root cause (one line)
Still guessing. I haven't seen your script or your data yet.

## Fix or next action (one line)
Send me the full traceback and the name of the script file, and I'll read them (read-only, no changes).

## Learning tag (optional)
Next time, print the keys (`print(data.keys())` or `df.columns`) before you use a key in your code.
```

### weekly-skill-review
Input: "Here are 3 notes from this week. What patterns do you see? 1) I saved an old file over my new one. 2) My test run overwrote my real results. 3) The AI followed my words, not what I meant."

```markdown
## Inputs used
- Note 1: I saved an old file over my new one.
- Note 2: My test run overwrote my real results.
- Note 3: The AI followed my words, not what I meant.

## Themes
1. Good work got overwritten (supported by: notes 1, 2).
2. Test work and real work weren't kept apart (supported by: note 2, and partly note 1).
3. The tool did what I said, not what I meant (supported by: note 3, and partly notes 1 and 2).

## Next week's practice focus (one)
- Focus: Before anything saves or writes, check where it will write.
- Why this one: It appears in 2 of your 3 notes, and the mistake can't be undone. It's also easy to train with a small habit you can count.

## How I'll practice
1. Before saving or running: say the target file and ask, "Does something I want to keep live there?"
2. When you test: send the output to a separate name or folder (for example test_results.csv, not results.csv).
3. Daily: before a big change, make one backup or one git commit, so an overwrite can be undone.

## Parked for later
- Theme 3 (the AI followed my words, not my meaning): practise adding one sentence on *why* to your instructions.
```

---

## 4. CFU check

- **Lab goal and artifact I changed:** The goal was to build 3 reflection skills for Claude Code. I changed 3 SKILL.md files and installed them in `.claude\skills`.
- **One input or run, and the evidence:** I typed "Done, I just submitted the lab." without the word "retro", and post-task-retro still loaded (post-task-retro/TESTS.md, re-test 1).
- **The final output:** 3 SKILL.md files, installed in `C:\Users\blest\.claude\skills\`, plus a TESTS.md for each with 18 test runs in total.
- **One failure, limitation or unanswered question:** My re-tests were run in one chat, so the assistant may have known it was a test. Fresh chats would be stronger proof.
- **One reusable rule for my next lab:** Read the lab's instructions.md and rubric.md first, before starting.

---

## 5. Explain: which `description` was hardest to write?

**error-autopsy**, because "error" is a very common word. It had to load on a real failure but stay quiet on "add error handling".

---

## 6. One insight about how I learn

Small sub-steps help me understand, because one step at a time is easier to follow.

---

## 7. How the skills were made (honest note)

- First version: Claude drafted the SKILL.md files from the briefs. I tested them (12 test runs), found weak spots and decided the fixes.
- Step 5 rewrite: I chose the content of each skill from answer options Claude gave me, then re-tested.
- Claude was also used as a reviewer (trigger risks, cuts, test phrases).
