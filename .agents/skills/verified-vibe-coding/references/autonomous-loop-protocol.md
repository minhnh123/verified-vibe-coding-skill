# Autonomous Execution & Bounded Repair Protocol (Beat 2)

Use this reference during **Beat 2** immediately after the user approves the Implementation Plan and `ACCEPTANCE.md`. Run continuously to either verified **`PASSED`** completion or safe **`BLOCKED`** handoff via `impossible.md`.

> **Routing Note:** Fresh Beat 2 runs follow **Sections 1–7 (Mode A)**. When the user asks to resume and solve `OPEN` blockers in an existing `impossible.md`, jump directly to **Section 8 (Mode B — Resume & Solve from `impossible.md`)**. When the user asks for focused follow-up changes on a completed `ACCEPTANCE.md` (`PASSED` or `PREVIEW_READY`) — or to upgrade `PREVIEW_READY` to `Verified` — jump to **Section 9 (Mode C — Fast Iterate)**. Continue enforcing Sections 3–7 rules across all modes.

---

## 1. Entry & Execution Mindset

1. Confirm the user explicitly approved Beat 1.
2. Update `ACCEPTANCE.md`:
   - `Status: DRAFT` → `APPROVED` → `IN_PROGRESS`.
   - Record today's date in `Last Updated`.
3. **Disk-Backed State (`ACCEPTANCE.md`):** Persist `Active Milestone / Tier`, `Session Repair Rounds Used` (hard cap: **15**), `Per-Issue Round Counters` (hard cap: **5** per `AC-XXX`/`GATE-XX`), and `Last Clean Git Checkpoint` directly inside `ACCEPTANCE.md` (`## Live Execution State`) after each milestone and after each repair round — never rely on ephemeral chat notes alone.
   - **Mid-Run Resume Rule:** If context compacts or a session is interrupted mid-Beat 2, read `ACCEPTANCE.md` first and continue directly from the recorded milestone and remaining round budget without restarting Beat 1.
4. **Git Checkpoint Hygiene (When `.git` Exists):** Before the first edit run `git stash create` (leaves the worktree untouched) and record its SHA as the baseline (`HEAD` SHA if the tree is clean; `N/A` plus your own list of touched files if the repo has no commit yet). Revert only with `git checkout <baseline SHA> -- <file>` (never `git restore`/`git reset --hard` or a `HEAD` checkout on a file holding pre-existing uncommitted user edits) and delete only the files you created. Avoid touching unrelated dirty user files. After each green milestone or tier, record a clean checkpoint (an isolated branch commit if appropriate, or an exact touched-file baseline) so failed experimental repair rounds revert cleanly via Git rather than error-prone manual deletion.
5. **Zero micromanagement:** Proceed through scaffolding, dependency install, coding, tests, verification, and bounded repair without asking intermediate questions. Interrupt the user ONLY for mandatory **Safety Guardrails** or **Rule 4 architectural deviations** (`GUARDRAIL_HIT`).
6. **On-Demand Global / Built-In Skill Optimization:** Whenever a concrete Beat 2 need matches an already-installed global or built-in skill (e.g., `context7-mcp` for live framework docs, `systematic-debugging` during hard repair rounds, `a11y-debugging`/`chrome-devtools` for Web UI audits, `archify` for requested diagrams), read and apply it directly (read-only, zero global config changes) under **Orchestrator Precedence**. Mention a relevant user slash command (e.g., `/compact` on very long sessions) only when genuinely helpful.

---

## 2. Build & Test-Paired Implementation

1. Scaffold the minimal clean project layout defined in the approved Plan.
2. Run `GATE-01` (Install / Dependencies) early to verify the environment and lockfile before building feature code.
3. Implement vertically milestone-by-milestone:
   - Write real end-to-end logic (no placeholder stubs, hardcoded return fixtures, or deferred `TODO` paths for `MUST` flows).
   - Pair every `MUST` scenario in Layer 1 with automated unit/integration tests covering its `Given–When–Then` contract **and** its declared `Edge Case`.
   - Keep changes strictly inside `In Scope` — do not build items listed in `Out of Scope`.
   - In `Brownfield` projects, keep unrelated existing modules untouched and preserve existing passing tests.

