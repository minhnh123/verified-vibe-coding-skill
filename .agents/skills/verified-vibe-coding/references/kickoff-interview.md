# Kickoff Interview & Contract Authoring (Beat 1)

Use this reference during **Beat 1** to clarify project intent, stack, and boundaries in **one compact turn**, then generate the Implementation Plan and `ACCEPTANCE.md` (`DRAFT`) for single-pass approval.

---

## Step 0 — Silent Workspace Scan (Before Asking Anything)

Inspect the workspace silently before writing the interview message:

1. Check top-level directory structure and repository markers (`.git`, `src/`, `app/`, `tests/`).
2. Look for existing manifests and configuration files:
   - JavaScript / TypeScript: `package.json`, `pnpm-lock.yaml`, `package-lock.json`, `bun.lockb`, `tsconfig.json`, `vite.config.*`, `next.config.*`
   - Python: `pyproject.toml`, `requirements.txt`, `uv.lock`, `poetry.lock`, `pytest.ini`
   - Go / Rust: `go.mod`, `Cargo.toml`
   - Mobile: `pubspec.yaml` (Flutter), `app.json` / `expo` deps (React Native)
   - Task runners & CI: `Makefile`, `justfile`, `.github/workflows/*.yml`
   - Project governance & agent instruction files: `AGENTS.md`, `CLAUDE.md`, `CONSTITUTION.md` *(treat non-conflicting repository rules inside these files as baseline project conventions alongside `ACCEPTANCE.md`; `verified-vibe-coding` safety, anti-cheat, and verification rules retain Orchestrator Precedence)*
3. Classify the project mode:
   - **`Greenfield`:** Empty directory or no application manifest yet.
   - **`Brownfield`:** Existing source code and manifests detected.
4. For **`Brownfield`** projects:
   - Record the existing stack, package manager, scripts, and test runner.
   - Produce a **4-Line Brownfield Context Map** (captured concisely in `0. Scope & Constraints` of `ACCEPTANCE.md`):
     1. **Architecture & directory pattern** (e.g., feature folders, layered MVC, monorepo packages).
     2. **Core libraries & conventions to reuse** (state, validation, ORM/DB, HTTP client, test harness).
     3. **Error handling & code style conventions** (result wrappers, logging, naming, linting).
     4. **Touch vs. do-not-touch module boundaries** (safe targets vs. unrelated code to leave intact).
   - Check recent status and read-only facts only; run the repo's existing build/test scripts for `Baseline Status` only when the user owns the repo, never executing unfamiliar scripts before Beat 1 approval (otherwise record `Baseline Status: not run`).
5. **No redundant questions:** Never ask the user about stack details, runtimes, or conventions already explicitly declared by the repo or the user's opening prompt. Confirm them briefly instead.

---

## Step 1 — Single-Turn Compact Interview

Deliver **ONE** structured message in the **user's language** (default **Vietnamese**) grouped into at most **4 crisp sections**. Keep it scannable so the user can reply in under 30 seconds.

### The 4 Required Question Groups

1. **Project Stack & Runtime** *(skip/confirm what the repo or prompt already specifies)*
   - Application type: Web App / Mobile App / Backend API / CLI Tool / Automation Script / Library.
   - Language, framework, package manager, storage/DB (local file/SQLite vs external DB), and test runner.
2. **MVP Scope (`In Scope`)**
   - Propose 2–5 concrete `MUST` user flows derived directly from the user's goal.
   - Optionally suggest 1–2 `SHOULD` enhancements that can be deferred if blocked.
   - For extremely broad or ambiguous prompts, you may offer 2 crisp scope tiers (**Minimal Core `(Recommended)`** vs. **Expanded v1**) selectable in one word inside the same turn.
3. **Environment & Operational Constraints**
   - Target OS and runtime versions, local-only vs external services, no-paid-API rule, auth/no-auth for v1, offline requirements, and target language for UI/CLI copy.
4. **Explicit Exclusions (`Out of Scope`)**
   - Propose 2–4 concrete items intentionally excluded from v1 (e.g., production deployment, complex RBAC/OAuth, real payment processing, multi-tenant billing) to prevent scope creep.

### Domain Engineering Upgrades (Optional Jargon-to-Feature Suggestions)

When the user's initial request is broad, high-level, or non-technical (e.g., "build a 2D platformer game", "make a booking web app", "create an order system"), proactively bridge the vocabulary gap by suggesting high-leverage domain-specific engineering patterns the user may not know to ask for.

