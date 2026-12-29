---
name: error-autopsy
description: Helps to identify and fix errors. Use when you encounter an error, missing file or invalid option.
---
# Error autopsy

## Steps
1. First, write down the error message.
2. Then guess what caused the error.
3. Check the guess by looking for the missing file or the missing parameter.
4. Finally, tell me how to fix it.

## Boundaries
- Do not use when the output is good and everything is working.
- Do not guess the cause without verifying it.

## Output
## Symptom
- file not found or wrong directory.
## Guesses
- 2 guesses, check the working directory 
## Smallest check
- check the directory with the right file.
## Cause and fix
- which line has error, fix that line.