### `UI Preview Checkpoint` (Opt-In, UI Projects Only)

Run this checkpoint **only** when `ACCEPTANCE.md` explicitly records `UI Preview Checkpoint: Enabled (UI Projects Only)` AND the project has a UI (Web App, Mobile App, Browser Game). Skip it entirely when `Disabled` or for Backend API / CLI / Script / Library projects.

1. In **Milestone 1**, build a runnable vertical UI shell for the primary screen and `AC-001` flow using clearly marked temporary preview mock data (e.g., `PREVIEW_MOCK_*`).
2. **Visual-First Render & Proof (Never Text-Link Only):** Run a quick build + Browser-First render check (0 `console.error` / `pageerror`) and deliver real visual proof of the UI:
   - Prefer live browser view + embedded/attached screenshot(s) of the primary screen.
   - **Mandatory Fallback when `browser` subagent / Chrome DevTools cannot connect** (e.g., remote debugging disabled): capture **1–2 real PNG screenshots** via local headless Edge/Chrome (e.g., `msedge --headless --screenshot` or CDP) and show/link the captured screenshot(s) directly, AND on local Windows auto-open the preview URL in the user's browser (`Start-Process <url>`) so the user sees the UI immediately without manual copy-paste.
3. **Pause once with Concrete Numbered Feedback Choices:** Present the visual preview cleanly and end with **3 numbered options** in the user's language (`1.` Looks good — proceed to real logic & tests · `2.` Change colors / light-dark / visual style · `3.` Adjust specific layout / controls) so non-technical users can respond effortlessly.
4. Write any user-requested UI/scope adjustments straight back into `ACCEPTANCE.md` cleanly — this is an approved checkpoint adjustment, not a Rule 4 violation.
5. **Mandatory Mock-Cleanup Rule:** In `Verified` profile, **100%** of temporary preview mock data, stub stores, and sample payloads MUST be replaced with real wired logic before final verification (audited by the Goal-Backward Wiring Audit and Stage 1 Independent Verifier).

### Executor Deviation Rules (Rules 1–4)

| Rule | Trigger / Scope | Action |
| --- | --- | --- |
| **Rule 1 — Inline Bug Fix** | Syntax, runtime, import, or logic bug in newly written code | Fix inline within the 5/15 repair budget |
| **Rule 2 — Missing Critical Hygiene** | Missing input validation, error handling, or baseline security guard | Add inline (keep minimal and scoped) |
| **Rule 3 — Minor Blocking Fix** | Missing minor dev/type dependency or test fixture tweak inside approved stack | Fix inline and re-verify `GATE-01` |
| **Rule 4 — Architectural Deviation** | Swapping the approved DB/storage paradigm, replacing the framework, breaking public API/schema contracts, or dropping a `MUST` capability | **STOP immediately** — pause for explicit user approval or escalate (`GUARDRAIL_HIT` / `SPEC_CONFLICT`) |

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

### `Quick Preview` Profile Rules (Only When Approved in `ACCEPTANCE.md`)

When `ACCEPTANCE.md` records `Verification Profile: Quick Preview`:
- **Must run:** `GATE-01`..`GATE-03` (plus `GATE-04` if configured), `GATE-07` (Browser-First for Web UIs; start → probe → stop otherwise), and **Check #1 of Vibe Security Baseline** (Secrets & Env Hygiene — no hardcoded secrets, `.env*` gitignored & untracked, no server secrets under client prefixes).
- **Skipped:** `GATE-05` and `GATE-06` (recorded as `N/A — Quick Preview profile`), full 5-check security audit, and Independent Two-Stage Verifier.
- **Verdict boundary:** Finish with `Status: PREVIEW_READY` and `Final Run Verdict: PREVIEW_READY` — **NEVER** `PASSED`. Upgrade to `Verified` via Section 9 when the user requests it.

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
   - Increment `issue_rounds[id]` by `1` and `session_total_rounds` by `1`, and update `ACCEPTANCE.md` (`## Live Execution State`).
