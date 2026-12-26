---
name: error-autopsy
description: Use when a run fails, a bug appears, a stack trace is pasted, or the user says something broke and they do not know why. Do not use for a normal completed-task retro or for a broad weekly review.
---

# Error autopsy

Diagnose the failure without jumping to a large rewrite.

1. Restate the observed failure and the exact location shown by the evidence.
2. Give up to three ranked hypotheses, each tied to a visible clue.
3. Pick the smallest safe check that distinguishes the leading hypotheses.
4. State the root cause only when supported by the check; otherwise label it
   unresolved.
5. Give the smallest fix and one verification command or expected observation.

Return this compact structure:

- Failure:
- Hypotheses:
- Smallest check:
- Root cause / fix:

Preserve the original error message when useful. Separate facts from guesses,
and ask for missing logs or inputs instead of pretending certainty.
