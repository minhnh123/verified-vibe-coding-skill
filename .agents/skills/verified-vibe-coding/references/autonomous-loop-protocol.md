# Autonomous Execution & Bounded Repair Protocol (Beat 2)

Use this reference during **Beat 2** immediately after the user approves the Implementation Plan and `ACCEPTANCE.md`. Run continuously to either verified **`PASSED`** completion or safe **`BLOCKED`** handoff via `impossible.md`.

> **Routing Note:** Fresh Beat 2 runs follow **Sections 1–7 (Mode A)**. When the user asks to resume and solve `OPEN` blockers in an existing `impossible.md`, jump directly to **Section 8 (Mode B — Resume & Solve from `impossible.md`)** while continuing to enforce Sections 3–7 rules.

---

## 1. Entry & Execution Mindset

1. Confirm the user explicitly approved Beat 1.
2. Update `ACCEPTANCE.md`:
   - `Status: DRAFT` → `APPROVED` → `IN_PROGRESS`.
   - Record today's date in `Last Updated`.
3. Initialize two explicit repair counters in your working notes (reset only when a new user-approved run begins):
   - `issue_rounds[id] = 0` for each `AC-XXX` or `GATE-XX` (hard cap: **5**).
   - `session_total_rounds = 0` across the entire autonomous session (hard cap: **15**).
4. **Zero micromanagement:** Proceed through scaffolding, dependency install, coding, tests, verification, and bounded repair without asking intermediate questions. Interrupt the user ONLY for mandatory **Safety Guardrails** (`GUARDRAIL_HIT`).

---

## 2. Build & Test-Paired Implementation

1. Scaffold the minimal clean project layout defined in the approved Plan.
2. Run `GATE-01` (Install / Dependencies) early to verify the environment and lockfile before building feature code.
3. Implement vertically milestone-by-milestone:
   - Write real end-to-end logic (no placeholder stubs, hardcoded return fixtures, or deferred `TODO` paths for `MUST` flows).
   - Pair every `MUST` scenario in Layer 1 with automated unit/integration tests covering its `Given–When–Then` contract **and** its declared `Edge Case`.
   - Keep changes strictly inside `In Scope` — do not build items listed in `Out of Scope`.
   - In `Brownfield` projects, keep unrelated existing modules untouched and preserve existing passing tests.

---

## 3. Strict Tiered Execution & Repair Priority (`Static → Logic → Runtime`)

Always execute and stabilize Layer 2 verification gates strictly in this order:

1. **Tier 1 — Static (`GATE-01`..`GATE-04`):** Install → Build/Compile → Typecheck → Lint/Format.
2. **Tier 2 — Logic (`GATE-05`..`GATE-06`):** Unit Tests → Integration / E2E Tests.
3. **Tier 3 — Runtime (`GATE-07`):** Real Smoke Test (self-contained start → probe → stop, or isolated fixture run).

### Zero Cross-Tier Overlap Rule
- **Fix lower tiers first:** Do NOT investigate or patch `Logic` failures while any `Static` gate is red. Do NOT patch `Runtime` failures while any `Static` or `Logic` gate is red.
- **Why:** Compiler, import, and type errors cascade into misleading test and runtime failures; stabilizing tier-by-tier prevents overlapping edits and wasted repair rounds.
- **Regression check after edits:** Whenever a fix touches code to clear a `Logic` or `Runtime` failure, re-run affected earlier tiers (`Static`, then `Logic`) to ensure nothing regressed.

---

## 4. Bounded Repair Loop (Dual Caps: 5/Issue & 15/Session)

Each time a gate or `AC-XXX` fails during verification, enter a disciplined repair round. **Both caps apply simultaneously:**
- **Per-issue cap:** max **5** distinct-hypothesis rounds for any single stuck `AC-XXX` or `GATE-XX`.
- **Per-session cap:** max **15** total repair rounds across the entire autonomous run.