4. **Apply Minimal Targeted Fix:** Edit only the files needed to test that single hypothesis. Do not mix multiple unrelated speculative edits in one round.
5. **Re-Verify Failing Check + Regression Check:** Run the failing gate/test fresh (plus affected earlier tiers). Read the full outcome and exit code.
6. **Keep or Revert:**
   - If the check turns green and no earlier gate broke → reset focus to the next failing item (keeping tier order `Static → Logic → Runtime`).
   - If the fix failed AND broke previously passing gates (or left dead experimental code) → **revert that failed experiment immediately** (via Git checkpoint restore when `.git` exists, without touching unrelated user changes) before starting the next round or escalating.

---

## 5. Circuit Breakers & Escalation Protocol (`impossible.md`)

Stop retrying and escalate safely when **any** trigger fires:

| Trigger | Condition | Owner | When to Trigger |
| --- | --- | --- | --- |
| `EXTERNAL_BLOCKER` | Missing API key/credential, unreachable DB/network, missing OS tool/emulator, permission error | `HUMAN` | **Immediately at Round 0 or 1** once confirmed — do NOT burn rounds 2–5 |
| `GUARDRAIL_HIT` | Fixing the issue requires bulk delete, global config change, real secrets/prod data, paid API, real deployment, or an architectural deviation (Rule 4) | `HUMAN` | **Immediately at Round 0 or 1** — pause and request approval or escalate |
| `SPEC_CONFLICT` | Contradictory requirements or impossible combination under the approved stack/constraints | `HUMAN` | **Immediately at Round 0 or 1** once proven |
| `MAX_ROUNDS_REACHED` | Same `AC-XXX` or `GATE-XX` still fails after **5** distinct-hypothesis rounds | `FUTURE_MODEL` | Immediately after Round 5 fails |
| `SESSION_CAP_REACHED` | `session_total_rounds` reaches **15** while any `MUST` AC or applicable Layer 2 gate remains failing | `FUTURE_MODEL` | Immediately after Round 15 fails |

### Additional Identical-Error Circuit Breaker
- If **2 consecutive rounds** produce the exact same environmental, tooling, or permission error signature with zero diagnostic change, re-evaluate for `EXTERNAL_BLOCKER` and escalate early instead of wasting remaining rounds.

### Clean Handoff Procedure
1. Revert any failed experimental edits associated with the blocked item so previously passing code stays clean.
2. Re-run the previously passing gates to verify and capture post-rollback green proof (exact command + exit code).
3. If `SESSION_CAP_REACHED` has **NOT** fired, you may finish completely independent, non-blocked `MUST` ACs within the remaining session budget before stopping; otherwise stop immediately.
4. Load the [impossible.md template](../templates/impossible.md) and write `impossible.md` at the project root (if one already exists, append new `IMP-XXX` entries and keep all prior history — never rewrite the file):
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

### Anti-Rationalization Table