- **Activation Condition (Skip When Already Specified):**
  - Activate only when the prompt is underspecified or open-ended.
  - **Skip** this step if the user already supplied a detailed technical specification, explicit engineering patterns, or explicitly asked for a bare-bones prototype.
- **Dynamic Selection (3–5 Items Max, No Hardcoded Glossary):**
  - Derive **3–5 highest-impact domain concepts** dynamically for the actual project category — never dump a long textbook list.
  - *Illustrative examples only (always tailor to the user's project):*
    - **Game:** Delta Time (`dt`), Coyote Time & Input Buffering, Finite State Machine (FSM), AABB Collision / Hitbox-Hurtbox separation, Object Pooling.
    - **Web / Frontend UI:** Design Tokens, Debouncing/Throttling, Optimistic UI, Skeleton Loaders, Virtualization, Semantic HTML & Accessibility (a11y).
    - **Backend / Transactional System:** ACID Transactions, Idempotency, Race-Condition Locking, RBAC, Rate Limiting, Webhook Exponential Backoff.
    - **CLI / Automation:** Dry-Run Mode, Atomic File Writes, Graceful Shutdown/Cleanup, Structured Exit Codes & Logging.
- **Compact Plain-Language Presentation (Folded Into Beat 1 — Zero Extra Rounds):**
  - Present inside the same Beat 1 kickoff message using a compact table:
    `| # | Engineering Concept | Plain-Language Impact (Why It Matters Here) | Suggested Tier |`
  - Tag each item as `Recommended (v1)` or `Optional (v2)`.
  - Offer a frictionless reply shortcut directly beneath the table (e.g., *"Reply `Default` to include Recommended items, list specific numbers like `1, 3`, or `Skip` to keep v1 minimal."*).
- **Mandatory Contract Binding (No Vague Promises):**
  - Every concept the user accepts **MUST** be translated into at least one concrete, verifiable `Given–When–Then` requirement (and corresponding automated test/gate) in `ACCEPTANCE.md` — never treat accepted upgrades as informal prose.
  - Pass accepted upgrades into `ecosystem-discovery.md` (`Domain Attribute Breakdown`) so they inform `In Scope` dimensions without duplicating add-on suggestions.

### Adaptive Communication Style (Auto-Detected, Zero Extra Questions)

Detect tone automatically from the opening prompt and workspace scan — **never** ask users to self-rate their technical skill level:
- **`Plain` style:** Auto-select when the prompt is vague, broad, or non-technical (no explicit stack, API, or schema specs). Phrase questions in everyday user-language terms and keep infrastructure choices behind simple `(Recommended)` defaults. Keep every part of a `Plain`-style reply — including defaults and any closing notes — free of low-level dev jargon (`localStorage`, `DOM`, `CDP`, `API`, `unit/integration`, `AC-XXX`, `GATE-XX`, `Mode C`, `Rule 4`); use everyday phrasing (e.g., "browser storage" / "bộ nhớ trình duyệt") instead.
- **`Technical` style:** Auto-select for `Brownfield` repos or prompts specifying concrete stack, API, or schema requirements. Use concise engineering terminology.

### Optional Execution Toggles (Folded Into Beat 1)

Offer these compact choices inside the same single Beat 1 turn (zero extra rounds):
- **`Verification Profile`:** `Verified (Recommended)` vs **`Quick Preview`** (faster, lower-token prototype run: keeps `GATE-01`..`GATE-03`, `GATE-07` (Browser-First for Web UIs), and Secrets & Env Hygiene; marks `GATE-05`/`GATE-06` as `N/A — Quick Preview profile` and skips Independent Verifier; ends as `PREVIEW_READY`, upgradeable to `Verified` in one reply).
- **`UI Preview Checkpoint` *(UI projects only — Web, Mobile, Browser Game; omit for Backend API / CLI / Script / Library)*:** **Disabled by default.** Offer it as an optional toggle and enable it **only** if the user explicitly opts in during Beat 1.

### Interaction Rules

- **Recommend a default for every open question:** Prefix the best simple, locally verifiable option with `(Recommended)`.
- **One-reply fast-forward:** End the message with a clear shortcut (translated into the user's language), e.g., inviting the user to reply *"OK, use all recommended defaults"* or override only the numbered items they want changed.
- **Avoid multi-turn fatigue:** Do NOT drip-feed questions across multiple rounds. Only ask a brief follow-up if the user's answer introduces a direct `SPEC_CONFLICT` or omits a hard blocker required to write Layer 2 commands.
- **Wait before drafting (no Turn 1 merge):** Stop after delivering the Step 1 interview message and wait for the user's reply. Do **NOT** pre-create `ACCEPTANCE.md` (`DRAFT`) or merge Step 1 with the Step 2/3 Approval Gate before the user answers.

---

## Smart Defaults Matrix (Stack-Agnostic)

Prefer minimal, zero-paid-API, locally verifiable stacks when the user has no preference:

| Project Archetype | Recommended Stack | Storage (MVP) | Test & Smoke Strategy |
| --- | --- | --- | --- |
| **Web App (Simple / Offline / Non-Coder)** | Zero-build Vanilla HTML/CSS/JS (opens directly via `index.html`, no npm server needed) | `localStorage` (+ optional JSON backup) | `node --check`, `node --test` on pure logic, headless browser smoke test (`file://` or local HTTP) |
| **Web App (Multi-View / Full-Stack)** | TypeScript + Vite + React (or Next.js if SSR/API routes needed), `pnpm`/`npm` | In-memory or SQLite / `localStorage` | `tsc`, ESLint/Biome, Vitest + Testing Library, Playwright or HTTP smoke test |
| **Backend API** | FastAPI (`uv`/`pytest`) or Express/Fastify TS (`vitest`) or Go `net/http` | SQLite local file (easily swappable later) | Typecheck + lint, unit & API integration tests, live HTTP start → probe → stop |
| **CLI Tool** | Python (`typer`/`click` + `pytest`) or Node/TS (`commander` + `vitest`) or Go | Local JSON/YAML/SQLite file | Build/check + unit tests, real CLI run on temp fixtures verifying exit code `0` and error path non-zero |
| **Automation / Data Script** | Python 3.11+ (`uv`/venv + `ruff` + `pytest`) or PowerShell/Node | Local input/output files in temp dir | Static/lint check, unit tests on pure transforms, dry-run/fixture run verifying idempotency |
| **Mobile App** | Flutter (`flutter test`, `flutter analyze`) or Expo React Native (TS + Jest) | Local state / SQLite / AsyncStorage | Analyze/typecheck/lint + widget/unit tests; note simulator availability for `GATE-07` |
| **Library / SDK** | Match ecosystem (`tsup`/Vitest, `pyproject`/pytest, `cargo test`, `go test`) | Stateless | Build/pack check + typecheck + lint + unit/integration tests + minimal consumer import smoke test |

*Note: Always respect the user's explicitly requested stack over these defaults. For Windows environments, choose cross-platform scripts or PowerShell-compatible smoke commands.*

---

## Step 2 — Authoring the Plan & `ACCEPTANCE.md` (`DRAFT`)

After the user responds to the interview, produce both artifacts in English *(Step 1 answers — including `Verification Profile`, `UI Preview Checkpoint`, scope, and upgrade choices — feed `DRAFT` authoring and are NOT Beat 2 execution approval)*:

1. **Concise Implementation Plan** (architecture/file layout, ordered milestones, key risks/assumptions).
2. **`ACCEPTANCE.md` at the project root** (copied from [ACCEPTANCE.md template](../templates/ACCEPTANCE.md), `Status: DRAFT`):
   - Fill every header field (`Project`, `Mode`, `Verification Profile`, `UI Preview Checkpoint`, `User Language`, `Stack`, `Last Updated`). Record `Verification Profile: Verified` unless the user chose `Quick Preview`. Record `UI Preview Checkpoint: Enabled (UI Projects Only)` **only** if the user explicitly opted in during Beat 1; otherwise record `Disabled`. Keep `Max Repair Rounds per Issue: 5` and `Max Repair Rounds per Session: 15`.
   - Write `0. Scope & Constraints`, including `Governance / Rules Detected` (`AGENTS.md`, `CLAUDE.md`, `CONSTITUTION.md`, or `None`), plus `Baseline Status` and the 4-line `Brownfield Context Map` for Brownfield repos.
   - Initialize `Live Execution State (Disk-Backed)` (`Active Milestone / Tier: Not Started`, `Session Repair Rounds Used: 0 / 15`, `Last Clean Git Checkpoint`, `Per-Issue Round Counters`).
   - Author **Layer 1 (`Given–When–Then`)**:
     - Cover every `MUST` flow with a crisp `AC-001`, `AC-002`, ... scenario.
     - Translate every user-accepted **Domain Engineering Upgrade** from Step 1 into at least one concrete `AC-XXX` scenario and linked automated check (never leave accepted upgrades as informal prose).
     - `Given`: exact precondition or seed state.
     - `When`: exact user action, HTTP request, or CLI invocation.
     - `Then`: concrete, observable outcome (status code, output, persisted state).
     - `Edge Case to Cover`: at least one failure/boundary case (empty input, invalid format, duplicate action, not found, timeout).
     - `Linked Check`: concrete test file path/name or smoke command.
     - Keep vague words (*"nice"*, *"fast"*, *"clean"*, *"intuitive"*) OUT of Layer 1 — place them in Layer 3 (`Human Check`).
   - Author **Layer 2 (`GATE-01`..`GATE-07`)** using [stack-gates-catalog.md](./stack-gates-catalog.md):
     - Replace every `<placeholder>` with an exact runnable command.
     - Mark unused gates explicitly as `N/A` with a 1-line technical rationale.
     - When `Verification Profile` is `Quick Preview`, mark `GATE-05` and `GATE-06` explicitly as `N/A — Quick Preview profile` while keeping `GATE-01`..`GATE-03` (and `GATE-04` if configured) plus `GATE-07` active.
     - For Brownfield projects, include existing test/lint/build suites so regressions are caught.
   - Adapt **Layer 3 (`Human Check`)** without auto-checking any box:
     - Keep visual/UX items for Web/Mobile.
     - For Backend API / CLI / Automation Scripts, mark UI visual checks `N/A` and tailor the domain-specific item (e.g., CLI `--help` clarity, error message actionability, API schema readability).

---

## Step 3 — Dual-Track Ecosystem Discovery & Domain Attribute Breakdown (Always-On in `Verified`, Scaled by Detail)

Load [ecosystem-discovery.md](./ecosystem-discovery.md) for **every `Verified` project** — both broad/generic prompts and detailed specifications — so every project gets relevant quality-improving skill suggestions (skip **only** when `Verification Profile` is `Quick Preview` unless the user explicitly asks for add-ons; if skipped in `Quick Preview`, surface the opt-in offer as a numbered option in the bottom action menu, never buried inside a settings line):
- **Global & Built-In Reuse First:** Before proposing downloads, check already-installed Global / Built-in skills (and relevant slash commands when task scale fits) and surface **1–3 high-leverage ready-to-use skills** (zero install) that optimize this project.
- **Broad / Generic Prompts (`Core Quality Mode`):** Alongside ready-to-use global/built-in skills, always propose **1–3 core project-quality external gap skills** matching the project type & stack (e.g., UI/UX design skills such as `frontend-design` for UI apps, plus security, architecture, or testing improvements — declarative Markdown-only in `Plain` style).
- **Detailed Specs, Themes, or Specialized Domains (`Detailed Dual-Track Mode`):** Run full tailored Discovery — ready-to-use global/built-in picks + Track A core engineering + `Step 1B` Domain Attribute Breakdown + Track B targeted niche/domain/theme skills closely matched to the user's specific requirements.

Execute:

1. **Derive Track A & Initial Track B Cues:** Select applicable pillars for **Track A** (`Project Type + Stack` → 6 core engineering dimensions, skipping `UI / UX & Accessibility` for non-UI projects) and extract explicit **Track B** domain/theme signals from the user's initial prompt and Beat 1 replies (`None` if absent).
2. **Domain Attribute Breakdown (`Step 1B`):** Decompose the specific product category into **5–8 core domain attributes** tagged `In Scope — Gap`, `In Scope — Covered`, or `Out of Scope (v1)`. Only the **top 2–3 highest-leverage `In Scope — Gap` attributes** advance to Track B lookup; never search for `Out of Scope (v1)` items.
3. **Coverage Audit & Dual-Track Safety Filter:** Check workspace/machine tools and `verified-vibe-coding` itself first to avoid duplication. Apply the strict 3-criteria bar to **Track A** (Reputable, High Adoption, Actively Maintained 6–12 months); allow low-star candidates on **Track B** ONLY with `Niche / Low-Star` labeling, declarative-first preference + `Manual Review Required` flag for executable scripts/hooks, and **Pre-Activation Content Inspection**. Zero fabrication: write `Unverified` if metrics cannot be confirmed, or `No verified niche skill found` with a general-skill + plan-guidelines fallback.
4. **Single-Message Summary & Matrix Output:** Place the **Compact Domain Attribute Summary** directly above the 7-column **Project Quality Dimensions & Recommended Add-ons** table (with explicit Attribute-to-Add-on Traceability on every Track B row, max **1** per `Gap`, max **4 Track A** + max **2–3 Track B** new add-ons, top **2–3** marked `(Recommended)`) plus a brief **Token Budget** advisory (pick 2–4 core items) directly beneath the Plan + `ACCEPTANCE.md` summary so the user replies **once** — never add a separate turn.

### Pre-Approval Checklist

Before presenting Beat 1 output to the user, verify:
- [ ] Zero `<placeholder>` strings remain in `ACCEPTANCE.md`.
- [ ] Every `MUST` AC has an observable `Then`, an edge case, and a concrete `Linked Check`.
- [ ] Every user-accepted **Domain Engineering Upgrade** from Step 1 is translated into a concrete, verifiable requirement (`AC-XXX` / `GATE-XX`) in `ACCEPTANCE.md` and passed into `Domain Attribute Breakdown` without duplicating add-ons.
- [ ] Every row in Layer 2 has an exact command or `N/A` + reason.
- [ ] **Cross-Artifact Traceability Check:** 100% of `MUST` `AC-XXX` scenarios and accepted `Domain Engineering Upgrades` appear in both the Implementation Plan and Layer 1/Layer 2 (`Linked Check`), with zero conflicts against `Out of Scope` or detected `AGENTS.md`/`CLAUDE.md`/`CONSTITUTION.md` rules.
- [ ] `Out of Scope` exclusions and Safety Guardrails are clearly recorded.
- [ ] Scaled Ecosystem Discovery executed cleanly (`Verified`: core 1–3 skills for broad prompts OR full Track A max 4 + Step 1B + Track B top 2–3 `In Scope — Gap` for detailed/themed specs, zero fabrication, zero unauthorized installs) **OR** skipped strictly under `Quick Preview` with a numbered opt-in option at the bottom.
- [ ] `Verification Profile` (`Verified` or `Quick Preview`) and `UI Preview Checkpoint` (`Disabled` unless explicitly chosen) are recorded in `ACCEPTANCE.md`.
- [ ] All Layer 3 checkboxes are unchecked (`[ ]`).
- [ ] `Status` is `DRAFT` (do NOT start writing production code yet).

Render the Beat 1 approval message cleanly in the **user's language** so the most actionable information sits at the bottom viewport (where chat auto-scrolls):

**In `Plain` style (Visual-First, Zero Dev Jargon):**
- Do **NOT** dump file trees (`src/{...}.mjs`), `AC-XXX`/`GATE-XX` ID walls, or dev jargon (`SSE`, `unit/integration/smoke`) into chat — keep technical details inside `ACCEPTANCE.md` and show only 1 quiet link at the bottom.
- Present a **30-Second Plain Summary** structured visually:
  1. **Scope Table (2 columns):** `In v1 (What you will see & do)` | `Intentionally NOT in v1` (3–5 crisp everyday rows).
  2. **3-Step Plain Roadmap:** 1 everyday line per step (e.g., *Build preview → Wire real logic → Auto-test before handover*), plus plain-language `Run Settings` (`Verification Profile`, `UI Preview Checkpoint`).
  3. **Skills to Optimize This Project (Right Above Action Menu):** Clearly separate **Ready on Machine (Global / Built-in — zero install, max 2–3)** from **Optional External Skills (1–3 declarative Markdown-only bullets with any safety flags visible)**.
  4. **Quick Scope Check & Numbered Bottom Action Menu:** Invite the user to call out any single item under *"Intentionally NOT in v1"* they actually need now, followed immediately at the very bottom by a clear numbered menu (and use host interactive pickers like `ask_question` for compact choices when available):
     - `1.` Approve & start now (use ready-on-machine skills, skip external installs)
     - `2.` Approve + install recommended external skill(s) (e.g. `#1`, `#2`) *(or, in `Quick Preview` if Discovery was skipped: suggest add-ons first)*
     - `3.` Adjust scope / settings (state what to change)

**In `Technical` style:** Open with the **30-Second Plain Summary**, then concisely link/summarize the Implementation Plan, `ACCEPTANCE.md`, and the 7-column Dual-Track Discovery table directly above the 1-reply numbered approval menu.

**STOP ONCE** to wait for explicit approval before entering Beat 2. If the user has not yet explicitly approved the finalized `DRAFT` contract (or changed `Verification Profile`, `UI Preview Checkpoint`, scope, or upgrades from any prior summary), update `ACCEPTANCE.md` (`Status: DRAFT`) and pause once for explicit approval before installing dependencies or writing production code. Even if the opening prompt asks to *"complete and verify end-to-end before handing over"* or you are invoked as a delegated subagent, still stop once at this Beat 1 gate unless the user explicitly types an opt-out phrase in chat (e.g., `"auto-approve Beat 1"` / `"skip Beat 1 approval"`), or you are in Resume Mode or Fast Iterate Mode.