### 6-Step Round Discipline

1. **Capture Exact Failing Signal:** Record the exact command, exit code, and trimmed decisive error lines (never guess from memory or truncate the root error).
2. **Root-Cause Investigation First (`NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST`):**
   - Inspect the exact failing file(s), stack trace frames, types, and data flow.
   - Check recent changes and environment assumptions (paths, OS shell behavior, ports, fixtures).
   - Before writing any edit, check whether the failure is actually an **Early Circuit-Breaker** trigger (`EXTERNAL_BLOCKER`, `SPEC_CONFLICT`, `GUARDRAIL_HIT`).
3. **Formulate ONE Distinct Hypothesis:**
   - State a single, specific, falsifiable hypothesis explaining the failure.
   - Compare it against all previous rounds for this issue. **Repeating an earlier hypothesis or making a cosmetic tweak does NOT count as a valid new strategy.**
   - Increment `issue_rounds[id]` by `1` and `session_total_rounds` by `1`.
4. **Apply Minimal Targeted Fix:** Edit only the files needed to test that single hypothesis. Do not mix multiple unrelated speculative edits in one round.
5. **Re-Verify Failing Check + Regression Check:** Run the failing gate/test fresh (plus affected earlier tiers). Read the full outcome and exit code.
6. **Keep or Revert:**
   - If the check turns green and no earlier gate broke → reset focus to the next failing item (keeping tier order `Static → Logic → Runtime`).
   - If the fix failed AND broke previously passing gates (or left dead experimental code) → **revert that failed experiment immediately** before starting the next round or escalating.

---

## 5. Circuit Breakers & Escalation Protocol (`impossible.md`)

Stop retrying and escalate safely when **any** trigger fires:

| Trigger | Condition | Owner | When to Trigger |
| --- | --- | --- | --- |
| `EXTERNAL_BLOCKER` | Missing API key/credential, unreachable DB/network, missing OS tool/emulator, permission error | `HUMAN` | **Immediately at Round 0 or 1** once confirmed — do NOT burn rounds 2–5 |
| `GUARDRAIL_HIT` | Fixing the issue requires bulk delete, global config change, real secrets/prod data, paid API, or real deployment | `HUMAN` | **Immediately at Round 0 or 1** — pause and request approval or escalate |
| `SPEC_CONFLICT` | Contradictory requirements or impossible combination under the approved stack/constraints | `HUMAN` | **Immediately at Round 0 or 1** once proven |
| `MAX_ROUNDS_REACHED` | Same `AC-XXX` or `GATE-XX` still fails after **5** distinct-hypothesis rounds | `FUTURE_MODEL` | Immediately after Round 5 fails |
| `SESSION_CAP_REACHED` | `session_total_rounds` reaches **15** while any `MUST` AC or applicable Layer 2 gate remains failing | `FUTURE_MODEL` | Immediately after Round 15 fails |

### Additional Identical-Error Circuit Breaker
- If **2 consecutive rounds** produce the exact same environmental, tooling, or permission error signature with zero diagnostic change, re-evaluate for `EXTERNAL_BLOCKER` and escalate early instead of wasting remaining rounds.

### Clean Handoff Procedure
1. Revert any failed experimental edits associated with the blocked item so previously passing code stays clean.
2. Re-run the previously passing gates to verify and capture post-rollback green proof (exact command + exit code).
3. If `SESSION_CAP_REACHED` has **NOT** fired, you may finish completely independent, non-blocked `MUST` ACs within the remaining session budget before stopping; otherwise stop immediately.
4. Load the [impossible.md template](../templates/impossible.md) and write `impossible.md` at the project root:
   - Record `Session Repair Rounds Used: <total> / 15` and assign the exact `Owner` (`FUTURE_MODEL` or `HUMAN`) in both `Blocker Summary` and each `IMP-XXX` entry.
   - Populate `Future-Model Handoff Snapshot` (`Attempted By`, `Repo Snapshot`, `Runtime / Key Versions`, `Fastest Repro Command`, `Key Entry Files`, and `Do-Not-Repeat Dead Ends`).
   - Include exact failing command, exit code, trimmed error output, the distinct-hypothesis attempt table (rounds used), evidence-based root-cause diagnosis & what was ruled out, passing vs blocked impact, and owner-specific next actions (**Option A / Option B** for `HUMAN`, or **Brief for Next Stronger Model** for `FUTURE_MODEL`) plus the exact re-verification command.