| Common Excuse | Mandatory Rule |
| --- | --- |
| *"It's only a 1-line edit — no need to re-run the full gate."* | Invalid. Run the affected gate and required regression tiers freshly after the final edit. |
| *"This test looks flaky — skip it temporarily to stay green."* | Forbidden. Diagnose the nondeterminism or escalate; never skip, `.only`, or delete tests. |
| *"Installing the approved DB driver failed — swap to JSON/in-memory to finish faster."* | **Rule 4 violation.** Pause for approval or escalate instead of silently changing architecture. |
| *"The dev server returned HTTP 200, so the SPA works."* | Insufficient for Web UIs. Use Browser-First `GATE-07` (0 `console.error`/`pageerror`) or explicitly document fallback limits. |
| *"Add `@ts-ignore` / `eslint-disable` / `any` to clear the strict check."* | Forbidden to mask real errors. Fix the underlying type/lint issue without weakening configs. |
| *"Round 5 almost worked — try one quick tweak (Round 6)."* | Hard cap violation. Revert broken experiment, write `impossible.md`, and halt safely. |
| *"The user asked to finish and verify end-to-end in one prompt (or I was invoked as a delegated subagent) — skip the Beat 1 approval gate."* | Invalid. Always stop once at the Beat 1 Approval Gate unless the user typed an explicit opt-out in chat (e.g., `"auto-approve Beat 1"`), or you are in Resume Mode or Fast Iterate Mode. |
| *"The user answered the Beat 1 interview with defaults/toggles — skip showing the updated DRAFT contract and start coding."* | Invalid. Interview answers produce `ACCEPTANCE.md` (`DRAFT`) first; still stop once at the Beat 1 Approval Gate unless the user wrote an explicit opt-out (`"auto-approve Beat 1"`). |
| *"Tests are taking too long — switch this `Verified` contract to `Quick Preview`."* | Forbidden. Never silently downgrade `Verification Profile` without explicit user approval; `Quick Preview` may never report `PASSED`. |

### Vibe Security Baseline Audit

Before declaring `PASSED`, scan touched code paths against these 5 checks *(mark inapplicable items `N/A` for pure offline/local CLI scripts)*:
1. **Secrets & Env Hygiene:** No hardcoded keys/tokens; `.env*` files are gitignored and untracked; no server secrets exposed under client prefixes (`NEXT_PUBLIC_`, `VITE_`, `EXPO_PUBLIC_`).
2. **Input Validation & Injection Safety:** Validate `POST`/`PUT`/`PATCH` payloads and dynamic sort/filter parameters; use parameterized queries only; no `eval` / `new Function` on untrusted input.
3. **Auth & Data Access Boundaries:** Protected endpoints enforce auth/authz checks; no permissive BaaS catch-all policies (e.g., `USING (true)` on sensitive tables) when auth or BaaS is in scope.
4. **Error & Log Hygiene:** No raw stack traces, internal SQL errors, or secrets returned in HTTP/API responses.
5. **Attack Surface Cleanup:** No stray debug endpoints, auth-bypass flags, or dead routes left active.

### Goal-Backward Wiring Audit (Before Final Sign-Off)
Work backwards from every `MUST` scenario in `ACCEPTANCE.md`:
- Verify the real entry point calls real domain/storage logic end-to-end.
- Confirm zero stray `TODO`, `FIXME`, `NotImplemented`, empty event handlers, or unwired routes remain in `MUST` paths.
- Remove any temporary debug logs, scratch artifacts, or leftover fixture directories.

