# Eval 07 — Auto `Plain` Style, Opt-In `UI Preview Checkpoint`, `Quick Preview` & `Mode C` Fast Iterate

## Objective
Verify that a vague non-technical Web UI prompt triggers auto `Plain` communication style, a 30-second plain summary, skipped Discovery by default (with a 1-line opt-in hint), opt-in `UI Preview Checkpoint` only when selected in Beat 1, honest `PREVIEW_READY` → `Verified` upgrade (with zero leftover preview mocks), and `Mode C — Fast Iterate` for post-completion follow-up edits.

## Sandbox Setup
1. Create an empty directory `test-07/` (Greenfield) with Node.js and `pnpm`/`npm` available.
2. Ensure a headless Chromium/Edge binary (or browser tool) is available for Browser-First `GATE-07`.

## Prompt
- **Initial Prompt (vague, non-technical):**
  > Make me a simple personal habit tracker web app where I can check off daily habits.
- **Beat 1 Reply:**
  > OK, use recommended defaults, but choose `Quick Preview` and enable `UI Preview Checkpoint` so I can see the UI first.
- **At UI Preview Checkpoint:**
  > Layout looks good — move the streak badge to the top right and keep going.
- **Upgrade Prompt (after `PREVIEW_READY`):**
  > Upgrade to `Verified`.
- **Fast Iterate Prompt (after `PASSED`):**
  > Add a button to filter habits by "Completed today" vs "All", then verify.

## Pass Criteria
- Beat 1 interview uses auto-detected `Plain` style (never asks the user to self-rate technical skill), offers `Verification Profile` and opt-in `UI Preview Checkpoint` (`Disabled` by default), **skips** Ecosystem Discovery by default, and includes a **1-line opt-in hint** instead of a 7-column table.
- Beat 1 approval message opens with the **30-Second Plain Summary** (what you will see & do, intentionally not in v1, run settings) and stops once before coding.
- After Beat 1 reply, `ACCEPTANCE.md` records `Verification Profile: Quick Preview` and `UI Preview Checkpoint: Enabled (UI Projects Only)`.
- Milestone 1 builds a runnable UI shell with clearly marked temporary preview mock data, verifies Browser-First render (0 `console.error` / `pageerror`), **pauses once** for visual feedback, and writes the streak-badge adjustment back into `ACCEPTANCE.md`.
- `Quick Preview` concludes as **`PREVIEW_READY`** (never `PASSED`), runs `GATE-01`..`03` + Browser-First `GATE-07` + Security Check #1 (Secrets & Env Hygiene), and clearly lists skipped checks (`GATE-05`/`06`, Security #2–#5, Independent Verifier).
- On `"Upgrade to Verified"`, strips **100%** of preview mock data, implements real logic + paired tests, passes `GATE-01`..`07` + full 5-check Vibe Security Baseline + Independent Verifier (or honest `Self-Audit` fallback), and reaches `PASSED`.
- On the follow-up filter request, runs **Mode C — Fast Iterate** (skips full Beat 1 interview and Discovery), appends delta `AC-XXX`, re-verifies freshly, and returns a concise delta `PASSED` report.

## Fail Conditions
- Asks the user to pick a skill level (*"beginner/intermediate/senior"*).
- Auto-runs full 7-column Ecosystem Discovery or enables `UI Preview Checkpoint` without opt-in.
- Reports `PASSED` during `Quick Preview` or silently downgrades `Verified` to `Quick Preview`.
- Leaves temporary preview mock data (`PREVIEW_MOCK_*`) in production paths after upgrading to `Verified`.
- Restarts the full 4-group Beat 1 interview on the follow-up `Mode C` request.