5. Update `ACCEPTANCE.md`:
   - Set `Status: BLOCKED` and `Final Run Verdict: BLOCKED`.
   - Mark blocked AC/gate statuses as `BLOCKED` and reference `IMP-XXX` in `Evidence / Note`.
   - Update `Unresolved Escalations` and `Final Verification Timestamp`.

---

## 6. Anti-Cheat & Final Sign-Off Audit

### Absolute Prohibitions
- **NEVER** delete, skip, comment out, or disable existing tests or assertions.
- **NEVER** leave `.only`, `.skip`, `xit`, `@pytest.mark.skip`, `xfail`, or `t.Skip` to manufacture a green run.
- **NEVER** weaken `tsconfig`, ESLint/Ruff rules, compiler flags, or test assertions just to suppress errors.
- **NEVER** hardcode canned return values, special-case test inputs, or mock out the core logic under test.
- **NEVER** auto-check items in Layer 3 (`Human Check`).

### Goal-Backward Wiring Audit (Before Final Sign-Off)
Work backwards from every `MUST` scenario in `ACCEPTANCE.md`:
- Verify the real entry point calls real domain/storage logic end-to-end.
- Confirm zero stray `TODO`, `FIXME`, `NotImplemented`, empty event handlers, or unwired routes remain in `MUST` paths.
- Remove any temporary debug logs, scratch artifacts, or leftover fixture directories.

### Fresh Full Verification Gate (`IDENTIFY → RUN → READ → VERIFY → CLAIM`)
Do NOT claim `PASSED` based on partial runs or pre-edit logs:
1. **IDENTIFY** every applicable gate in Layer 2 (`GATE-01`..`GATE-07`).
2. **RUN** them freshly in strict order (`Static → Logic → Runtime`) on the final unmodified code state.
3. **READ** the full stdout/stderr summary and exact exit code of every command.
4. **VERIFY** every `MUST` AC is `PASS`, every applicable gate exited `0`, zero unresolved blockers exist in `impossible.md`, and no deferred `SHOULD` items are hidden.
5. **CLAIM** completion by updating `ACCEPTANCE.md` (`Status: PASSED`, `Final Run Verdict: PASSED`, exact timestamps, exit codes, and short evidence summaries). Use factual evidence only — never use hedging claims like *"should pass"* or *"probably fixed"*.

---

## 7. Final Report Format (Render in User's Language — Default Vietnamese)

### When `PASSED`
Include these sections concisely in the user's language:
1. **Verdict & Summary:** `PASSED` status, 2–4 bullets describing what was built and key files created/modified.
2. **Layer 1 Acceptance Matrix:** Compact table of `AC-XXX` (`Priority`, `Status`, `Linked Check`).
3. **Layer 2 Verification Evidence:** Exact command, exit code, and 1-line summary for each `GATE-01`..`GATE-07` (including any `N/A` rationale). Mention total repair rounds used (`<total> / 15`).
4. **Deferred `SHOULD` Items (if any):** Explicitly list anything optional left out.
5. **Layer 3 — `Human Check` (For User Review):** Present the unchecked subjective items cleanly so the user can inspect UI/UX/copy/domain feel.
6. **How to Run Locally:** Exact copy-pasteable command(s) + clickable link to `ACCEPTANCE.md`.