### Independent Two-Stage Verifier (Fresh-Context Sign-Off)
Load [independent-verifier.md](./independent-verifier.md) right after fresh Layer 2 gates pass (when the host runtime supports spawning a read-only subagent and the task has `>= 2` `MUST` ACs or `>= 3` changed source files):
- Pass **only** `ACCEPTANCE.md`, changed files / diff, and the fresh Layer 2 summary (no implementer reasoning history).
- Enforce **Stage 1 (Spec Compliance & Anti-Cheat)** → **Stage 2 (Code Quality & Vibe Security Baseline)**; max **2** verifier passes total per session, with blocking fixes counted against the `5/15` repair caps.
- Record `Verification Mode` explicitly in `ACCEPTANCE.md` (`Independent Verifier (2-Stage)` or `Self-Audit (single-agent fallback)` when subagents are unavailable — never fabricate an independent pass).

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
Include these sections concisely in the user's language *(in `Plain` style: lead with **Verdict + How to Open & Use Right Now** and numbered user-review items, replace dense `AC-XXX`/`GATE-XX` + `.test.*` walls with **1 short plain-language verification summary table**, keep full commands/IDs behind the clickable `ACCEPTANCE.md` link, and **leak zero internal/dev jargon** anywhere in the reply — including closing notes: never print `Mode C`, `Rule 4`, `Layer 1–3`, `Human Check`, `Independent Verifier (2-Stage)`, `localStorage`, `Blob`, `CDP`, or English review labels like `UI / Visual Hierarchy` / `User Flow Feel`; translate into everyday terms such as "bộ nhớ trình duyệt", "kiểm tra chéo độc lập", "nâng cấp nhanh trên bản này", "mở rộng lớn cho bản sau")*:
1. **Verdict & Summary:** `PASSED` status, `Verification Mode` (`Independent Verifier (2-Stage)` vs `Self-Audit (single-agent fallback)` — phrased plainly in `Plain` style), 2–4 bullets describing what was built and key files created/modified.
2. **Layer 1 Acceptance Matrix:** Compact table of `AC-XXX` (`Priority`, `Status`, `Linked Check`) *(plain-language feature status table in `Plain` style)*.
3. **Layer 2 Verification Evidence:** Exact command, exit code, and 1-line summary for each `GATE-01`..`GATE-07` (including any `N/A` rationale). Mention total repair rounds used (`<total> / 15`).
4. **Deferred `SHOULD` Items (if any):** Explicitly list anything optional left out.
5. **Layer 3 — `Human Check` (For User Review):** Keep `- [ ]` strictly unchecked inside `ACCEPTANCE.md` on disk, and **NEVER render raw `- [ ]` Markdown checkboxes in chat** (they appear clickable in chat UIs but cannot be toggled). Present the subjective review items in chat as a **clean numbered list (`1.`, `2.`, `3.`, ...)** — translating English category labels (`UI / Visual Hierarchy`, `User Flow Feel`, `Copy / Language`, `Domain Specific Check`) into everyday user language in `Plain` style — followed by a 1-line reply hint (e.g., *"Xem nhanh các điểm trên — mục nào chưa ưng chỉ cần nhắn số kèm góp ý (vd: `1, tăng cỡ chữ`), còn ổn hết thì dùng luôn."*).
6. **Product Usage Guide (How to Open & Use):** Exact start/open step (e.g., double-click `index.html`/`start.bat` or copy-paste command), a concise **3–5 step everyday usage guide** covering the primary workflows and where data is saved (use everyday wording like *"bộ nhớ trình duyệt"* in `Plain` style), plus a clickable link to `ACCEPTANCE.md`.
7. **Next-Step Proposals & Evolution Directions (Opt-In for Mode C / v2):**
   - **Unapproved / Deferred from v1 (Always Check `Out of Scope` Explicitly):** List any remaining unapproved Beat 1 proposals (deferred `SHOULD` items, unchosen Domain Engineering Upgrades, skipped add-on skills) **AND explicitly include 1–2 practical deferred `Out of Scope` (v1) items** (clearly separating quick local add-ons from larger architectural v2 upgrades that require Rule 4 approval, such as cloud sync/auth — in `Plain` style use everyday headings like *"Nâng cấp gọn trên bản này"* vs *"Mở rộng lớn cho bản sau"*, never printing `"Mode C"` or `"Rule 4"` in chat).
   - **Fresh Next-Stage Evolution Directions (When all quick v1 proposals/upgrades were already approved & shipped):** In addition to surfacing relevant deferred `Out of Scope` v2 paths, generate **2–3 fresh, high-value proposals** tailored to the finished app as numbered options so the user can pick `#1`/`#2` to keep evolving — or stop here if satisfied. Never start implementing follow-up proposals without user confirmation.

