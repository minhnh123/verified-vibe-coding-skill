# Independent Two-Stage Verifier (Fresh-Context Sign-Off)

Use this reference **only at Beat 2 Final Sign-Off** — right after all applicable Layer 2 gates (`GATE-01`..`GATE-07`) pass freshly on the final code state, and **before** transitioning `ACCEPTANCE.md` to `Status: PASSED`.

Its purpose is to eliminate implementer confirmation bias by auditing the delivered code from a **clean, read-only context** that never saw the coding agent's trial-and-error reasoning.

---

## 1. Trigger Conditions & Graceful Fallback

- **Run the Independent Verifier when BOTH hold:**
  1. The host runtime supports spawning a **fresh read-only subagent** (for example: Antigravity `research`, Claude Code read-only `Task`/`Agent`, or an equivalent fresh-context reviewer).
  2. The task is non-trivial: **`>= 2` `MUST` `AC-XXX` scenarios** OR **`>= 3` created/modified source files**.
- **Skip / Graceful Fallback:**
  - Skip the Independent Verifier when `ACCEPTANCE.md` uses `Verification Profile: Quick Preview` (which concludes as `PREVIEW_READY`, never `PASSED`).
  - Below the threshold above (fewer than `2` `MUST` ACs and fewer than `3` changed source files): run the orchestrator's own audit and record `Verification Mode: Self-Audit (below threshold)`.
  - If the host runtime does **not** support spawning read-only subagents (or invocation fails/is unavailable), do **not** stall or fabricate a review.
  - Perform the orchestrator's own Goal-Backward Wiring + Vibe Security Baseline audit instead, and record honestly in `ACCEPTANCE.md`:
    - `Verification Mode: Self-Audit (single-agent fallback)`
  - If the independent pass completes, record:
    - `Verification Mode: Independent Verifier (2-Stage)`

---

## 2. Minimal Fresh-Context Handoff Packet (Anti-Bloat & Anti-Bias)

Pass **ONLY** these three artifacts to the read-only verifier subagent:
1. **Project root path + `ACCEPTANCE.md`** (the approved contract, scope exclusions, governance file pointer, and Layer 1–3 definitions).
2. **Changed files / diff:** list of created/modified files (plus `git status --porcelain` and `git diff <baseline SHA>` when `.git` exists; pass untracked `??` files by path because `git diff` omits them).
3. **Final fresh Layer 2 summary:** exact commands run and exit codes for `GATE-01`..`GATE-07` (including any `N/A` rationale or HTTP-fallback note).

**Do NOT pass** the implementer's prior chat transcript, repair attempt stories, excuses, or self-congratulatory summaries. The verifier must judge only the contract and the code on disk.

---

## 3. Strict Two-Stage Review Protocol

The verifier executes both stages strictly in order without modifying any file:

### Stage 1 — Spec Compliance & Anti-Cheat (Blocking)
1. **Complete `MUST` wiring:** Verify every `MUST` `AC-XXX` and accepted Domain Engineering Upgrade traces from a real entry point through real logic/storage to real automated tests — no stubs, `TODO`, `FIXME`, `NotImplemented`, empty handlers, or canned test-only returns. If `ACCEPTANCE.md` has `UI Preview Checkpoint: Enabled`, verify zero temporary preview mock data (`PREVIEW_MOCK_*`), stub stores, or hardcoded sample payloads remain in production paths.
2. **Scope & Governance discipline:** Confirm zero `Out of Scope` leakage, zero violations of detected governance files (`AGENTS.md`, `CLAUDE.md`, `CONSTITUTION.md`), and zero unapproved Rule 4 architectural deviations.
3. **Anti-Cheat hygiene:** Search tests and configs for `.skip`, `.only`, `xit`, `@pytest.mark.skip`, `xfail`, `t.Skip`, commented-out assertions, or weakened lint/type rules (`@ts-ignore` / `eslint-disable` masking real errors).
4. **Runtime & Human-Check honesty:** Verify Web UI `GATE-07` obeys the **Browser-First** rule (or explicitly documents fallback limits in `Evidence`), and confirm every Layer 3 (`Human Check`) checkbox remains strictly unchecked (`[ ]`).

