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
   - If practical, run existing non-destructive checks (or check recent status) so `Baseline Status` in `ACCEPTANCE.md` reflects reality before any edits.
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

### Interaction Rules

- **Recommend a default for every open question:** Prefix the best simple, locally verifiable option with `(Recommended)`.
- **One-reply fast-forward:** End the message with a clear shortcut (translated into the user's language), e.g., inviting the user to reply *"OK, use all recommended defaults"* or override only the numbered items they want changed.
- **Avoid multi-turn fatigue:** Do NOT drip-feed questions across multiple rounds. Only ask a brief follow-up if the user's answer introduces a direct `SPEC_CONFLICT` or omits a hard blocker required to write Layer 2 commands.

---

## Smart Defaults Matrix (Stack-Agnostic)

Prefer minimal, zero-paid-API, locally verifiable stacks when the user has no preference:

| Project Archetype | Recommended Stack | Storage (MVP) | Test & Smoke Strategy |
| --- | --- | --- | --- |
| **Web App** | TypeScript + Vite + React (or Next.js if SSR/API routes needed), `pnpm`/`npm` | In-memory or SQLite / `localStorage` | `tsc`, ESLint/Biome, Vitest + Testing Library, Playwright or HTTP smoke test |
| **Backend API** | FastAPI (`uv`/`pytest`) or Express/Fastify TS (`vitest`) or Go `net/http` | SQLite local file (easily swappable later) | Typecheck + lint, unit & API integration tests, live HTTP start → probe → stop |
| **CLI Tool** | Python (`typer`/`click` + `pytest`) or Node/TS (`commander` + `vitest`) or Go | Local JSON/YAML/SQLite file | Build/check + unit tests, real CLI run on temp fixtures verifying exit code `0` and error path non-zero |
| **Automation / Data Script** | Python 3.11+ (`uv`/venv + `ruff` + `pytest`) or PowerShell/Node | Local input/output files in temp dir | Static/lint check, unit tests on pure transforms, dry-run/fixture run verifying idempotency |
| **Mobile App** | Flutter (`flutter test`, `flutter analyze`) or Expo React Native (TS + Jest) | Local state / SQLite / AsyncStorage | Analyze/typecheck/lint + widget/unit tests; note simulator availability for `GATE-07` |
| **Library / SDK** | Match ecosystem (`tsup`/Vitest, `pyproject`/pytest, `cargo test`, `go test`) | Stateless | Build/pack check + typecheck + lint + unit/integration tests + minimal consumer import smoke test |

*Note: Always respect the user's explicitly requested stack over these defaults. For Windows environments, choose cross-platform scripts or PowerShell-compatible smoke commands.*

---

## Step 2 — Authoring the Plan & `ACCEPTANCE.md` (`DRAFT`)

After the user responds to the interview, produce both artifacts in English:

1. **Concise Implementation Plan** (architecture/file layout, ordered milestones, key risks/assumptions).
2. **`ACCEPTANCE.md` at the project root** (copied from [ACCEPTANCE.md template](../templates/ACCEPTANCE.md), `Status: DRAFT`):
   - Fill every header field (`Project`, `Mode`, `User Language`, `Stack`, `Last Updated`). Keep `Max Repair Rounds per Issue: 5` and `Max Repair Rounds per Session: 15`.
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
     - For Brownfield projects, include existing test/lint/build suites so regressions are caught.
   - Adapt **Layer 3 (`Human Check`)** without auto-checking any box:
     - Keep visual/UX items for Web/Mobile.
     - For Backend API / CLI / Automation Scripts, mark UI visual checks `N/A` and tailor the domain-specific item (e.g., CLI `--help` clarity, error message actionability, API schema readability).

---

## Step 3 — Dual-Track Ecosystem Discovery & Domain Attribute Breakdown (Optional Add-Ons)

After `Project Type`, `Project Stack`, and any `Domain / Theme` cues from the user's initial prompt are clear and `ACCEPTANCE.md` (`DRAFT`) is drafted, load [ecosystem-discovery.md](./ecosystem-discovery.md) and execute `Project Type + Stack → Domain Attribute Breakdown → Dual-Track Add-on Matrix` before sending the Beat 1 approval message:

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
- [ ] `Project Type + Stack → Domain Attribute Breakdown → Dual-Track Add-on Matrix` completed (5–8 attributes tagged; Compact Domain Attribute Summary shown above table; Track A strict max 4 + Track B top 2–3 `In Scope — Gap` attributes with traceability & `Niche / Low-Star` flags; Token Budget note included; zero fabrication and zero unauthorized installs).
- [ ] All Layer 3 checkboxes are unchecked (`[ ]`).
- [ ] `Status` is `DRAFT` (do NOT start writing production code yet).

Present a concise summary of the Plan, `ACCEPTANCE.md`, and the Dual-Track Project Dimension Matrix (if applicable) in the **user's language**, offer a 1-reply approval format (e.g., approve plan + install `#1, #2`, or approve plan and skip installs), then **STOP ONCE** and wait for explicit approval before entering Beat 2. Even if the opening prompt asks to *"complete and verify end-to-end before handing over"*, still stop once at this Beat 1 gate unless the user explicitly writes an opt-out phrase (e.g., `"auto-approve Beat 1"` / `"skip Beat 1 approval"`).
