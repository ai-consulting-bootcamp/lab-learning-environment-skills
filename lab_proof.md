# Lab proof: Reflection Skills

## Skill 1: post-task-retro
Path: ~/.claude/skills/post-task-retro/SKILL.md
Trigger phrase: "write a summary of learned skills"
What I changed in the description: replaced unrelated dinner phrases with "wrap-up" and "write a summary of learned skills".

Output:
```
Outcome
- What I finished: I wrote post-task-retro/SKILL.md and installed it in ~/.claude/skills/. There is an identical copy in the lab repo, not yet committed.
- How I verified it: I typed "write a summary of learned skills" in Claude Code. The skill loaded and produced this note.

What I Learned
- Worked: Putting an exact trigger phrase in the description made the skill load without my naming it.
- Risk or mistake: I only tested a phrase copied word for word from the description. That doesn't show it loads on other wording, such as "I'm done, what should I remember?", or stays quiet when it should. The brief asks for it to work even when nobody says "retro".
- Reusable rule: Test each skill with one exact phrase, one reworded phrase and one phrase that should not trigger it.
```

One improvement: test it with reworded phrases.

## Skill 2: error-autopsy
Path: ~/.claude/skills/error-autopsy/SKILL.md
Trigger phrase: "I got an error: cp: cannot stat 'SKILL.md': No such file or directory"
What I changed in the description: added examples (missing file, rejected option) and removed quotes that broke the line.
Quiet test: "Explain what this repo is for" did not load the skill.

Output:
```
Symptom
cp: cannot stat 'SKILL.md': No such file or directory. cp couldn't find the source file in the folder where you ran it.

Guesses
1. Wrong working directory: you ran cp SKILL.md ... from the repo root, but the file is in a subfolder.
2. File missing or misnamed: for example, skill.md, or never saved.

Smallest check
- There is no SKILL.md in the repo root. The files are at error-autopsy/SKILL.md and post-task-retro/SKILL.md.
- Both exist with the correct name, so guess 2 is ruled out.

Cause and fix
The cause is almost certainly the working directory. I couldn't find your exact cp command in your recent shell history, so I can't confirm which folder you were in. pwd will show you.
The part to fix is the source path. Using full paths makes it work from any folder.
```

One improvement: have it ask which folder I was in before naming a cause.

## Skill 3: weekly-skill-review
Path: ~/.claude/skills/weekly-skill-review/SKILL.md
Trigger phrase: "It is the end of the week. What should I practise next?"
What I changed in the description: replaced a list of example problems with the moment I would ask for it.
Quiet test: "Explain what this repo is for" did not load the skill.

Output:
```
Themes
1. Frontmatter that parses (notes 1 and 3): blank lines before --- broke one skill, and quote marks in a description nearly broke another.
2. Knowing where I am before I run a command (note 2): cp failed because you were in the wrong folder.

Practice focus
Writing valid SKILL.md frontmatter. It is the only theme that came up twice.

How I will practise
1. Break a scratch copy of a skill and fix it.
2. Use one safe description format.
3. Check the top of the file after every edit.

Parked for later
- Wrong folder: it has only happened once.
```
(Output shortened.)

One improvement: make the Output section say what to show, not how to work.

## Closing
Lab goal: write, install and test three reflection skills.
Limitation: I mostly tested phrases close to the wording in each description.
Reusable rule: after every edit, check the frontmatter, reinstall and test again.