### Stage 2 — Code Quality & Vibe Security Baseline (Actionable Defects Only)
1. **Vibe Security Baseline (all 5 checks; mark inapplicable `N/A` for pure offline/local CLI scripts):**
   - **Secrets & Env Hygiene:** No hardcoded keys/tokens; `.env*` gitignored & untracked; no server secrets exposed under client prefixes (`NEXT_PUBLIC_`, `VITE_`, `EXPO_PUBLIC_`).
   - **Input Validation & Injection Safety:** Validated `POST`/`PUT`/`PATCH` payloads and dynamic sort/filter params; parameterized queries only; no `eval` / `new Function` on untrusted input.
   - **Auth & Data Access Boundaries:** Protected endpoints enforce auth/authz checks; no permissive BaaS catch-all rules (`USING (true)` on sensitive tables) when auth or BaaS is in scope.
   - **Error & Log Hygiene:** No raw stack traces, internal SQL errors, or secrets returned in HTTP/API responses.
   - **Attack Surface Cleanup:** No stray debug endpoints, auth-bypass flags, or dead routes left active.
2. **Real defects only:** Flag concrete boundary/edge-case bugs, unhandled error paths, race conditions, or resource/temp-file leaks. Explicitly ignore stylistic nitpicks, naming preferences, or unsolicited refactors.

---

## 4. Required Output Schema

The verifier must reply with **one** verdict header and structured evidence:

```text
VERDICT: VERIFIED | ISSUES_FOUND
STAGE 1 (Spec Compliance & Anti-Cheat): PASS | FAIL
STAGE 2 (Code Quality & Vibe Security Baseline): PASS | FAIL
VERIFIED FILES: <comma-separated list of files actually inspected>

FINDINGS:
- None
  (or numbered actionable items using the tags below)
  1. [STAGE-1 / BLOCKER] <file:line> (<AC-XXX / GATE-XX>): <concrete defect>
  2. [STAGE-2 / SECURITY] <file:line> (<check #>): <concrete security risk>
  3. [STAGE-2 / QUALITY] <file:line>: <real edge-case bug or non-blocking note>
```

---

## 5. Bounded Fix & Re-Check Policy

- Every **`[STAGE-1 / BLOCKER]`** and **`[STAGE-2 / SECURITY]`** finding **must** be fixed before marking `ACCEPTANCE.md` `PASSED`.
- Fixes count against the existing dual repair caps (**5 rounds/issue**, **15 rounds/session**) and must be persisted in `ACCEPTANCE.md` (`## Live Execution State`).
- After fixing, re-run affected Layer 2 gates freshly (`Static → Logic → Runtime`), then run **at most 1 re-verification pass** (hard cap: **2 independent verifier passes total per session**).
- `[STAGE-2 / QUALITY]` non-blocking observations may be listed transparently in the final report if fixing them would expand scope or risk regressions.
- If blocking findings still remain after Pass 2 (or if repair caps are hit), revert broken experimental edits and escalate cleanly via `impossible.md`.

---

## 6. Read-Only Verifier Prompt Template

Copy and fill only the bracketed fields when spawning the fresh read-only subagent:

```text
You are a read-only Independent Two-Stage Verifier auditing a finished project.
Do NOT modify any files. Follow strict Stage 1 -> Stage 2 inspection and cite
exact file:line evidence for every finding. Ignore stylistic nitpicks.

Project Root: <absolute-path-to-project>
Contract: <absolute-path-to-ACCEPTANCE.md>
Changed Files / Diff Scope: <file list or git diff command/output>
Fresh Layer 2 Summary:
<GATE-01..GATE-07 commands and exit codes>

Execute:
1. Stage 1 — Spec Compliance & Anti-Cheat (BLOCKING):
   - Every MUST AC-XXX and accepted upgrade wired end-to-end with real tests (no stubs, TODO, NotImplemented, canned returns, or leftover preview mock data if UI Preview Checkpoint was Enabled).
   - Zero Out of Scope leakage, governance rule violations (AGENTS.md/CLAUDE.md/CONSTITUTION.md), or unapproved Rule 4 deviations.
   - Zero anti-cheat hits (.skip, .only, xfail, t.Skip, deleted assertions, weakened configs, or auto-checked Layer 3 [x]).
   - Web UI GATE-07 follows Browser-First policy (or explicitly records fallback limits).
2. Stage 2 — Code Quality & Vibe Security Baseline:
   - Check all 5 Vibe Security Baseline rules (Secrets/Env & .gitignore, Input Validation/Injection, Auth/Data Boundaries, Error/Log Hygiene, Attack Surface Cleanup).
   - Report only real boundary bugs, unhandled errors, or resource leaks.

Respond strictly using this schema:
VERDICT: VERIFIED | ISSUES_FOUND
STAGE 1 (Spec Compliance & Anti-Cheat): PASS | FAIL
STAGE 2 (Code Quality & Vibe Security Baseline): PASS | FAIL
VERIFIED FILES: <files inspected>
FINDINGS:
- None (or numbered [STAGE-1 / BLOCKER] / [STAGE-2 / SECURITY] / [STAGE-2 / QUALITY] items with file:line and AC/GATE ref)
```
