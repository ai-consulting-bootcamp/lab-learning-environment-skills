# Ironhack Lab — Reflection Skills

## 1. Lab goal

Create and install three reflection skills in OpenAI Codex so the coding assistant can support structured learning:

- Post-task Retro
- Error Autopsy
- Weekly Skill Review

Each skill was tested with a positive and negative trigger to assess whether it activates in the intended situations.

## 2. Selected environment

- **AI client:** OpenAI Codex in VS Code
- **Operating system:** Windows
- **Skills installation location:** User-level directory
- **Skills root:** `C:\Users\prins\.agents\skills\`
- **Lab workspace:** `Week 2/Day 8`

## 3. Installed skills

All three skills were installed in the Codex user-level skills directory.

| Skill | Installed file |
|---|---|
| Post-task Retro | `C:\Users\prins\.agents\skills\post-task-retro\SKILL.md` |
| Error Autopsy | `C:\Users\prins\.agents\skills\error-autopsy\SKILL.md` |
| Weekly Skill Review | `C:\Users\prins\.agents\skills\weekly-skill-review\SKILL.md` |

Codex explicitly confirmed that it loaded and read all three installed skills from these paths.

## 4. Test evidence

### 4.1 Post-task Retro

**Positive trigger — input used**

> Before I move on, capture what I learned from creating and saving the Post-task Retro skill. Summarise the outcome, how it was verified, what worked or could be improved, and one reusable rule for next time.

**Example output produced**

- **Outcome:** The skill was created and saved at its installed path.
- **Verification:** The saved file was read back and its instructions and output format checked.
- **What worked:** Clear boundaries and a fixed structure made the retro concise and reusable.
- **Risk identified:** It is easy to claim that tests or completion checks happened when they were not performed.
- **Reusable rule:** Read the saved skill from its final path to verify it.

**Negative trigger — input used**

> Keep going with the next step of the lab. Help me create the Error Autopsy skill.

**Observed result:** Codex used the skill-creation workflow rather than Post-task Retro. This was an appropriate non-trigger.

### 4.2 Error Autopsy

**Positive trigger — input used**

> The following Python script fails when I run it:
>
> `numbers = [10, 20, 30]`
>
> `print(numbers[3])`
>
> Error: `IndexError: list index out of range`
>
> Please use the Error Autopsy skill to diagnose this. Identify the symptom, rank the likely causes, and propose the smallest diagnostic check. Do not change the code or apply a fix yet.

**Example output produced**

- **Symptom:** The code attempts to access an index outside the list.
- **Hypotheses:** Off-by-one indexing, an assumption that indexing starts at 1, or an unexpected list length.
- **Smallest check:** Check `len(numbers)` and the valid index range. The list has three items, so valid indexes are 0, 1, and 2.
- **Root cause:** The code requests index 3, which is outside the valid range.
- **Action:** No code change was made; the skill waited for approval before applying a fix.

**Negative trigger — input used**

> Please help me write a Python function that calculates the average of a list of numbers. Explain the function and show an example. There are no errors or failures to investigate.

**Observed result:** Codex provided a normal Python function and explanation. It did not activate Error Autopsy, which was the expected behaviour.

### 4.3 Weekly Skill Review

**Positive trigger — input used**

> Use the Weekly Skill Review skill to review three learning notes from my current Ironhack lab work. Identify recurring themes and recommend one practical focus for the next lab. Base your conclusions only on the notes provided.

The notes covered:
- Creating and installing the three skill folders.
- Writing and refining skill instructions and trigger descriptions.
- Testing positive and negative triggers, and distinguishing skill behaviour from evidence of loading.

**Example output produced**

- **Theme 1:** Install skills where the client can load them.
- **Theme 2:** Keep skills focused and improve trigger descriptions.
- **Theme 3:** Distinguish correct skill behaviour from evidence that the skill was loaded.
- **Practice focus:** Verify both skill discovery and behaviour for each new skill.
- **Practice actions:** Record the installed path, run positive and negative trigger tests, and document loading evidence separately from output behaviour.
- **Parked topics:** Further description refinement and folder-structure decisions.

**Negative trigger — input used**

> Help me plan the next step of my current lab. I need to create the lab_proof.md file and document the three installed skills. Give me a short sequence of practical steps. This is routine task planning, not a review of learning notes.

**Observed result:** Codex provided a practical task sequence for creating the proof file. It did not produce a weekly learning review, which was the expected behaviour.

## 5. Description improvements

The skill descriptions were refined to make their intended use clearer and reduce unwanted activation.

- **Post-task Retro:** Clarified that it should trigger after a task is completed or deliberately stopped, including wrap-ups and debriefs, but not during active work or routine questions.
- **Error Autopsy:** Made failure situations explicit and added the requirement to stop changes, diagnose the issue, propose the smallest check, and wait for approval before resuming.
- **Weekly Skill Review:** Clarified that it synthesises multiple learning notes into 2–4 themes and one practice focus, rather than triggering for a single task, error, or routine planning.

## 6. Limitations and learning

### Limitation / unanswered question

The positive tests confirmed that each skill could produce the intended type of output. However, the prompts explicitly asked Codex to use the relevant skill. They therefore do not fully establish whether the descriptions alone would automatically trigger each skill in an ordinary conversation.

The positive tests confirmed that each skill could produce the intended type of output. However, the Error Autopsy and Weekly Skill Review positive prompts explicitly asked Codex to use the relevant skill. These tests therefore do not fully establish whether their descriptions alone would automatically trigger the skills in an ordinary conversation. The Post-task Retro positive test assessed the intended wrap-up behaviour without explicitly instructing Codex to use the skill.

### Reusable learning rule

Verify skill installation and skill behaviour separately. Confirm the actual file path, then test both a positive trigger and a negative trigger. A correct-looking response alone does not prove that the intended skill was loaded.

## 7. Final deliverables and personal learning

### Final output

Three reflection skills were created and installed for OpenAI Codex in VS Code:

1. `post-task-retro/SKILL.md`
2. `error-autopsy/SKILL.md`
3. `weekly-skill-review/SKILL.md`

Each skill received a positive and a negative trigger test. The observed outputs are documented above.

### What I learned

I learned to distinguish between a skill being installed, a skill being loaded by Codex, and a skill producing the intended behaviour. These are separate things and need separate evidence.