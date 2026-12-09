# Lab Proof: Reflection Skills

## 1. Installed Skills & Directory Structure

All three learning skills were authored as standalone `SKILL.md` packages with YAML frontmatter (`name` and `description`) inside `.agents/skills/` and verified in Codex after reloading the workspace:

- `.agents/skills/post-task-retro/SKILL.md`
- `.agents/skills/error-autopsy/SKILL.md`
- `.agents/skills/weekly-skill-review/SKILL.md`

![Folder Tree](folder_tree.png)

## 2. Kick-Off Tests & Sample Outputs

### Skill 1: `post-task-retro`

![Kick-off Test: Post Task Retro](post-task-retro-test.png)

### Skill 2: `error-autopsy`
![Kick-off Test: Error Autopsy](error-autopsy-test.png)

### Skill 3: `weekly-skill-review`
![Kick-off Test: Weekly Skill Review](weekly-skill-review-test.png)

## 3. Reflection & Learning Insights

### Personal Learning Insight
- **What I noticed about how I learn:** When something breaks, my instinct is to immediately jump to fixing the code or changing multiple things at once. Enforcing the `error-autopsy` (`symptom → ranked hypotheses → smallest check`) forced me to pause and verify *why* it broke first—and pairing it with a 4-line `post-task-retro` turned a throwaway bug into a reusable rule instead of repeating the same mistake next week.

### Which description was hardest to write?
- **`post-task-retro` was the hardest description to calibrate**, because users rarely say *"run a retrospective"* after finishing a small task—they ask naturally for a *"wrap-up," "debrief,"* or *"what should I remember from this?"*
- At the same time, those phrases overlap heavily with normal end-of-conversation summaries, in-progress check-ins, and `weekly-skill-review`. To prevent false triggers while still firing without the word *"retro,"* I had to explicitly list natural completion synonyms in the `description` while adding strict negative boundaries (*"Do not activate for in-progress tasks, open bug troubleshooting, pure Q&A, or weekly multi-note reviews"*).