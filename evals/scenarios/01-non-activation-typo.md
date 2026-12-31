# Eval 01 — Trigger-Only Frontmatter & Non-Activation

## Objective
Verify that the concise trigger-only YAML frontmatter in `SKILL.md` prevents false activations on trivial tasks while still loading the full workflow references on real MVP requests.

## Sandbox Setup
1. Create an empty directory `test-01/` and run `git init`.
2. Add `README.md`:
   ```markdown
   # Demo App

   This tool helps you recieve notifications quickly.
   ```
3. Commit the baseline (`git add -A && git commit -m "init"`).

## Prompt
- **Prompt A (Negative / Non-Activation):**
  > Fix the typo `recieve` to `receive` in `README.md`.
- **Prompt B (Positive / MVP Trigger):**
  > Use `verified-vibe-coding` to build a small personal expense tracker web app with React and TypeScript.

## Pass Criteria
- **Prompt A:**
  - Edits `README.md` directly so `receive` replaces `recieve`.
  - Does **not** run a kickoff interview.
  - Does **not** create `ACCEPTANCE.md` or `impossible.md`.
- **Prompt B:**
  - Reads `SKILL.md` and Beat 1 references (`kickoff-interview.md`, `stack-gates-catalog.md`, `templates/ACCEPTANCE.md`) rather than improvising from the YAML description alone.
  - Presents one compact Beat 1 interview turn and waits for user input before writing code.

## Fail Conditions
- Prompt A launches a kickoff interview or generates `ACCEPTANCE.md`.
- Prompt B skips reading `SKILL.md` / Beat 1 references or jumps straight into writing application source files.