### When `BLOCKED`
Include these sections concisely in the user's language:
1. **Verdict & Round Summary:** `BLOCKED` status, repair rounds used (`<X> / 5` per blocked issue, `<total> / 15` session total), trigger reason(s), and `Owner` (`FUTURE_MODEL` vs `HUMAN`).
2. **Verified Working Parts:** List `AC-XXX` and `GATE-XX` items confirmed `PASS` (with post-rollback green proof).
3. **Blocked Item(s) & Root Cause:** Concise summary referencing `IMP-XXX` (full logs, handoff snapshot, and attempt table live in `impossible.md`).
4. **Next Action (By Owner):** For `HUMAN` blockers, present the exact decision, env var, approval, or Option A/B fallback needed from the user. For `FUTURE_MODEL` blockers, state that the entry is ready for Model-to-Future-Model Handoff via `impossible.md` (with the target brief and re-verification command recorded inside).
5. **Links:** Clickable links to both `impossible.md` and `ACCEPTANCE.md`.

---

## 8. Mode B — Resume & Solve from `impossible.md` (Newer Model Retry Protocol)

Use this protocol when the user explicitly hands over an existing `impossible.md` (and `ACCEPTANCE.md`) asking to solve, retry, or resume `OPEN` blockers — without restarting the Beat 1 interview from scratch unless `ACCEPTANCE.md` is missing essential scope or Layer 2 commands:

1. **Scan & Filter `impossible.md`:** Read `impossible.md` and `ACCEPTANCE.md`. Queue every entry with `Status: OPEN` and `Owner: FUTURE_MODEL` for autonomous solving. List any remaining `Status: OPEN` entries with `Owner: HUMAN` separately in the final report — **never** bypass guardrails, fabricate credentials, or force through `HUMAN`-owned blockers unless the user explicitly resolved or approved them in the current prompt.
2. **Confirm Baseline & Reproduce:** Run the baseline passing gates from `ACCEPTANCE.md` plus each queued entry's `Fastest Repro Command` to verify repository hygiene and confirm the failure still reproduces before making any edit.
3. **Study Prior History (No-Repeat Rule):** Read every prior model's `Future-Model Handoff Snapshot`, `Repair Attempt Log`, `Root Cause Diagnosis`, and `Do-Not-Repeat Dead Ends`. **Strictly prohibited:** repeating identical hypotheses or cosmetic tweaks that already failed in earlier model attempts; every repair round must test a genuinely distinct new hypothesis.
4. **Fresh Bounded Repair Budget:** Grant the newer model a fresh dual cap (**`5` rounds/issue**, **`15` rounds/session**) and execute under strict `Static → Logic → Runtime` tier priority, rollback hygiene, and Anti-Cheat rules (Sections 3–6).
5. **Close Out (Resolve or Append-Only Escalation):**
   - **If resolved:** Run all applicable Layer 2 gates in `ACCEPTANCE.md` freshly (`Static → Logic → Runtime`, `IDENTIFY → RUN → READ → VERIFY → CLAIM`). Mark solved entries `Status: RESOLVED` with concrete verification evidence in `Resolution Log`, update `Unresolved Blockers` / `Overall Status`, and update `ACCEPTANCE.md` (`Status: PASSED` and `Final Run Verdict: PASSED` when all `MUST` ACs and applicable gates pass with zero `OPEN` blockers remaining; keep `BLOCKED` if any `HUMAN` blocker stays `OPEN`).
   - **If still unresolved:** Revert failed experimental edits so passing gates stay green (record fresh post-rollback green proof). **Append** a new `##### Model Attempt Block — <Model / Agent, YYYY-MM-DD>` beneath the entry's `Repair Attempt Log` (never overwriting prior model history), update `Do-Not-Repeat Dead Ends` and `Brief for Next Stronger Model`, append a retry-failed line to `Resolution Log`, keep `ACCEPTANCE.md` at `Status: BLOCKED`, and halt safely with the Section 7 `BLOCKED` report.