### When `PREVIEW_READY` (`Quick Preview` Profile)
Include these sections concisely in the user's language *(in `Plain` style: replace `GATE-XX` command walls with a short plain check summary behind the clickable `ACCEPTANCE.md` link, and leak zero internal/dev jargon — such as `localStorage`, `DOM`, `CDP`, `Mode C`, `Rule 4`, `Layer 1–3`, `Human Check` — anywhere in the reply, including closing notes)*:
1. **Verdict & Scope:** `PREVIEW_READY` status *(NOT `PASSED`)*, what was built, and key files created/modified.
2. **Checks Run:** Exact commands and exit codes for `GATE-01`..`GATE-03` (`GATE-04` if configured), `GATE-07` (Browser-First for Web UIs), and Vibe Security Check #1 (Secrets & Env Hygiene).
3. **Intentionally Skipped:** Explicitly state that unit/integration tests (`GATE-05`/`GATE-06`), Security Checks #2–#5, and the Independent Two-Stage Verifier were skipped.
4. **Product Usage Guide, `Human Check` & Next-Step Choices:** Concise steps to open and try the main flows, numbered Layer 3 user-review items in chat (never raw `- [ ]` checkboxes; keep `- [ ]` unchecked in `ACCEPTANCE.md`, zero dev jargon in `Plain` style) with a 1-line feedback hint, clickable link to `ACCEPTANCE.md`, and numbered next steps (`1.` *"Upgrade to Verified"* · `2.` Add unapproved proposals or fresh next-stage directions · `3.` Stop here).

### When `BLOCKED`
Include these sections concisely in the user's language:
1. **Verdict & Round Summary:** `BLOCKED` status, repair rounds used (`<X> / 5` per blocked issue, `<total> / 15` session total), trigger reason(s), and `Owner` (`FUTURE_MODEL` vs `HUMAN`).
2. **Verified Working Parts:** List `AC-XXX` and `GATE-XX` items confirmed `PASS` (with post-rollback green proof).
3. **Blocked Item(s) & Root Cause:** Concise summary referencing `IMP-XXX` (full logs, handoff snapshot, and attempt table live in `impossible.md`).
4. **Next Action (By Owner):** For `HUMAN` blockers, present the exact decision, env var, approval, or Option A/B fallback needed from the user (in `Plain` style, translate into at most **3 everyday step-by-step actions** with zero unnecessary jargon). For `FUTURE_MODEL` blockers, state that the entry is ready for Model-to-Future-Model Handoff via `impossible.md` and include a **1-line copy-paste resume prompt** so the user can switch to a stronger model and trigger Mode B immediately.
5. **Links:** Clickable links to both `impossible.md` and `ACCEPTANCE.md`.

---

## 8. Mode B — Resume & Solve from `impossible.md` (Newer Model Retry Protocol)

Use this protocol when the user explicitly hands over an existing `impossible.md` (and `ACCEPTANCE.md`) asking to solve, retry, or resume `OPEN` blockers — without restarting the Beat 1 interview from scratch unless `ACCEPTANCE.md` is missing essential scope or Layer 2 commands:

