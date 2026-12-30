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
3. Classify the project mode:
   - **`Greenfield`:** Empty directory or no application manifest yet.
   - **`Brownfield`:** Existing source code and manifests detected.
4. For **`Brownfield`** projects:
   - Record the existing stack, package manager, scripts, and test runner.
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
3. **Environment & Operational Constraints**
   - Target OS and runtime versions, local-only vs external services, no-paid-API rule, auth/no-auth for v1, offline requirements, and target language for UI/CLI copy.
4. **Explicit Exclusions (`Out of Scope`)**
   - Propose 2–4 concrete items intentionally excluded from v1 (e.g., production deployment, complex RBAC/OAuth, real payment processing, multi-tenant billing) to prevent scope creep.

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
   - Write `0. Scope & Constraints`, including `Baseline Status` for Brownfield repos.
   - Author **Layer 1 (`Given–When–Then`)**:
     - Cover every `MUST` flow with a crisp `AC-001`, `AC-002`, ... scenario.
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

## Step 3 — Dual-Track Ecosystem Discovery (Optional Add-Ons)

After `Project Type`, `Project Stack`, and any `Domain / Theme` cues from the user's initial prompt are clear and `ACCEPTANCE.md` (`DRAFT`) is drafted, load [ecosystem-discovery.md](./ecosystem-discovery.md) before sending the Beat 1 approval message:

1. **Derive Track A & Track B:** Select applicable pillars for **Track A** (`Project Type + Stack` → 6 core engineering dimensions, skipping `UI / UX & Accessibility` for non-UI projects) and extract **Track B** (`Domain / Theme / Niche Fit`) from the user's initial prompt and Beat 1 replies (`None` if no niche signal exists).
2. **Coverage Audit (`Covered` vs `Gap`):** Check workspace/machine tools and `verified-vibe-coding` itself first so already-covered areas are never duplicated.
3. **Dual-Track Search & Safety Filter:** Apply the strict 3-criteria bar to **Track A** (Reputable, High Adoption, Actively Maintained 6–12 months); allow low-star candidates on **Track B** ONLY with `Niche / Low-Star` labeling, declarative-first preference + `Manual Review Required` flag for executable scripts/hooks, and **Pre-Activation Content Inspection**. Zero fabrication: write `Unverified` if metrics cannot be confirmed, or `No verified niche skill found` with a general-skill + plan-guidelines fallback.
4. **Single-Message Matrix Output:** Place the 7-column **Project Quality Dimensions & Recommended Add-ons** table (max **1** per `Gap`, max **4 Track A** + max **2 Track B** new add-ons, top **2–3** marked `(Recommended)`) plus a brief **Token Budget** advisory (pick 2–4 core items) directly beneath the Plan + `ACCEPTANCE.md` summary so the user replies **once** — never add a separate turn.

### Pre-Approval Checklist

Before presenting Beat 1 output to the user, verify:
- [ ] Zero `<placeholder>` strings remain in `ACCEPTANCE.md`.
- [ ] Every `MUST` AC has an observable `Then`, an edge case, and a concrete `Linked Check`.
- [ ] Every row in Layer 2 has an exact command or `N/A` + reason.
- [ ] `Out of Scope` exclusions and Safety Guardrails are clearly recorded.
- [ ] Dual-Track Ecosystem Discovery checked (Track A strict core engineering max 4 + Track B initial-prompt domain/theme max 2 with `Niche / Low-Star` flags & safety rules; existing tools audited as `Covered`/`Gap`; Token Budget note included; zero fabrication and zero unauthorized installs).
- [ ] All Layer 3 checkboxes are unchecked (`[ ]`).
- [ ] `Status` is `DRAFT` (do NOT start writing production code yet).

Present a concise summary of the Plan, `ACCEPTANCE.md`, and the Dual-Track Project Dimension Matrix (if applicable) in the **user's language**, offer a 1-reply approval format (e.g., approve plan + install `#1, #2`, or approve plan and skip installs), then **STOP ONCE** and wait for explicit approval before entering Beat 2.
