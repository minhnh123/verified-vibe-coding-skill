# Verified Vibe Coding (`v1.0.2`)

![Version](https://img.shields.io/badge/version-v1.0.2-2563eb)
![Platform](https://img.shields.io/badge/platform-Antigravity%20%7C%20Agent%20Skills-7c3aed)
![Stack](https://img.shields.io/badge/stack-stack--agnostic-059669)
![Architecture](https://img.shields.io/badge/context-progressive%20disclosure-0f172a)
[![License: MIT](https://img.shields.io/badge/license-MIT-f59e0b)](./LICENSE)

A stack-agnostic, reusable **Antigravity Skill** that turns loose vibe coding into running, test-verified software in **two beats**: a single-turn kickoff interview that locks a 3-layer `ACCEPTANCE.md` contract (plus optional Dual-Track Skill/Plugin suggestions), followed by autonomous implementation, tiered verification (`Static → Logic → Runtime`), bounded self-repair, and clean **Model-to-Future-Model** escalation via `impossible.md`.

---

## Why This Skill Exists

Unstructured AI coding loops often drift out of scope, skip tests, weaken assertions to force green builds, or burn tokens retrying the same broken guess. **Verified Vibe Coding** solves those failure modes without heavy multi-persona overhead:

- **One interview, one approval, then hands-off execution** — minimal friction for MVPs and multi-file features.
- **Evidence before claims** — every `PASS` requires fresh command output on the final code state (`IDENTIFY → RUN → READ → VERIFY → CLAIM`).
- **Hard failure boundaries** — stops cleanly with a structured handoff packet instead of looping endlessly or breaking passing code.
- **Token-lean by design** — uses Antigravity **Progressive Disclosure** so only lightweight YAML metadata is loaded at startup; references and templates load strictly on demand.

---

## Core Capabilities

### 1. Two-Beat Lifecycle
- **Beat 1 — Kickoff, Contract & Single Approval:**
  1. Silently scans the workspace (`Greenfield` vs. `Brownfield`) to detect existing manifests, scripts, and tests without asking redundant questions.
  2. Runs **one compact interview** covering Stack & Runtime, MVP Scope (`In Scope`), Environment Constraints, and Explicit Exclusions (`Out of Scope`) — with `(Recommended)` defaults and a one-reply fast-forward option. When the initial prompt is broad or non-technical, it also folds in **3–5 plain-language Domain Engineering Upgrades** (quick `Default` / numbers / `Skip` selection; skipped if already specified) and binds every accepted upgrade directly into verifiable `AC-XXX` / `GATE-XX` requirements in `ACCEPTANCE.md`.
  3. Drafts a concise Implementation Plan and fills `ACCEPTANCE.md` (`Status: DRAFT`) with zero placeholders.
  4. Runs **Dual-Track Ecosystem Discovery** and appends a compact recommendation matrix directly beneath the Plan.
  5. **Stops once** for explicit user approval before writing production code or installing add-ons.
- **Beat 2 — Autonomous Build, Verify & Bounded Repair:**
  1. Transitions `ACCEPTANCE.md` from `DRAFT` → `APPROVED` → `IN_PROGRESS`.
  2. Installs approved workspace-scoped add-on skills (after safety inspection), implements vertically, and pairs every `MUST` scenario with automated tests.
  3. Runs Layer 2 gates strictly in order: **`Static → Logic → Runtime`**.
  4. Self-repairs with distinct root-cause hypotheses under dual hard caps (**5 rounds/issue**, **15 rounds/session**).
  5. Finishes with an evidence-backed **`PASSED`** report (plus unchecked Layer 3 `Human Check` items) or halts cleanly with a **`BLOCKED`** report pointing to `impossible.md`.

### 2. Three-Layer Verification Contract (`ACCEPTANCE.md`)
- **Layer 1 — Behavioral Scenarios (`Given–When–Then`):** Observable user flows (`AC-001`, `AC-002`, ...) with `MUST`/`SHOULD` priority, edge cases, and linked checks.
- **Layer 2 — Automated Verification Gates (`GATE-01`..`GATE-07`):** Stack-adapted commands run in tier order (`Static`: install/build/typecheck/lint → `Logic`: unit/integration/E2E → `Runtime`: self-contained smoke test). Unused gates require explicit `N/A` rationale.
- **Layer 3 — Human Check (Subjective Review):** Visual polish, UX feel, copy tone, and domain nuances. The agent **never auto-checks** Layer 3 items; they stay reserved for human review.

### 3. Dual-Track Ecosystem Discovery (Built Into Beat 1)
Automatically surfaces high-value add-ons inside the same Beat 1 approval message — no extra interview turn:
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

## Repository Structure

```text
.
├── README.md
├── LICENSE                                                 # MIT License
├── ACCEPTANCE.md                                           # Original reference template
├── impossible.md                                           # Original reference template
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
            │   └── autonomous-loop-protocol.md             # Beat 2 & Mode B: tiered loop, 5/15 caps, circuit breakers, reports
            └── templates/
                ├── ACCEPTANCE.md                           # 3-layer verification contract template
                └── impossible.md                           # Escalation & Model-to-Future-Model handoff template
```

### Progressive Disclosure Map

| File | Loaded When | Purpose |
| --- | --- | --- |
| [SKILL.md](./.agents/skills/verified-vibe-coding/SKILL.md) | On skill activation | Frontmatter, two-beat state machine, language policy, safety guardrails |
| [kickoff-interview.md](./.agents/skills/verified-vibe-coding/references/kickoff-interview.md) | Beat 1 | Silent repo scan, single-turn interview, optional Domain Engineering Upgrades, smart defaults matrix |
| [stack-gates-catalog.md](./.agents/skills/verified-vibe-coding/references/stack-gates-catalog.md) | Beat 1 (and Beat 2 if adapting) | Stack-agnostic `GATE-01`..`GATE-07` commands and smoke-test rules |
| [ACCEPTANCE.md template](./.agents/skills/verified-vibe-coding/templates/ACCEPTANCE.md) | Beat 1 | Copied to project root as the live verification contract |
| [ecosystem-discovery.md](./.agents/skills/verified-vibe-coding/references/ecosystem-discovery.md) | Beat 1 (after stack confirmed) | Dual-Track matrix + Domain Attribute Breakdown (Track A max 4 + Track B max 2–3), safety & precedence |
| [autonomous-loop-protocol.md](./.agents/skills/verified-vibe-coding/references/autonomous-loop-protocol.md) | Beat 2 & Resume Mode | Tiered execution, dual caps, anti-cheat audit, Mode B resume, report formats |
| [impossible.md template](./.agents/skills/verified-vibe-coding/templates/impossible.md) | Beat 2 (on trigger) & Resume Mode | Structured blocker log with `Owner` routing and handoff snapshot |

---

## Installation in Antigravity

Clone this repository first:

```bash
git clone https://github.com/minhnh123/verified-vibe-coding-skill.git
```

Then choose one of three installation methods:

### Option 1 — Global Registration via `skills.json` (Recommended, Zero Duplication)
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

### Option 2 — Global Copy (Machine-Wide Auto-Discovery)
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

### Option 3 — Per-Project / Team Sharing via VCS
Copy `.agents/skills/verified-vibe-coding` into `<your-project>/.agents/skills/verified-vibe-coding` and commit it. Antigravity auto-discovers workspace skills for everyone who clones the project.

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

---

## Compatibility & Release Notes

- **Compatibility:** Built for **Google Antigravity** (`SKILL.md` + Progressive Disclosure) and aligned with the open **Agent Skills** layout (`agentskills.io`).
- **Supported Project Types:** Web Apps, Mobile Apps, Backend APIs, CLI Tools, Automation/Data Scripts, and Libraries/SDKs.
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

## License

Released under the [MIT License](./LICENSE).
