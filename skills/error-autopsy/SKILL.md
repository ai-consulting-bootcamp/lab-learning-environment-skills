---
name: error-autopsy
description: "Use this skill when a failure is detected, including bugs, failed runs, stack traces, failing tests, or unexpected results. Stop changes to the original task, identify the symptom, rank likely causes, and propose the smallest diagnostic check. Ask rather than assume, distinguish requirements from conventions, and wait for the user's approval before resuming."
---
# Error Autopsy

## 1. Detect and pause
- When an error, failed test, broken installation, or unexpected result is detected, clearly signal the failure.
- Stop making changes to the original task immediately.
- Continue with diagnosis only. Do not silently attempt fixes or resume implementation.
- Wait for the user's instruction before resuming the original task.

## 2. Capture the symptom
- Describe what failed using the user's description and the observable evidence (error message, exit code, failed test, or unexpected output).
- Ask a focused question if essential information is missing.
- Do not assume a cause without evidence.

## 3. Rank the hypotheses
- Present 2–3 plausible causes, ranked from most to least likely.
- Connect each hypothesis to the observed symptom or recent change.
- Distinguish technical requirements from conventions or preferences.

## 4. Identify the smallest check
- Propose one concrete diagnostic check to confirm or rule out the leading hypothesis.
- Prefer the smallest, safest check that provides useful evidence.
- Explain what result would confirm or disprove the hypothesis.
- Do not execute changes or fixes without the user's approval.

## 5. State the conclusion
Only when sufficient evidence exists:
- **Root cause:** State the confirmed cause in one line.
- **Fix or next action:** Recommend the smallest appropriate correction in one line.
- If the evidence is insufficient, clearly say that the cause remains unconfirmed.

## 6. Capture the learning
Optionally provide one reusable lesson:
- What should be checked first next time?
- What would help prevent the same failure?

## 7. Output format

### Symptom
- **What failed:**
- **Observable evidence:**

### Hypotheses (ranked)
1.
2.
3.

### Smallest check
- **Next check:**
- **Expected evidence:**

### Root cause
- **Confirmed cause or still unknown:**

### Fix or next action
- **Recommended action:**

### Learning tag (optional)
- **Next time:**

## 8. Boundaries
- Do not invent evidence or claim an unverified root cause.
- Do not provide a random list of unrelated fixes.
- Do not rewrite or redesign the project unless explicitly asked.
- Do not resume the original task until the user instructs you to do so.
- Never expose API keys, tokens, passwords, or personal data.