# Lab proof: Reflection Skills

## 1. Goal and artifact
My goal was to build three small learning skills for my coding assistant. Then I had to prove that each one runs once.

The artifact is three skills installed in Codex. Each has its own SKILL.md file.
- ~/.codex/skills/post-task-retro/SKILL.md
- ~/.codex/skills/error-autopsy/SKILL.md
- ~/.codex/skills/weekly-skill-review/SKILL.md

Screenshot of the installed skills: screenshots.png

I used AI to draft the three skill files from the briefs. Then I installed them, ran them and checked the results myself.

## 2. Input and evidence
**Post-task retro.**
Input: "I just finished and submitted the Refactoring lab. The final run gave 3 of 3 descriptions and all 5 error cases showed clear messages. Can you wrap it up for me?"
Evidence: the skill started without me typing its name. It gave a retro with two parts, Outcome and What I learned.

**Error autopsy.**
Input: an error message, `json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)`, when loading `products.json`.
Evidence: the skill started without me typing its name. It gave the symptom, three ranked guesses, one smallest check, a root cause and a fix.

**Weekly skill review.**
Input: three short notes from my Prompt, Refactoring and Whisper labs. I asked what to practice next week.
Evidence: the skill started without me typing its name. It gave three themes, one focus, three practice steps and parked items.

## 3. Final output

### Post-task retro
**Outcome**
- Finished: Refactoring lab submitted successfully.
- Verified by: 3/3 descriptions passed, and all 5 error cases displayed clear messages.

**What I learned**
- What worked: Testing both normal outputs and error handling gave confidence in the refactor.
- Risk or mistake: A successful main path alone would not have proven the errors were handled clearly.
- Reusable rule: Verify expected behavior and every specified failure case before submitting.

### Error autopsy
- **Symptom:** `json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)` while loading `products.json`.
- **Hypotheses (ranked):**
  1. `products.json` is empty or contains only whitespace.
  2. The script opened a different or empty file because the relative path is wrong.
  3. The JSON file starts with invalid content.
- **Smallest check:** print the full path of the file and the exact text inside it. An empty string confirms the first cause. An unexpected path confirms the second.
- **Root cause:** the decoder received no valid JSON value at the first character. The skill also noted that it saw no `products.json` in the project root, so a wrong path was especially likely.
- **Fix or next action:** confirm the path and make sure the file holds valid JSON, such as `[]` or a product list, then load it again.
- **Learning tag:** `JSONDecodeError` at line 1, column 1 usually means empty input or the wrong file, not a problem deep inside the JSON.

### Weekly skill review
1. **Inputs used:** Prompt lab, Refactoring lab and Whisper lab notes.
2. **Themes:**
   - Verify inputs before debugging: `products.json` was empty, but I first blamed the code.
   - Test beyond the happy path: a prompt tuned for one product failed on new products.
   - Check generated output independently: I trusted the transcript and missed the second speaker's question.
3. **Next week focus:** build a habit of checking inputs and outputs before trusting them. It appears in all three notes and should save time while improving accuracy.
4. **How to practice:**
   1. Before debugging, look at the real input: file path, file content, prompt values or the audio part.
   2. Test with at least three new examples, not only the one used while building.
   3. Spot-check one result against the source.
5. **Parked for later:** prompt generalization and multi-speaker transcription.

## 4. Failure or limitation
I only tested phrases that should start each skill. I did not test a phrase that should stay quiet. So I do not know yet if a skill starts when it should not.

The retro only repeated the facts I gave it. It did not check that the lab really passed. The autopsy gave a guess and a check to run. It is still a guess until I run the check.

## 5. Reusable rule
Test every skill with two phrases. One should start it and one should not. A description that only starts when it should is half tested.

## Description change
I did not change any description. All three skills started on the first try, so I kept them as they were.

## Explain
The hardest description to write is the post-task retro. It should start when work is finished. But a bug fix also ends with "it works now", and that is a different skill. So the description has to say clearly that it is not for a bug that is still open.