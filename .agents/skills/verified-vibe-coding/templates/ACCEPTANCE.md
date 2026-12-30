# ACCEPTANCE.md — Verification Contract

> **Purpose:** Single source of truth defining when this project is complete.
> **Status:** `DRAFT` | `APPROVED` | `IN_PROGRESS` | `PASSED` | `BLOCKED`
> **Project:** `<project-name>`
> **Mode:** `Greenfield` | `Brownfield`
> **User Language:** `<e.g., Vietnamese | English>`
> **Stack:** `<language / framework / runtime / package manager / test runner>`
> **Max Repair Rounds per Issue:** `5`
> **Max Repair Rounds per Session:** `15`
> **Escalation File:** `impossible.md`
> **Last Updated:** `<YYYY-MM-DD>`

## Agent Rules (Non-Negotiable)

1. **No fake passes:** Never delete, skip, `.only`, comment out, or weaken existing tests/assertions just to make a gate pass, and never write hardcoded stubs, canned return values, or unwired placeholder logic solely to satisfy a test.
2. **Evidence required:** Only mark an item `PASS` after actually running its command in the current state of the repo and capturing the result. Output from before the latest code edit is stale and invalid — apply `IDENTIFY → RUN → READ → VERIFY → CLAIM` fresh after final edits.
3. **Hard stop:** If a single failure or `AC-XXX` fails after **5 distinct-hypothesis repair rounds**, or if total repair rounds across the session reach **15**, stop editing that path and escalate it to `impossible.md`.
4. **Guardrails:** Request explicit user approval before bulk file deletion, global environment/system changes, handling real secrets/production data, paid API calls, or deployment.
5. **Human Check boundary:** Never auto-check items in Layer 3 (`Human Check`). Leave them for user review.

---

## 0. Scope & Constraints

- **Goal (1–2 sentences):** `<clear statement of what the user wants built>`
- **In Scope (MVP):**
  - `<core feature 1>`
  - `<core feature 2>`
- **Out of Scope (Do Not Build):**
  - `<explicit exclusion 1>`
  - `<explicit exclusion 2>`
- **Key Environment Constraints:** `<OS, Node/Python version, local-only vs external DB, no-paid-API rules, etc.>`
- **Baseline Status (Brownfield only):** `<N/A (Greenfield) | existing build/test baseline before edits>`

---

## 1. Layer 1 — Behavioral Scenarios (`Given–When–Then`)

Each requirement MUST map to concrete, observable behavior and link to an automated test or smoke check whenever possible.

Status values: `PENDING` | `PASS` | `FAIL` | `BLOCKED`

### `AC-001` — `<Short Feature Name>`
- **Priority:** `MUST` | `SHOULD`
- **Given:** `<initial state / precondition / seed data>`
- **When:** `<exact user action, API request, or CLI invocation>`
- **Then:** `<observable, verifiable outcome including state persistence if relevant>`
- **Edge Case to Cover:** `<invalid input, empty state, duplicate action, timeout, etc.>`
- **Linked Check:** `<test file path & test name, or smoke test command>`
- **Status:** `PENDING`
- **Evidence / Note:** `<command summary or IMP-XXX if blocked>`

### `AC-002` — `<Short Feature Name>`
- **Priority:** `MUST` | `SHOULD`
- **Given:** `<initial state>`
- **When:** `<action>`
- **Then:** `<observable outcome>`
- **Edge Case to Cover:** `<edge case>`
- **Linked Check:** `<test file path or smoke test command>`
- **Status:** `PENDING`
- **Evidence / Note:** `<none yet>`

<!-- Add AC-003, AC-004, ... as needed -->

---

## 2. Layer 2 — Automated Verification Gates

Replace `<placeholder>` commands with the exact scripts for the chosen project stack. Mark unused gates as `N/A` with a 1-line reason.

Run applicable gates strictly in tier order (`Static → Logic → Runtime`) on the latest code state; resolve all failures in an earlier tier before debugging a later tier.

| Gate ID | Tier | Check | Exact Command | Pass Condition | Status | Evidence (Exit Code / Summary) |
| --- | --- | --- | --- | --- | --- | --- |
| `GATE-01` | Static | Install / Dependency check | `<install command or N/A>` | Exit code `0`, no lockfile corruption | `PENDING` | — |
| `GATE-02` | Static | Build / Compile | `<build command>` | Exit code `0`, zero build errors | `PENDING` | — |
| `GATE-03` | Static | Typecheck | `<typecheck command or N/A>` | Exit code `0`, zero type errors | `PENDING` | — |
| `GATE-04` | Static | Lint / Format check | `<lint command or N/A>` | Exit code `0`, zero blocking errors | `PENDING` | — |
| `GATE-05` | Logic | Unit Tests | `<unit test command>` | Exit code `0`, all required tests pass | `PENDING` | — |
| `GATE-06` | Logic | Integration / E2E Tests | `<integration/e2e command or N/A>` | Exit code `0`, covers all `MUST` ACs | `PENDING` | — |
| `GATE-07` | Runtime | Smoke Test (Real Run) | `<start app / curl / CLI run command>` | Starts cleanly, primary flow responds as expected, clean shutdown | `PENDING` | — |

---

## 3. Layer 3 — Human Check (Subjective Review Only)

Items that automated checks cannot reliably judge. Present these to the user in the final report.

*Adapt to project type: keep visual checks for Web/Mobile; for Backend API, CLI, or Automation Scripts, mark irrelevant UI items `N/A` and focus on CLI ergonomics, help text, API docs/error clarity, and output readability.*

- [ ] **UI / Visual Hierarchy:** Layout, spacing, contrast, and readability look clean on target viewport(s).
- [ ] **User Flow Feel:** Primary workflow feels intuitive and matches user expectations.
- [ ] **Copy / Language:** Labels, error messages, and documentation match the target language and tone.
- [ ] **Domain Specific Check:** `<add any subjective check specific to this project>`

---

## 4. Completion Sign-Off

The autonomous loop may declare **DONE** if and only if:
- [ ] Every `MUST` criterion in Layer 1 is `PASS` (any unfinished `SHOULD` item is explicitly noted as deferred or logged in `impossible.md`).
- [ ] Every applicable gate in Layer 2 is `PASS` with recorded command output from the latest code state.
- [ ] Goal-backward wiring verified: every `MUST` flow executes real end-to-end logic with no `TODO`, `NotImplemented`, or hardcoded stubs.
- [ ] No unresolved blockers remain in `impossible.md` (otherwise final status is `BLOCKED`).
- [ ] Layer 3 items are listed cleanly for the user's manual inspection.
- [ ] No temporary debug files, broken mocks, or skipped tests were left behind.

**Final Run Verdict:** `PENDING` | `PASSED` | `BLOCKED`
**Final Verification Timestamp:** `<YYYY-MM-DD HH:MM>`
**Unresolved Escalations:** `<None | IMP-001, ...>`
