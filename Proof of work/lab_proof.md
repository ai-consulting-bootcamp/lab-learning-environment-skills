# Skills Creation Proof of Work

**Client skill locations:** This session lists both copies as available. The user-level path is the cross-project installation; the workspace path is the project-scoped development copy.

**Discovery check:** After installation, I opened new Codex chats and used the skills there to confirm they were discovered. No manual client restart was performed.

## Post-Task Retro

- **User-level (cross-project):** `C:\Users\pluen\.agents\skills\post-task-retro\SKILL.md`
- **Workspace (project-scoped):** `../.agents/skills/post-task-retro/SKILL.md`
- **Example output:** After the user said they finished a refactor, the skill returned an Outcome and What I Learned note. Excerpt: "How I verified it: You reported it finished; no verification checks were shared." [Screenshot](<Check skill post task.png>)
- **Trigger evidence:** The request shown was "I finished refactoring the code."
- **Run status:** Successful across varied ways of invoking it. This example correctly noted that verification evidence had not been provided.
- **Description change:** Added the situations "I finished this task" and "I'm stopping here; capture what I learned" as triggers, while excluding in-progress work, active debugging, and weekly synthesis.

## Error Autopsy

- **User-level (cross-project):** `C:\Users\pluen\.agents\skills\error-autopsy\SKILL.md`
- **Workspace (project-scoped):** `../.agents/skills/error-autopsy/SKILL.md`
- **Example output:** Diagnosed a notebook failure after `.env` loading with ranked hypotheses and a request for the failing cell's error as the smallest check. Excerpt: "Root cause: Not confirmed yet; the saved notebook doesn't include the failure details." [Screenshot](<Check skill error autopsy.png>)
- **Trigger evidence:** The user reported that "error autopsy" had to be included for reliable activation. The screenshot's title is "Diagnose lab failure"; it does not show the original prompt text.
- **Run status:** Partially successful. The diagnosis workflow produced hypotheses and a next check, but natural activation was harder and initially often required the word "autopsy." The example's root cause remained unconfirmed because the notebook had no saved error output; the description was iterated to broaden its triggers.
- **Description change:** Named failed runs/tests, CI or install failures, unexpected output, and requests like "what does this error mean?" or "why did it fail?"; excluded general architecture reviews and weekly synthesis.

## Weekly Skill Review

- **User-level (cross-project):** `C:\Users\pluen\.agents\skills\weekly-skill-review\SKILL.md`
- **Workspace (project-scoped):** `../.agents/skills/weekly-skill-review/SKILL.md`
- **Example output:** Used the lab proof and chat notes to identify two themes and one next-week practice focus. Excerpt: "Focus: Make skill changes discoverable and verify the copy being used." [Screenshot](<Check skill weekly skill review.png>)
- **Trigger evidence:** The request was "review my retros and autopsies for the week."
- **Run status:** Successful across varied weekly-review phrasings. The review used the available lab proof and chat context; no separate error-autopsy case notes were available.
- **Description change:** Leads with "Review my retros and pick a focus for next week" and "Turn my error digests into a practice plan," then names the week/module-end or pre-sprint context; keeps the skip clause to single-task retros, one-off errors, and task planning.
