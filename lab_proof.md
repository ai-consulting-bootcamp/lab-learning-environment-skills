# Lab Proof — Learning Environment Skills

**Week 2 — Day 3 | Ironhack AI Consulting & Integration**

## 1. Goal

Create, install and test three reusable AI skills that support continuous learning, reflection and troubleshooting.

**Client:** OpenAI Codex in VS Code  
**Installation:** Project-level skills in `.agents/skills/`

## 2. Skill 1 — Post-task Retro

**Location:** `.agents/skills/post-task-retro/SKILL.md`

**Purpose:** Reflect on completed tasks and identify reusable lessons.

**Test input:** A completed Python lab involving an HTML dashboard, browser testing, GitHub publishing and folder-structure troubleshooting.

**Expected trigger:** "I finished the lab. What did I learn?"

**Should not trigger:** "My Python code isn't working."

**Test result:** Codex automatically discovered and read the skill and returned all four required sections:

- Outcome: Completed the Python lab and published the dashboard to GitHub.
- Verification: Browser testing and successful GitHub upload.
- Learning: Project organisation, validation and command-line troubleshooting.
- Reusable rule: Verify folder structure and terminal commands before changing code.

**Description improvement:** I replaced the vague triggers "when you are lost" and "when you are curious" with a specific trigger focused on reflection after completing a task.

**Evidence:**

![Post-task Retro test](evidence/01-post-task-retro.webp)

## 3. Skill 2 — Error Autopsy

**Location:** `.agents/skills/error-autopsy/SKILL.md`

**Purpose:** Investigate errors through hypotheses, simple checks and evidence-based conclusions.

**Test input:** Running `codex login status` in the VS Code terminal returned `zsh: command not found: codex`.

**Expected trigger:** "Something isn't working and I don't understand why."

**Should not trigger:** "I completed my task and want to reflect on it."

**Test result:** Codex reported automatically selecting Error Autopsy alongside the OpenAI documentation skill.

- Error: The shell could not locate the Codex executable.
- Hypothesis: The CLI was not installed separately or was missing from the PATH.
- Smallest check: Run `command -v codex`.
- Root cause and fix: Investigate CLI availability and installation before checking authentication.

**Description improvement:** I changed a general description of root-cause analysis into an explicit activation trigger covering errors, failed tasks and unexpected behaviour.

**Limitation:** Codex suggested installing the CLI before the underlying installation or PATH issue had been fully verified. No installation was necessary for this lab.

**Evidence:**

![Error Autopsy test](evidence/02-error-autopsy.webp)

## 4. Skill 3 — Weekly Skill Review

**Location:** `.agents/skills/weekly-skill-review/SKILL.md`

**Purpose:** Identify recurring learning patterns and select one deliberate practice focus for the following week.

**Test input:** Three reconstructed learning notes covering GitHub workflows, Python dashboard development and distinguishing Codex from GitHub Copilot.

**Expected trigger:** "Review my learning progress this week and help me decide what to practise next week."

**Should not trigger:** "Help me fix this individual Python error."

**Test result:** Codex automatically discovered and read the skill.

- Weekly summary: Progress in GitHub, VS Code and Python workflows.
- Recurring themes: Workflow orientation, verification-based troubleshooting and tool differentiation.
- Primary practice focus: Identify and verify the working environment before troubleshooting.
- Practice plan: Check the environment before starting, perform the smallest diagnostic check when errors occur, and complete a short post-task retro.
- Deferred themes: Deeper GitHub knowledge and HTML dashboard refinement.

**Description improvement:** I added explicit triggers for weekly learning reviews and collections of retrospectives, error autopsies or learning notes.

**Limitation:** The response described the work as independent, although the test notes did not explicitly establish this.

**Evidence:**

![Weekly Skill Review test](evidence/03-weekly-skill-review.webp)

## 5. Reflection

The most challenging description to write was Post-task Retro because my initial wording was too broad. I learned that a skill description must explain not only what the skill does but also when it should activate.

Another interesting observation was that Codex could select multiple complementary skills for the same task.

The three skills create a continuous learning workflow:

- Reflect after completing a task.
- Investigate errors systematically.
- Review recurring patterns and choose one weekly practice focus.

## 6. Reusable Rule for the Next Lab

Before troubleshooting or changing code, verify the working environment, identify the exact problem and perform the smallest useful diagnostic check.

When authoring AI skills, define a narrow purpose, clear activation triggers, explicit boundaries and a predictable output format.

## 7. References

- [Post-task Retro brief](https://github.com/ai-consulting-bootcamp/ac-bootcamp-public/blob/main/learning_skills/post-task-retro.md)
- [Error Autopsy brief](https://github.com/ai-consulting-bootcamp/ac-bootcamp-public/blob/main/learning_skills/error-autopsy.md)
- [Weekly Skill Review brief](https://github.com/ai-consulting-bootcamp/ac-bootcamp-public/blob/main/learning_skills/weekly-skill-review.md)

The skills were authored using the official course briefs, with AI assistance for review, critique, description refinement and testing.