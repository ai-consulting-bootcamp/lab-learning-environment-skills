# Lab proof: Reflection Skills

## Goal and artifacts

The goal was to install three reflection skills in the coding assistant and run each against a learning moment. The skills are in this repository's agent skill directory:

- [Post-task retro](./.agents/skills/post-task-retro/skill.md)
- [Error autopsy](./.agents/skills/error-autopsy/skill.md)
- [Weekly skill review](./.agents/skills/weekly-skill-review/skill.md)

## Runs and evidence

### Post-task retro

- **Trigger:** “Write a quick retro on what we just finished.”
- **Evidence:** [Captured run](./img/quick-retro-run.png)
- **Example output:** The retro records that the notebook failed because `OPENAI_API_KEY` was missing when the client started. It notes that the traceback and setup cell narrowed the issue to environment loading, and recommends checking the notebook working directory and confirming the key is loaded before creating the client.
- **Description change:** I included completed, shipped, merged, or wrapped work and requests for a debrief or lessons learned, so the skill can trigger even when the user does not say “retro.”

### Error autopsy

- **Trigger:** A notebook client initialization fails with “Missing credentials.”
- **Evidence:** [Captured run](./img/Autopsy-run.png)
- **Example output:** The autopsy ranks three possible causes, then proposes checking the notebook working directory, whether `.env` exists there, and whether the key is loaded. It concludes that the client received no `OPENAI_API_KEY`; the screenshot correctly leaves the `.env` location unconfirmed and suggests pointing `load_dotenv()` to it before rerunning.
- **Description change:** I named bugs, failed runs, stack traces, broken installs, and requests for methodical diagnosis so the skill triggers on concrete failures rather than broad architecture questions.

### Weekly skill review

- **Trigger:** “Here are three short notes from this week.”
- **Evidence:** [Captured interaction](./img/weekly-review.png) shows the skill loading and requesting the notes. That screenshot ends before a review is produced, so I added the synthetic test below using the skill's documented allowance for fake notes.
- **Synthetic test input:** (1) A notebook could not find `OPENAI_API_KEY`; the working directory and loaded-key state had not yet been checked. (2) A traceback showed a missing credential during client creation; the `.env` location was still unverified. (3) A lab skill loaded from the project skill folder, but its trigger description needed to distinguish week-level synthesis from a single-task retro.
- **Example output:**

  **Inputs used:** Three synthetic notes: two about notebook credential setup and one about distinguishing weekly synthesis from a single-task retro.

  **Themes:**
  1. Verify runtime context before client initialization (notes 1–2).
  2. Keep reflection skills scoped to the right time scale (note 3).

  **Next week's practice focus:** Check the notebook's working directory and whether the expected environment variable is present before creating a client. This is the most repeated and directly testable issue in the notes.

  **How I'll practice:** Print the working directory and a boolean for whether the variable is set (never its value); then run the smallest client-creation check after any environment fix.

  **Parked for later:** Refine skill trigger wording after trying it against more real requests.
- **Description change:** I specified end-of-week or module review and synthesis of multiple retros or errors into next-week practice, so the skill activates for patterns across notes rather than one incident.

## Reflection

- **Limitation:** The retro screenshot says the notebook had not yet been rerun to confirm the fix. The weekly screenshot also stops at the request for notes; its output above is a separate synthetic test, not text visible in that image.
- **What I learned:** A traceback can identify a missing credential without proving why it was missing. Checking the runtime directory and environment, then rerunning a small verification, makes the diagnosis stronger.
- **Reusable rule for the next lab:** Before calling a fix complete, rerun the smallest relevant check in the same runtime and confirm the expected result.
