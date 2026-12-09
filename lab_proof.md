# Reflection Skills — Proof of Learning

## Lab Goal

The goal of this lab is to create, install, test, and validate three reusable reflection skills for Codex in Visual Studio Code.

## Selected Client

- Client: OpenAI Codex
- Development environment: Visual Studio Code
- Operating system: macOS
- Skills location: .agents/skills/

## Skill 1 — Post-Task Retro

### Installation Path

.agents/skills/post-task-retro/SKILL.md

### Test Input

A reflection on the completed installation and configuration of Codex in VS Code.

### Example Output

- What I finished: Installed and configured Codex in VS Code.
- How I verified it: Sent a message through the Codex panel and received a response.
- What worked: A quick test message confirmed that Codex was working.
- Risk or mistake: Finding the Codex panel was a separate step from installing the extension.
- Reusable rule: After installing a new VS Code extension, locate its interface and test one basic action before considering the setup complete.

### Description Improvement

I replaced the generic description with a specific activation description covering completed tasks, retrospectives, wrap-ups, and lessons learned.

### Verification

Codex reported that it automatically selected and loaded the post-task-retro skill. The response followed the expected output structure, and Codex reported that no files were modified.

## Skill 2 — Error Autopsy

### Installation Path

.agents/skills/error-autopsy/SKILL.md

### Test Input

I tried to run a Python notebook in VS Code, but I received the error ModuleNotFoundError: No module named 'pandas'. I do not know why this happened. Help me diagnose the problem without modifying any files.

### Example Output

- Symptom: The Python notebook kernel could not import pandas.
- Top hypotheses: Pandas is not installed in the selected Python environment, or the notebook is using a different Python kernel.
- Smallest next check: Identify the Python executable and check whether pandas is installed.
- Root cause: The notebook kernel could not find pandas, but the underlying cause requires further verification.
- Fix or next action: Compare the notebook kernel with the terminal Python environment before installing pandas or switching kernels.

### Description Improvement

I replaced the generic description with a specific activation description covering bugs, failed runs, stack traces, and unexpected outputs.

### Verification

Codex reported that it automatically selected and loaded the error-autopsy skill because the request involved diagnosing an active error. No files were modified.

### Limitation and Improvement

Codex suggested two diagnostic commands instead of one smallest next check. A future improvement would be to request only one diagnostic action at a time.

## Skill 3 — Weekly Skill Review

### Installation Path

.agents/skills/weekly-skill-review/SKILL.md

### Test Input

Three sample learning notes:

1. Difficulty understanding Python function parameters and return values.
2. An indentation error that was resolved by correcting the indentation.
3. Successful completion of a Python loop exercise, but difficulty organizing the code into functions.

Help me review my learning from this week and identify what I should practise next week.

### Example Output

- Weekly learning summary: Completed Python functions and loop exercises and resolved an indentation error.
- Recurring learning themes: Understanding parameters, return values, and organizing code into functions.
- Selected practice focus: Turn an existing loop into a function with one parameter and one return value.
- Practical exercise for next week: Move an existing loop into a function, pass data as a parameter, and return the computed result.
- Success criteria: Test the function independently with two different inputs, predict the results, verify the outputs, and explain the parameter and return value.

### Description Improvement

I replaced the generic description with a specific activation description covering weekly learning notes, completed-task reflections, recurring themes, and one deliberate practice focus.

### Verification

Codex reported that it automatically selected and loaded the weekly-skill-review skill because the request matched its weekly review purpose. All five expected output sections were produced. No files were modified.

## YAML Validation and Skill Discovery

All three skills passed the validation performed by Codex.

| Skill               | YAML Validation | Skill Discovery |
| ------------------- | --------------- | --------------- |
| post-task-retro     | Pass            | Pass            |
| error-autopsy       | Pass            | Pass            |
| weekly-skill-review | Pass            | Pass            |

### Validation Results

- Each skill folder contains exactly one SKILL.md file.
- All three files contain valid YAML frontmatter.
- Each file contains the required name and description fields.
- Each skill name matches its folder name.
- All three skills appear in the available skills list in Codex.
- Each skill produced a usable output during its individual test.
- Codex reported that no files were modified during validation.

## Final Reflection

The Error Autopsy description was the most challenging to define because it needed to activate during active errors without overlapping with completed-task reflections or weekly learning reviews.

I learned that a clear skill description, a narrow scope, structured instructions, and explicit boundaries help an AI agent select the appropriate skill.

## CFU — Check for Understanding

### 1. Lab Goal and Artifacts

Created three reusable SKILL.md files for Codex and documented the installation paths, test results, and validation in lab_proof.md.

### 2. Input and Evidence

Tested each skill using a real or plausible learning scenario. Codex reported that it selected and loaded the appropriate skill in each test.

### 3. Final Output

Three installed reflection skills produced usable structured outputs and passed the validation reported by Codex.

### 4. Failure or Limitation

The Error Autopsy skill suggested two diagnostic commands instead of one smallest next check. Further testing is needed to confirm that the skills consistently activate only in the intended situations.

### 5. Reusable Rule

Define a clear input, a narrow task, an expected output, and explicit boundaries. Test the skill before considering it complete.
