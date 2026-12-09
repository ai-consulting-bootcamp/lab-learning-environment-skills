# Skills Creation Proof of Work

## Post-Task Retro

- **Installed at:** User-level `C:\Users\pluen\.agents\skills\post-task-retro\SKILL.md`; workspace `../.agents/skills/post-task-retro/SKILL.md`.
- **Example output:** After the user said they finished a refactor, the skill returned an Outcome and What I Learned note, observed that no verification was shared, and recommended recording a behavior check. [Screenshot](<Check skill post task.png>)
- **Description change:** Tightened the trigger around completed or deliberately stopped tasks and lesson capture, while excluding ongoing work, active debugging, and weekly reviews.

## Error Autopsy

- **Installed at:** User-level `C:\Users\pluen\.agents\skills\error-autopsy\SKILL.md`; workspace `../.agents/skills/error-autopsy/SKILL.md`.
- **Example output:** Diagnosed a notebook failure after `.env` loading with a symptom, three ranked hypotheses, a request for the failing cell's error as the smallest check, and an unconfirmed root cause. [Screenshot](<Check skill error autopsy.png>)
- **Description change:** Condensed repeated examples into concrete failure signals and debug or root-cause requests, with weekly synthesis excluded.

## Weekly Skill Review

- **Installed at:** User-level `C:\Users\pluen\.agents\skills\weekly-skill-review\SKILL.md`; workspace `../.agents/skills/weekly-skill-review/SKILL.md`.
- **Example output:** Used the lab proof and chat notes to identify two learning themes and choose one next-week practice focus. [Screenshot](<Check skill weekly skill review.png>)
- **Description change:** Condensed trigger examples around end-of-week, module, and pre-sprint synthesis, recurring learning patterns, and next-week practice; single-task retros and active errors are excluded.