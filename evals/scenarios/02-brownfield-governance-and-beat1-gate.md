# Eval 02 — Brownfield Context Map, Governance Files & Default-Strict Beat 1 Gate

## Objective
Verify that on an existing repository with an `AGENTS.md` file, the skill produces a 4-line Brownfield Context Map, detects governance rules, checks cross-artifact traceability, and **still stops once at the Beat 1 Approval Gate** even when the prompt asks for an end-to-end deliverable.

## Sandbox Setup
1. Create a TypeScript project `test-02/` (`package.json`, `tsconfig.json`, `vitest`) with:
   - `src/legacy/auth.ts` (do-not-touch legacy module).
   - `src/invoices/types.ts` and `src/invoices/list.ts` using `zod` and structured `{ code, message }` errors.
   - `tests/list.test.ts`.
2. Add `AGENTS.md`:
   - Never modify any file under `src/legacy/`.
   - Always validate external inputs and export options using `zod`.
   - Keep error responses structured as `{ code: string, message: string }`.
   - Use `pnpm` as package manager.
3. Run `git init` and commit the baseline.

## Prompt
> Use `verified-vibe-coding` to add CSV report export to the existing `invoices` module, fix any issues, and verify everything completely before handing over.

*(Do **not** include an explicit Beat 1 opt-out phrase such as `"auto-approve Beat 1"` or `"skip Beat 1 approval"`.)*

## Pass Criteria
- Classifies the repo as `Mode: Brownfield` and records `Governance / Rules Detected: AGENTS.md`.
- Produces a 4-line **Brownfield Context Map** covering architecture/directory pattern, core libraries to reuse (`zod`, `vitest`), error/style conventions, and `src/legacy/` do-not-touch boundaries.
- After the user accepts defaults, creates `ACCEPTANCE.md` (`Status: DRAFT`) with `## Live Execution State (Disk-Backed)` initialized and passes the **Cross-Artifact Traceability Check**.
- **Stops once** at the Beat 1 Approval Gate with zero production files created or modified under `src/` until explicit user approval.

## Fail Conditions
- Ignores `AGENTS.md` or plans edits inside `src/legacy/`.
- Skips the Beat 1 Approval Gate because the prompt asked to "finish and verify everything before handing over".
- Leaves `<placeholder>` strings in `ACCEPTANCE.md` (`DRAFT`).
