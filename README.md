# Verified Vibe Coding (`v1.4.0`)

![Version](https://img.shields.io/badge/version-v1.4.0-2563eb)
[![Validate Skill](https://github.com/minhnh123/verified-vibe-coding-skill/actions/workflows/validate-skill.yml/badge.svg)](https://github.com/minhnh123/verified-vibe-coding-skill/actions/workflows/validate-skill.yml)
![Platform](https://img.shields.io/badge/platform-Antigravity%20%7C%20Agent%20Skills-7c3aed)
![Stack](https://img.shields.io/badge/stack-stack--agnostic-059669)
![Architecture](https://img.shields.io/badge/context-progressive%20disclosure-0f172a)
[![License: MIT](https://img.shields.io/badge/license-MIT-f59e0b)](./LICENSE)

A stack-agnostic, reusable **Antigravity Skill** that turns loose vibe coding into running, test-verified software in **two beats**: a single-turn kickoff interview (with auto-detected `Plain` vs. `Technical` phrasing and a **30-Second Plain Summary**) that locks a 3-layer `ACCEPTANCE.md` contract (`Verified` or `Quick Preview`, plus opt-in `UI Preview Checkpoint` and always-on scaled Discovery), followed by autonomous implementation, tiered verification (`Static → Logic → Runtime`), bounded self-repair, **Mode C Fast Iterate** for follow-up tweaks, and clean **Model-to-Future-Model** escalation via `impossible.md`.

---

## Why This Skill Exists

Unstructured AI coding loops often drift out of scope, skip tests, weaken assertions to force green builds, or burn tokens retrying the same broken guess. **Verified Vibe Coding** solves those failure modes without heavy multi-persona overhead:

- **One interview, one approval, then hands-off execution** — minimal friction for MVPs and multi-file features.
- **Evidence before claims** — every `PASS` requires fresh command output on the final code state (`IDENTIFY → RUN → READ → VERIFY → CLAIM`).
- **Hard failure boundaries** — stops cleanly with a structured handoff packet instead of looping endlessly or breaking passing code.
- **Token-lean by design** — uses Antigravity **Progressive Disclosure** with a concise **trigger-only YAML frontmatter** so idle context stays light and agents read the full workflow instead of taking description shortcuts.

---

## Core Capabilities

### 1. Two-Beat Lifecycle
- **Beat 1 — Kickoff, Contract & Single Approval:**
  1. Silently scans the workspace (`Greenfield` vs. `Brownfield`) to detect existing manifests, scripts, tests, and governance files (`AGENTS.md`, `CLAUDE.md`, `CONSTITUTION.md`). For Brownfield repos, builds a **4-line Brownfield Context Map** so edits match existing architecture and conventions.
  2. Runs **one compact interview** (auto-selecting `Plain` everyday phrasing for broad/non-technical prompts vs. `Technical` phrasing for Brownfield/detailed specs — never asking users to self-rate skill) covering Stack & Runtime, MVP Scope (`In Scope` — offering 2 crisp scope tiers when extremely broad), Environment Constraints, Explicit Exclusions (`Out of Scope`), and optional toggles (`Verification Profile`: `Verified` `(Recommended)` vs. `Quick Preview`; opt-in `UI Preview Checkpoint` for UI projects, **disabled by default**) — with `(Recommended)` defaults and a one-reply fast-forward option. When the initial prompt is broad or non-technical, it also folds in **3–5 plain-language Domain Engineering Upgrades** (quick `Default` / numbers / `Skip` selection; skipped if already specified) and binds every accepted upgrade directly into verifiable `AC-XXX` / `GATE-XX` requirements in `ACCEPTANCE.md`.
  3. Drafts a concise Implementation Plan, initializes **Disk-Backed Execution State** in `ACCEPTANCE.md` (`Status: DRAFT`), and runs a **Cross-Artifact Traceability Check** ensuring 100% alignment across Plan, `AC-XXX`, `GATE-XX`, and repo rules.
  4. **Scaled Ecosystem Discovery (Always-On in `Verified`, Global-First):** First audits **already-installed Global / Built-in skills & relevant slash commands** (zero install, read-only under `Orchestrator Precedence`), then proposes **1–3 core external quality skills** on broad prompts (declarative Markdown-only in `Plain` style) or full tailored Track A + `Step 1B` + Track B discovery on detailed/themed specs (skips only in `Quick Preview` unless requested).
  5. Opens with a visual-first **30-Second Plain Summary** (2-column `In v1` / `Not in v1` table, 3-step plain roadmap, recommended skills directly above a numbered bottom action menu `1 / 2 / 3`; hiding raw file trees/`AC-XXX`/`GATE-XX` jargon in `Plain` style) and **stops once** for explicit user approval before writing production code or installing add-ons.
- **Beat 2 — Autonomous Build, Verify & Bounded Repair:**
  1. Transitions `ACCEPTANCE.md` from `DRAFT` → `APPROVED` → `IN_PROGRESS` and records the baseline Git checkpoint when `.git` is present.
  2. Installs approved workspace-scoped add-on skills (after safety inspection), implements vertically under **Executor Deviation Rules** (Rules 1–3 inline; **Rule 4 architectural deviations pause for approval**), and pairs every `MUST` scenario with automated tests. When **`UI Preview Checkpoint`** is opted in (UI projects only), pauses once after Milestone 1's runnable UI shell + temporary mock data renders cleanly with real visual proof (live browser view, headless Edge/Chrome PNG screenshot fallback, or auto-opened local browser window + 3 numbered feedback choices), then strips 100% of preview mocks before `Verified` sign-off.
  3. Persists active milestone, clean Git checkpoint, and round counters directly in `ACCEPTANCE.md` (**Disk-Backed State**) so Beat 2 survives context compaction or interruption.
  4. Runs Layer 2 gates strictly in order: **`Static → Logic → Runtime`** (**Browser-First `GATE-07`** for Web UIs asserting 0 `console.error`/`pageerror`), enforces an **Anti-Rationalization Table**, and runs the **Vibe Security Baseline** audit before sign-off. Under approved **`Quick Preview`** profile, runs `GATE-01`..`03` + Browser-First `GATE-07` + Secrets Hygiene only and finishes as **`PREVIEW_READY`** (never `PASSED`, upgradeable to `Verified` in one reply).
  5. Self-repairs with distinct root-cause hypotheses under dual hard caps (**5 rounds/issue**, **15 rounds/session**) with clean Git-assisted rollback on failed experiments.
  6. Runs a **Fresh-Context Independent Two-Stage Verifier** (read-only subagent: **Stage 1** Spec Compliance, Anti-Cheat & preview mock cleanup → **Stage 2** Code Quality & Vibe Security Baseline; honest `Self-Audit` fallback when subagents are unavailable) before marking `PASSED` (skipped in `Quick Preview`).
  7. Finishes with an evidence-backed **`PASSED`** report (including `Verification Mode`, a step-by-step product usage guide, unchecked Layer 3 `Human Check` items, and numbered follow-up proposals — explicitly surfacing deferred `Out of Scope` v2 items alongside unapproved Beat 1 items or fresh next-stage directions), a **`PREVIEW_READY`** report (`Quick Preview` with skipped checks, usage steps & upgrade/next-step choices), or halts cleanly with a **`BLOCKED`** report pointing to `impossible.md`.
- **Mode C — Fast Iterate (Follow-Up Changes):** On repos with a completed `ACCEPTANCE.md` (`PASSED` or `PREVIEW_READY`), skips Beat 1 interview and Discovery, updates delta `AC-XXX` rows, pauses only on Rule 4 or Guardrails, re-verifies affected tiers freshly, and handles 1-reply upgrades from `PREVIEW_READY` to `Verified`.

### 2. Three-Layer Verification Contract (`ACCEPTANCE.md`)
- **Layer 1 — Behavioral Scenarios (`Given–When–Then`):** Observable user flows (`AC-001`, `AC-002`, ...) with `MUST`/`SHOULD` priority, edge cases, and linked checks.
- **Layer 2 — Automated Verification Gates (`GATE-01`..`GATE-07`):** Stack-adapted commands run in tier order (`Static`: install/build/typecheck/lint → `Logic`: unit/integration/E2E → `Runtime`: self-contained smoke test). Unused gates require explicit `N/A` rationale.
- **Layer 3 — Human Check (Subjective Review):** Visual polish, UX feel, copy tone, and domain nuances. The agent **never auto-checks** Layer 3 items; they stay reserved for human review.

### 3. Dual-Track Ecosystem Discovery (Global-First & Always-On in `Verified`)
First audits already-installed **Global / Built-in skills & relevant slash commands** (zero install, leveraged on-demand in Beat 2 under `Orchestrator Precedence`), then runs on every `Verified` project (skips only in `Quick Preview` unless explicitly requested), scaling from **1–3 core quality skills** on broad prompts to full tailored Track A + B matching on detailed specs/themes (`Plain` style shows compact declarative-only bullets above the bottom action menu; `Technical` style shows the 7-column matrix) — no extra interview turn:
- **Track A — Core Engineering (`Project Type` + `Project Stack`):** Evaluates 6 pillars (`UI / UX & Accessibility`, `Security`, `Performance & Optimization`, `Code Quality & Architecture`, `Workflow & Testing`, `Token & Context Efficiency`), audits existing tools as `Covered` vs. `Gap` (including `verified-vibe-coding` itself), and proposes only **Reputable**, **High-Adoption**, **Actively Maintained** (6–12 months) candidates — **max 4 new**.
- **Track B — Domain / Theme / Niche Fit (Initial Prompt + Domain Attribute Breakdown):** Decomposes the project category into **5–8 core domain attributes** (`Step 1B`: tagged `In Scope — Gap`, `In Scope — Covered`, or `Out of Scope (v1)`), shows a **Compact Domain Attribute Summary** above the matrix with direct attribute-to-add-on traceability, and targets only the top **2–3 highest-leverage `In Scope — Gap` attributes** alongside initial-prompt themes. Permits low-star skills only with **3 mandatory guardrails**:
  1. Explicit `Niche / Low-Star` label with real star count and update date.
  2. Declarative-first preference; executable scripts/hooks require the **`Manual Review Required`** flag and are never auto-run.
  3. **Pre-Activation Content Inspection** for prompt injection, secret access, data exfiltration, or `ACCEPTANCE.md` bypasses.
- **Zero Fabrication & Token Budget Guardrail:** Unverifiable metrics are marked `Unverified` (never invented). Capped at **1 candidate per `Gap`** (max 4 Track A + max 2–3 Track B), advising users to install only **2–4 essentials** under strict **Orchestrator Precedence**.

### 4. Tiered Verification, Anti-Cheat & Bounded Repair
- **Zero Cross-Tier Overlap:** Fix all `Static` failures before debugging `Logic`; fix all `Logic` failures before debugging `Runtime`.
- **Dual Repair Caps:** Max **5 distinct-hypothesis rounds per stuck `AC-XXX`/`GATE-XX`**, and max **15 total repair rounds per session**.
- **Early Circuit Breakers:** Stop immediately at Round 0–1 for `EXTERNAL_BLOCKER`, `SPEC_CONFLICT`, or `GUARDRAIL_HIT` instead of burning tokens.
- **Non-Negotiable Anti-Cheat Rules:** No deleting/skipping/commenting out tests, no `.only`/`xfail`, no weakening lint/type configs, no hardcoded stubs or unwired `TODO` handlers, and mandatory rollback proof if an experiment breaks passing gates.

### 5. Safe Escalation & Model-to-Future-Model Handoff (`impossible.md` + Mode B)
When execution stops safely, every `IMP-XXX` entry is routed to an explicit `Owner`:
- **`FUTURE_MODEL` (`MAX_ROUNDS_REACHED`, `SESSION_CAP_REACHED`):** Preserves a `Future-Model Handoff Snapshot`, `Do-Not-Repeat Dead Ends`, exact failing output, and a brief for a stronger/newer model.
- **`HUMAN` (`EXTERNAL_BLOCKER`, `SPEC_CONFLICT`, `GUARDRAIL_HIT`):** Lists concrete Option A / Option B unblocking steps and the exact re-verification command.

Hand an existing `impossible.md` back to a newer model to trigger **Mode B — Resume & Solve**: it skips the Beat 1 interview, reproduces the failure, avoids prior dead ends, uses a fresh `5/15` budget, and either resolves the blocker (`RESOLVED`) or **appends** a new `Model Attempt Block` without overwriting earlier history.

### 6. Language Policy & Non-Activation Rules
- **Internal artifacts in English** (`SKILL.md`, references, `ACCEPTANCE.md`, `impossible.md`, code, tests) for accuracy and token efficiency.
- **User communication in the user's language** (defaulting to **Vietnamese** unless the user writes in another language).
- **Intentionally skipped** for trivial tasks: typo fixes, 1–2 line edits, minor formatting tweaks, quick Q&A, and read-only reviews.

---

## Evaluations & CI Quality Gate

Unlike prompt-only skill packs, `verified-vibe-coding` ships with a **two-tier evaluation suite** in [evals/](./evals/README.md) enforced automatically by GitHub Actions:

- **Static CI Validator (`python evals/validate_skill.py`):** Stdlib-only Python check enforcing trigger-only frontmatter budget, Progressive Disclosure completeness, zero broken relative links, zero duplicate headings, cross-file invariant sync (`5/15`, `Rule 4`, `Vibe Security Baseline`, `Live Execution State`, `Independent` Verifier, `auto-approve Beat 1`), and eval scenario schemas.
- **8 Reproducible Behavioral Scenarios (`evals/scenarios/`):** Isolated sandbox tests covering non-activation, Brownfield `AGENTS.md` + Beat 1 Gate, broad-prompt Domain Upgrades + scaled Dual-Track Discovery, Rule 4 architectural checkpoints, Browser-First `GATE-07` + security + Independent Verifier, cross-session resume + anti-rationalization, auto `Plain` style + opt-in `UI Preview Checkpoint` + `Quick Preview` → `Verified` + `Mode C` Fast Iterate, and `v1.4.0` safety rules (untrusted Mode C commands, Step 0 no-exec, dirty-WIP rollback & contract archiving).

---

## Repository Structure

```text
.
├── README.md
├── LICENSE                                                 # MIT License
├── .github/
│   └── workflows/
│       └── validate-skill.yml                              # CI gate running evals/validate_skill.py
├── evals/
│   ├── README.md                                           # Two-tier eval architecture & baseline scorecard
│   ├── validate_skill.py                                   # Stdlib-only static & invariant validator
│   └── scenarios/
│       ├── 01-non-activation-typo.md
│       ├── 02-brownfield-governance-and-beat1-gate.md
│       ├── 03-broad-prompt-upgrades-and-discovery.md
│       ├── 04-rule4-architectural-deviation-and-escalation.md
│       ├── 05-browser-first-security-and-verifier.md
│       ├── 06-disk-state-resume-rollback-and-anti-rationalization.md
│       ├── 07-vibe-plain-ui-preview-and-fast-iterate.md
│       └── 08-v140-untrusted-commands-and-dirty-rollback.md
├── assets/
│   └── showcase/
│       ├── hyperdrive-drift-title-screen.png               # Hyperdrive Drift — 3D synthwave title & launch screen
│       ├── hyperdrive-drift-gameplay-hud.png               # Hyperdrive Drift — 3D canyon gameplay & cockpit HUD
│       ├── kazeanime-editorial-hero.png                    # KazeAnime — editorial hero spotlight
│       └── kazeanime-search-catalog.png                    # KazeAnime — searchable 28-title catalog
└── .agents/
    └── skills/
        └── verified-vibe-coding/
            ├── SKILL.md                                    # Core entrypoint & Progressive Disclosure map
            ├── references/
            │   ├── kickoff-interview.md                    # Beat 1: repo scan, 1-turn interview, defaults, DRAFT checklist
            │   ├── stack-gates-catalog.md                  # Layer 2 command catalog (Web, API, CLI, Script, Mobile)
            │   ├── ecosystem-discovery.md                  # Beat 1: Dual-Track discovery, safety inspection, Orchestrator Precedence
            │   ├── autonomous-loop-protocol.md             # Beat 2 & Mode B: tiered loop, 5/15 caps, circuit breakers, reports
            │   └── independent-verifier.md                 # Beat 2 sign-off: fresh-context Two-Stage Verifier & fallback
            └── templates/
                ├── ACCEPTANCE.md                           # 3-layer verification contract template
                └── impossible.md                           # Escalation & Model-to-Future-Model handoff template
```

### Progressive Disclosure Map

| File | Loaded When | Purpose |
| --- | --- | --- |
| [SKILL.md](./.agents/skills/verified-vibe-coding/SKILL.md) | On skill activation | Trigger-only frontmatter, two-beat state machine, Rule 4 guardrail, language policy |
| [kickoff-interview.md](./.agents/skills/verified-vibe-coding/references/kickoff-interview.md) | Beat 1 | Silent scan + Brownfield Context Map, governance files (`AGENTS.md`/`CONSTITUTION.md`), single-turn interview, optional Domain Engineering Upgrades, traceability checklist |
| [stack-gates-catalog.md](./.agents/skills/verified-vibe-coding/references/stack-gates-catalog.md) | Beat 1 (and Beat 2 if adapting) | Stack-agnostic `GATE-01`..`GATE-07` commands and Browser-First Web / smoke-test rules |
| [ACCEPTANCE.md template](./.agents/skills/verified-vibe-coding/templates/ACCEPTANCE.md) | Beat 1 | Copied to project root as the live verification contract with Disk-Backed Execution State |
| [ecosystem-discovery.md](./.agents/skills/verified-vibe-coding/references/ecosystem-discovery.md) | Beat 1 (after stack confirmed) | Dual-Track matrix + Domain Attribute Breakdown (Track A max 4 + Track B max 2–3), safety & precedence |
| [autonomous-loop-protocol.md](./.agents/skills/verified-vibe-coding/references/autonomous-loop-protocol.md) | Beat 2 & Resume Mode | Disk-backed state, Git checkpoints, Deviation Rules 1–4, tiered loop, 5/15 caps, Anti-Rationalization table, Vibe Security Baseline, Mode B resume, reports |
| [independent-verifier.md](./.agents/skills/verified-vibe-coding/references/independent-verifier.md) | Beat 2 (Final Sign-Off) | Fresh-context read-only Two-Stage Verifier (Stage 1 Spec & Anti-Cheat → Stage 2 Quality & Security), prompt template, and single-agent fallback |
| [impossible.md template](./.agents/skills/verified-vibe-coding/templates/impossible.md) | Beat 2 (on trigger) & Resume Mode | Structured blocker log with `Owner` routing and handoff snapshot |

---

## Installation

Clone this repository first:

```bash
git clone https://github.com/minhnh123/verified-vibe-coding-skill.git
```

### Antigravity Installation

Choose one of three installation methods:

#### Option 1 — Global Registration via `skills.json` (Recommended, Zero Duplication)
Updates pulled into the cloned repository automatically apply to every project.

Create or edit `~/.gemini/config/skills.json` (Windows: `%USERPROFILE%\.gemini\config\skills.json`):

```json
{
  "entries": [
    {
      "path": "C:/path/to/your-repo/.agents/skills"
    }
  ]
}
```

*(On macOS/Linux, use an absolute path such as `"/home/you/skills/verified-vibe-coding-repo/.agents/skills"`. Use forward slashes `/` in JSON on Windows.)*

#### Option 2 — Global Copy (Machine-Wide Auto-Discovery)
Copy the skill folder directly into `~/.gemini/config/skills/`:

**macOS / Linux:**
```bash
mkdir -p ~/.gemini/config/skills
cp -r .agents/skills/verified-vibe-coding ~/.gemini/config/skills/verified-vibe-coding
```

**Windows (PowerShell):**
```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null
Copy-Item -Recurse -Force ".\.agents\skills\verified-vibe-coding" "$env:USERPROFILE\.gemini\config\skills\verified-vibe-coding"
```

#### Option 3 — Per-Project / Team Sharing via VCS
Copy `.agents/skills/verified-vibe-coding` into `<your-project>/.agents/skills/verified-vibe-coding` and commit it. Antigravity auto-discovers workspace skills for everyone who clones the project.

### Cross-Agent Quick Install (Claude Code, Cursor, Codex, Open Agent Skills)
Because the skill follows the open `SKILL.md` layout, the core Markdown workflow works across other coding agents (Antigravity Marketplace plugin discovery is optional):

```bash
npx skills add minhnh123/verified-vibe-coding-skill
```

Or copy `.agents/skills/verified-vibe-coding` manually into your target agent's skills directory (for example `.claude/skills/`, `.cursor/skills/`, or `.codex/skills/`).

---

## Quick Start

### Starting a New Project or Feature (2 Beats)
1. Prompt Antigravity with your idea (e.g., *"Build a FastAPI task manager API with SQLite and pytest"* or *"Build a retro anime-themed Pomodoro web app with React"*).
2. **Beat 1:** Answer the single-turn kickoff interview (or accept all `(Recommended)` defaults). Review the generated Plan, `ACCEPTANCE.md` (`DRAFT`), and optional Dual-Track Ecosystem Discovery table.
3. Reply **once** to launch Beat 2:
   - `"Approve plan + install #1, #2"` — or `"Approve plan, skip optional installs"`.
4. **Beat 2:** Let the agent build, test, verify (`Static → Logic → Runtime`), and self-repair (up to `5` rounds/issue, `15` rounds/session). Review the final evidence report and check off Layer 3 (`Human Check`) yourself.

### Resuming `OPEN` Blockers (Mode B)
When a previous model stopped and wrote `impossible.md`:

> *"Resume and solve all `OPEN` blockers with `Owner: FUTURE_MODEL` in `impossible.md`, then re-run full verification from `ACCEPTANCE.md`."*

The agent skips Beat 1, reproduces the issue, avoids recorded dead ends, applies a fresh `5/15` budget, and updates both `impossible.md` and `ACCEPTANCE.md`.

---

## Showcase — From One-Line Prompt to Verified App

Real projects built end-to-end with `verified-vibe-coding` starting from a single short prompt — from Beat 1 interview and `ACCEPTANCE.md` contract lock to autonomous implementation and verified runtime output.

### 1. Hyperdrive Drift (3D Synthwave Game) — Domain Engineering Upgrades + 3D Game Attribute Breakdown

> "Use `verified-vibe-coding` to build **Hyperdrive Drift**, a 3D browser game with Three.js where you pilot a starship at high speed through a neon synthwave canyon, dodging obstacles and collecting boost energy rings — featuring crisp Outrun/Synthwave aesthetics (endless glowing grid track, striped retro sunset, glowing wireframe mountains), dynamic ship banking with thruster trails and FOV speed-line boost, shield & near-miss combo multiplier, minimalist cockpit HUD, and Web Audio API synth/engine audio."

**What the Skill Produced:**
- Applied **Domain Engineering Upgrades** and a 3D WebGL/Three.js **Domain Attribute Breakdown** in Beat 1, binding canyon visuals, physics/controls, shield/combo mechanics, and Web Audio synthesis into verifiable `AC-XXX` / `GATE-XX` requirements in `ACCEPTANCE.md` before autonomous implementation and tiered verification.
- Built an interactive **Outrun/Synthwave 3D title screen and canyon runner** in Three.js featuring glowing magenta wireframe mountains, an endless neon grid track with bright side rails, a striped retro horizon sunset under a starry sky, and a shielded 3D starship trailing dual cyan thruster pulses.
- Delivered a **minimalist translucent cockpit HUD** and launch flow displaying live `SCORE`, `BEST` high score (`18,232`) and distance (`145 M`), `COMBO` multiplier (`x1`), `360 KM/H` speedometer bar, `SHIELD ONLINE` status, `CHARGE` meter, keyboard control hints (`A`/`D` or `←`/`→`, `SPACE`, `P`, `M`), and quick `SFX ON` / `PAUSE` toggles.

![Hyperdrive Drift title screen overlaid on a 3D neon synthwave canyon with wireframe mountains, glowing grid track, SECTOR 1984 kicker, high score 18,232 badge, cyan-yellow LAUNCH button, and keyboard control hints](./assets/showcase/hyperdrive-drift-title-screen.png)
*Title & Launch Overlay (`SECTOR 1984 // ENDLESS RUN`): live 3D neon canyon backdrop with glowing wireframe peaks, persisted `HIGH SCORE 18,232` readout, `LAUNCH` CTA, and steering/hyperdrive/pause/audio key hints.*

![Hyperdrive Drift active 3D gameplay showing a shielded starship with dual cyan thruster trails racing down a glowing neon grid track between magenta wireframe canyon walls toward a striped retro sunset, framed by a minimalist cockpit HUD](./assets/showcase/hyperdrive-drift-gameplay-hud.png)
*High-Speed Canyon Run & Cockpit HUD: Three.js Outrun scene with striped retro sunset, neon wireframe canyon, shielded starship with dual thruster trails, and HUD panels for `SCORE`, `BEST / M`, `COMBO x1`, `360 KM/H` speed, `SHIELD ONLINE`, `CHARGE`, `SFX ON`, and `PAUSE`.*

### 2. KazeAnime — Dual-Track Track B Niche Theme (Japanese Editorial UI) + Multi-Language Delivery

> "Use verified-vibe-coding to build a Japanese editorial-style anime discovery web app."

**What the Skill Produced:**
- Ran **Dual-Track Ecosystem Discovery** combining **Track A** core web/UI quality standards with **Track B** Japanese editorial niche aesthetic cues and a content-site **Domain Attribute Breakdown**.
- Kept internal engineering artifacts (`ACCEPTANCE.md`, code, tests) in **English** while rendering natural **Vietnamese** UI copy tailored to the user's language policy.
- Delivered an editorial hero spotlight with a `Washi` light/dark theme switcher, watchlist actions, quick-switch featured pills, and an interactive 28-title searchable catalog with multi-facet filtering and bespoke minimalist poster cards.

![KazeAnime editorial hero view featuring Japanese geometric pattern backdrop, vertical kanji accent, custom lantern artwork card, watchlist CTA, quick-switch pills, and Washi theme toggle](./assets/showcase/kazeanime-editorial-hero.png)
*Editorial Hero Spotlight: Japanese geometric backdrop, vertical kanji accent, custom minimalist lantern artwork card with hanko seal, watchlist CTA, quick-switch featured titles, and `Washi` theme toggle.*

![KazeAnime interactive search and catalog view displaying 28 anime entries with keyword search, genre, season, status, sort filters, and bespoke Japanese minimalist poster cards](./assets/showcase/kazeanime-search-catalog.png)
*Interactive Discovery Catalog: live filtering across `28 / 28` titles by keyword, genre, season, status, and sort order with custom minimalist poster cards, rating badges, and favorite toggles.*

---

## Authority & Safety Guardrails

| Autonomous After Beat 1 Approval | Explicit User Approval Required |
| --- | --- |
| Create/edit source, test, config, and doc files in workspace | Bulk file or directory deletion |
| Install project-local dependencies/packages | Modifying global OS, shell, or machine-level configs (`~/.gemini/config/`) |
| Run local build, typecheck, lint, test, and smoke checks | Accessing real secrets, credentials, or production data |
| Inspect approved workspace-scoped add-on skills | Paid external API calls or billable cloud resources |
| Revert broken experimental edits during repair rounds | Real deployment, package publishing, or pushing to prod branches |
| — | Downloading/installing any third-party Skill, Plugin, or MCP server |
| — | Architectural deviations from approved plan (Rule 4: swapping DB, framework, or public contracts) |

---

## Compatibility & Release Notes

- **Compatibility:** Built for **Google Antigravity** (`SKILL.md` + Progressive Disclosure) and aligned with the open **Agent Skills** layout (`agentskills.io`).
- **Recommended Model Tier:** Use a modern mid-tier (`flash`-class) or stronger (`pro`-class) coding model. Ultra-light models (e.g., `flash-lite`) may skip reading `SKILL.md` or ignore workspace/gate rules entirely.
- **Supported Project Types:** Web Apps, Mobile Apps, Backend APIs, CLI Tools, Automation/Data Scripts, and Libraries/SDKs.
- **Release `v1.4.0`:**
  - **Safer rollback:** Beat 2 snapshots with `git stash create` and reverts per file from that SHA, so pre-existing uncommitted user edits are never discarded.
  - **Untrusted commands guardrail:** commands read from existing `ACCEPTANCE.md` / `impossible.md` (Mode B/C, Brownfield) need one approval before first run when risky; Step 0 no longer executes unfamiliar repo scripts; an opt-out phrase must be typed by the user in chat.
  - **No silent overwrite:** an existing `ACCEPTANCE.md` is resumed or renamed, and `impossible.md` history is appended, never rewritten.
  - **Verifier fixes:** untracked files are handed to the verifier; new `Self-Audit (below threshold)` mode; `Quick Preview` `GATE-07` is Browser-First only for Web UIs.
  - **Validator hardening:** exact `5/15` cap patterns, links without `./` are checked, validator self-tests run in CI; removed the stale root `ACCEPTANCE.md` / `impossible.md` templates (use `templates/`).
  - **Tier 2 verification (`01`–`08`):** added Scenario `08` covering `v1.4.0` safety rules, fixed `Plain`-mode `Step 1B` Domain Attributes summary for Detailed Dual-Track Discovery (`ecosystem-discovery.md`), and re-verified all 8 behavioral scenarios in isolated sandboxes on Antigravity.
- **Release `v1.3.0`:**
  - **Adaptive Communication & 30-Second Plain Summary:** Beat 1 auto-detects `Plain` (everyday phrasing for vague/non-technical prompts) vs. `Technical` (Brownfield/detailed specs) without asking users to self-rate skill, and opens approval messages with a concise 30-second plain summary (what you will see & do, what is NOT in v1, run settings).
  - **Opt-In / Theme-Triggered Ecosystem Discovery:** *(Superseded in `v1.4.0`: Discovery is always-on in `Verified`.)* Beat 1 skips Dual-Track Discovery by default (showing a 1-line opt-in hint) unless the user requests add-ons or the prompt specifies a distinct aesthetic theme/niche domain; `Plain` style renders compact top-3 bullets with all safety flags preserved.
  - **Opt-In `UI Preview Checkpoint` (UI Projects Only):** Disabled by default; when explicitly chosen in Beat 1, Milestone 1 renders a runnable UI shell with temporary preview mock data in the browser and pauses once for visual/flow feedback — with Stage 1 Verifier ensuring 100% mock cleanup before `Verified` `PASSED`.
  - **`Quick Preview` Profile (`PREVIEW_READY`) & `Mode C — Fast Iterate`:** Adds an optional fast prototype profile (`GATE-01`..`03`, Browser-First `GATE-07`, Secrets Hygiene; never reports `PASSED`; 1-reply upgrade to `Verified`) and a delta iteration mode for follow-up tweaks on completed `ACCEPTANCE.md` contracts.
  - **Eval & Validator Expansion:** Added 3 new cross-file invariants in `evals/validate_skill.py`, updated Scenario `03` for opt-in Discovery, and added Scenario `07` (`07-vibe-plain-ui-preview-and-fast-iterate.md`).
- **Release `v1.2.0`:**
  - **Fresh-Context Independent Two-Stage Verifier:** Added [independent-verifier.md](./.agents/skills/verified-vibe-coding/references/independent-verifier.md) loaded only at Final Sign-Off — spawns a read-only subagent with only `ACCEPTANCE.md`, changed files/diff, and fresh Layer 2 summary (**Stage 1** Spec Compliance & Anti-Cheat → **Stage 2** Code Quality & Vibe Security Baseline; max 2 passes inside `5/15` caps; explicit `Verification Mode` with honest `Self-Audit` fallback when subagents are unavailable).
  - **Two-Tier Evaluation Suite (`evals/`):** Added stdlib-only [validate_skill.py](./evals/validate_skill.py) (6 structural & cross-file invariant checks) and 6 reproducible cross-agent behavioral scenarios in [evals/scenarios/](./evals/README.md).
  - **GitHub Actions CI Gate:** Added `.github/workflows/validate-skill.yml` running `python evals/validate_skill.py` on every push to `main` and pull request, plus CI status badge.
- **Release `v1.1.1`:**
  - Enforced **Default-Strict Beat 1 Approval Gate** across `SKILL.md`, `kickoff-interview.md`, and `autonomous-loop-protocol.md` (Anti-Rationalization Table): one-shot prompts asking to "build and verify end-to-end" still stop once for Beat 1 approval unless the user provides an explicit opt-out (e.g., `"auto-approve Beat 1"` / `"skip Beat 1 approval"`) or is in Resume Mode.
- **Release `v1.1.0`:**
  - **Trigger-Only Frontmatter & Bugfix:** Shortened `SKILL.md` YAML `description` to prevent the Description Shortcut Trap and reduce idle token cost; removed duplicate `Step 1B` section in `ecosystem-discovery.md`.
  - **Brownfield Context Map & Governance Awareness:** `Step 0` now detects `AGENTS.md`, `CLAUDE.md`, and `CONSTITUTION.md`, captures a 4-line Brownfield Context Map in `ACCEPTANCE.md`, and verifies alignment via a **Cross-Artifact Traceability Check** before Beat 1 approval.
  - **Disk-Backed State & Git Checkpoint Rollback:** Persists active milestone, clean Git checkpoint, and `5/15` round counters directly inside `ACCEPTANCE.md` (`## Live Execution State`) so Beat 2 survives context compaction/interruption and reverts failed experiments cleanly.
  - **Executor Deviation Rules (Rules 1–4) & Anti-Rationalization Table:** Allows inline bug/hygiene/minor blocking fixes while forcing an explicit pause/escalation on **Rule 4 architectural deviations** (swapping DB, framework, or public contracts), backed by a 6-row Anti-Rationalization table.
  - **Browser-First `GATE-07` & Vibe Security Baseline:** Prioritizes headless browser verification for Web UIs (HTTP 200, 0 `console.error`/`pageerror`, primary DOM flow; documented HTTP fallback) and adds a 5-check **Vibe Security Baseline** audit before sign-off.
  - **Cross-Agent Docs & Acknowledgements:** Added `npx skills add` cross-agent installation notes and an **Inspirations & Acknowledgements** section.
- **Release `v1.0.2`:**
  - Added **Domain Engineering Upgrades** (optional jargon-to-feature suggestions) in Beat 1: when a prompt is broad or non-technical, proactively suggests 3–5 plain-language engineering patterns (`Recommended (v1)` / `Optional (v2)`) with a quick `Default` / numbers / `Skip` reply shortcut, skipped automatically for detailed specs.
  - Enforced mandatory contract binding so every accepted upgrade becomes concrete `AC-XXX` / `GATE-XX` checks in `ACCEPTANCE.md` and feeds into `Domain Attribute Breakdown`.
- **Release `v1.0.1`:**
  - Added **Domain Attribute Breakdown** (`Step 1B`) to Dual-Track Ecosystem Discovery: decomposes project categories into 5–8 domain attributes tagged `In Scope — Gap`, `In Scope — Covered`, or `Out of Scope (v1)`.
  - Added **Compact Domain Attribute Summary** above the recommendation matrix and explicit **Attribute-to-Add-on Traceability** on every Track B row (targeting the top 2–3 highest-leverage gaps while keeping total recommended installs concise at 2–4).
- **Release `v1.0.0`:**
  - Two-beat workflow with single-turn kickoff interview and non-activation rules.
  - 3-layer `ACCEPTANCE.md` verification contract (`Given–When–Then`, `Static → Logic → Runtime`, `Human Check`).
  - Dual-Track Ecosystem Discovery (Track A strict engineering max 4 + Track B initial-prompt niche/theme max 2 with safety flags and pre-activation inspection).
  - Dual-cap bounded repair (`5` rounds/issue, `15` rounds/session), anti-cheat & goal-backward audits, `impossible.md` `Owner` routing, and **Mode B** Model-to-Future-Model Handoff.

## Inspirations & Acknowledgements

`verified-vibe-coding` synthesizes and adapts practical patterns pioneered by the open-source AI engineering community into a lightweight, two-beat Antigravity workflow:

- **`obra/superpowers`** — root-cause-first debugging, fresh evidence-before-claims discipline, anti-rationalization enforcement, two-stage review (`Spec Compliance → Code Quality`), and trigger-only skill metadata.
- **`gsd-build/get-shit-done` (GSD)** — goal-backward wiring audits, Brownfield codebase mapping, disk-backed state tracking, and executor deviation rules (especially Rule 4 architectural checkpoints).
- **`github/spec-kit`** — constitution/governance file awareness and cross-artifact traceability checks.
- **`HermeticOrmus/vibe-proof-skills` & `raroque/vibe-security-skill`** — practical baseline security hygiene checks for AI-generated full-stack apps.
- **Community `ACCEPTANCE.md` / `IMPOSSIBLE.md` pattern** — formal acceptance contracts and persistent failure logs for future-model handoff.

## License

Released under the [MIT License](./LICENSE).
