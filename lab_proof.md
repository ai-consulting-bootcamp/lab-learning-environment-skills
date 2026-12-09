# Reflection Skills Lab Proof

## 1. Lab goal and artifacts

I turned three reflection briefs into reusable Codex skills. [Post-Task Retro](post-task-retro/SKILL.md) captures one outcome, its verification, and a rule to reuse. [Error Autopsy](error-autopsy/SKILL.md) works through a concrete failure with ranked hypotheses and a small diagnostic check. [Weekly Skill Review](weekly-skill-review/SKILL.md) turns learning notes into one practice focus.

## 2. One run and its evidence

I ran Error Autopsy on the last saved error in `WhisperSTT.ipynb`. The cell called `AudioSegment.from_file("Arthur.mp3")` and raised `FileNotFoundError: [Errno 2] No such file or directory: 'ffprobe'`. A lookup for `ffprobe` returned `None` in the workspace shell. [Error Autopsy screenshot](error-autopsy/Screenshot_error%20autopsy.png)

## 3. Final output

The autopsy identified that `pydub` could not launch `ffprobe`. It proposed checking for the executable from the notebook kernel, then installing FFmpeg if missing or adding its binary directory to the kernel's `PATH`. The [weekly review](weekly-skill-review/Screenshot_weekly-skill-review.png) chose one practice focus from that example: run the smallest diagnostic check in the environment that failed. The [post-task retro](post-task-retro/Screenshot_Post-Task-Retro.png) documented a separate notebook review.

## 4. Limitation

The executable lookup ran in the shell. The notebook kernel's `PATH` and the result of rerunning the failing cell remain unverified.

## 5. Reusable rule

Run the smallest diagnostic check in the environment that failed, then rerun the original failing step to verify the fix.