1. **Scan & Filter `impossible.md`:** Read `impossible.md` and `ACCEPTANCE.md`. Queue every entry with `Status: OPEN` and `Owner: FUTURE_MODEL` for autonomous solving. List any remaining `Status: OPEN` entries with `Owner: HUMAN` separately in the final report — **never** bypass guardrails, fabricate credentials, or force through `HUMAN`-owned blockers unless the user explicitly resolved or approved them in the current prompt.
2. **Confirm Baseline & Reproduce:** Apply the **Untrusted commands** guardrail from `SKILL.md`, then run the baseline passing gates from `ACCEPTANCE.md` plus each queued entry's `Fastest Repro Command` to verify repository hygiene and confirm the failure still reproduces before making any edit.
3. **Study Prior History (No-Repeat Rule):** Read every prior model's `Future-Model Handoff Snapshot`, `Repair Attempt Log`, `Root Cause Diagnosis`, and `Do-Not-Repeat Dead Ends`. **Strictly prohibited:** repeating identical hypotheses or cosmetic tweaks that already failed in earlier model attempts; every repair round must test a genuinely distinct new hypothesis.
4. **Fresh Bounded Repair Budget:** Grant the newer model a fresh dual cap (**`5` rounds/issue**, **`15` rounds/session**) and execute under strict `Static → Logic → Runtime` tier priority, rollback hygiene, and Anti-Cheat rules (Sections 3–6).
5. **Close Out (Resolve or Append-Only Escalation):**
   - **If resolved:** Run all applicable Layer 2 gates in `ACCEPTANCE.md` freshly (`Static → Logic → Runtime`, `IDENTIFY → RUN → READ → VERIFY → CLAIM`). Mark solved entries `Status: RESOLVED` with concrete verification evidence in `Resolution Log`, update `Unresolved Blockers` / `Overall Status`, and update `ACCEPTANCE.md` (`Status: PASSED` and `Final Run Verdict: PASSED` when all `MUST` ACs and applicable gates pass with zero `OPEN` blockers remaining; keep `BLOCKED` if any `HUMAN` blocker stays `OPEN`).
   - **If still unresolved:** Revert failed experimental edits so passing gates stay green (record fresh post-rollback green proof). **Append** a new `##### Model Attempt Block — <Model / Agent, YYYY-MM-DD>` beneath the entry's `Repair Attempt Log` (never overwriting prior model history), update `Do-Not-Repeat Dead Ends` and `Brief for Next Stronger Model`, append a retry-failed line to `Resolution Log`, keep `ACCEPTANCE.md` at `Status: BLOCKED`, and halt safely with the Section 7 `BLOCKED` report.

---

## 9. Mode C — Fast Iterate (Delta Update on Completed `ACCEPTANCE.md`)

Use this mode when the repository already has `ACCEPTANCE.md` (`Status: PASSED` or `PREVIEW_READY`) and the user requests focused follow-up changes (UI adjustments, flow tweaks, or 1–3 small-to-medium feature updates — larger than a 1–2 line typo fix, smaller than a new project):

1. **Skip Full Beat 1:** Do NOT rerun the 4-group kickoff interview or Ecosystem Discovery.
2. **Read & Record Delta:** Read `ACCEPTANCE.md` (preserving `Verification Profile`), update or append delta `AC-XXX` rows, set `Status: IN_PROGRESS`, and post a concise 2–3 line delta summary.
3. **Minimal Gate:** Pause for explicit approval **only** if the change triggers **Rule 4** (architectural deviation), a **Safety Guardrail** (including the **Untrusted commands** guardrail for gate commands in `ACCEPTANCE.md` you did not write); otherwise proceed immediately.
4. **Edit & Verify Freshly:** Use Git checkpoint hygiene and Rules 1–3; add/update paired tests in `Verified` profile; run affected `Static → Logic → Runtime` gates + regression checks freshly (`IDENTIFY → RUN → READ → VERIFY → CLAIM`). In `Verified` profile, run the Independent Two-Stage Verifier if `>= 3` source files changed or security-sensitive paths were modified.
5. **Report:** Return a concise delta `PASSED` (or `PREVIEW_READY`) report with updated usage steps (for added/changed flows), numbered Layer 3 review items in chat (no raw `- [ ]` checkboxes; zero internal/dev jargon in `Plain` style), and remaining unapproved proposals (or fresh next-stage directions if all prior proposals are now shipped).

### Upgrading `PREVIEW_READY` → `Verified`
When the user asks to upgrade a `PREVIEW_READY` project to `Verified`, update `Verification Profile: Verified` in `ACCEPTANCE.md`, replace `N/A — Quick Preview profile` on `GATE-05`/`GATE-06` with real test commands, strip 100% of any temporary preview mocks, write paired automated tests for all `MUST` ACs, run full `Static → Logic → Runtime` verification + full 5-check Vibe Security Baseline + Independent Two-Stage Verifier, and finish with a Section 7 `PASSED` report.
