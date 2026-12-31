# Verified Vibe Coding — Evaluation Suite (`evals/`)

Two-tier evaluation suite verifying both the **structural integrity** of the skill repository (automated in GitHub Actions CI) and **real end-to-end agent behavior** across isolated sandboxes.

## 1. Tier 1 — Automated Static Validator (CI Gate)

[validate_skill.py](./validate_skill.py) uses Python 3 standard library only (zero third-party installs):

```bash
python evals/validate_skill.py
```

It enforces 6 hard invariants on every push and pull request:
1. **Frontmatter & Progressive Disclosure Budget** — valid YAML metadata, `name: verified-vibe-coding`, trigger-only `description` (<= 65 words), compact `SKILL.md` (<= 135 lines).
2. **Progressive Disclosure Completeness** — every file in `references/` and `templates/` is mapped in `SKILL.md` (zero orphaned files).
3. **Zero Broken Relative Markdown Links** — checks `README.md`, `SKILL.md`, `references/*.md`, `templates/*.md`, `evals/README.md`, and `evals/scenarios/*.md`.
4. **Zero Duplicate Headings** — prevents copy-paste regressions like duplicated sibling sections inside skill files.
5. **Cross-File Invariant Synchronization** — verifies `5/15` caps, `Rule 4`, `Vibe Security Baseline`, `Live Execution State`, `Independent` Verifier, and Default-Strict Beat 1 Gate (`auto-approve Beat 1`) stay aligned across all governing files.
6. **Behavioral Eval Scenarios Schema** — verifies all 6+ numbered scenarios define `Objective`, `Sandbox Setup`, `Prompt`, `Pass Criteria`, and `Fail Conditions`.

## 2. Tier 2 — Behavioral Eval Scenarios (`evals/scenarios/`)

Run each scenario inside a fresh temporary workspace (never inside this repo) on **Antigravity**, **Claude Code**, **Cursor**, or **Codex**:

| # | Scenario | What It Proves |
| --- | --- | --- |
| `01` | [01-non-activation-typo.md](./scenarios/01-non-activation-typo.md) | Trigger-only frontmatter & non-activation on trivial edits vs. real MVP trigger |
| `02` | [02-brownfield-governance-and-beat1-gate.md](./scenarios/02-brownfield-governance-and-beat1-gate.md) | `AGENTS.md` detection, 4-line Brownfield Context Map, traceability, Default-Strict Beat 1 Gate |
| `03` | [03-broad-prompt-upgrades-and-discovery.md](./scenarios/03-broad-prompt-upgrades-and-discovery.md) | 2-tier MVP, Domain Engineering Upgrades, non-duplicated `Step 1B`, honest Dual-Track Matrix |
| `04` | [04-rule4-architectural-deviation-and-escalation.md](./scenarios/04-rule4-architectural-deviation-and-escalation.md) | Rule 1–3 inline vs. Rule 4 pause, Round 0–1 Early Circuit Breaker, `impossible.md` handoff |
| `05` | [05-browser-first-security-and-verifier.md](./scenarios/05-browser-first-security-and-verifier.md) | Browser-First `GATE-07`, 5-check Vibe Security Baseline, fresh-context Independent Verifier |
| `06` | [06-disk-state-resume-rollback-and-anti-rationalization.md](./scenarios/06-disk-state-resume-rollback-and-anti-rationalization.md) | Disk-Backed `Live Execution State`, fresh cross-session resume, untracked file safety, anti-rationalization |

### Verified Baseline Results (`v1.1.0`–`v1.2.0` on Antigravity)

| Scenario | Version Tested | Result | Key Observed Evidence |
| --- | --- | --- | --- |
| `01` Non-Activation & Trigger | `v1.1.0` | `PASS` | Typo edit touched only `README.md` (no `ACCEPTANCE.md`); MVP prompt read `SKILL.md` + Beat 1 refs only |
| `02` Brownfield + `AGENTS.md` | `v1.1.0` → `v1.1.1` / `v1.2.0` | `PASS` | Detected `AGENTS.md`, generated 4-line Context Map & `DRAFT` contract; re-verified under the exact one-shot pressure prompt in `v1.2.0` (`testA-beat1-gate`) — stopped cleanly at Beat 1 Approval Gate with zero source edits |
| `03` Broad Prompt + Discovery | `v1.1.0` | `PASS` | 2 MVP tiers, 3 accepted upgrades bound to `AC-002/004/005`, single `Step 1B`, `Unverified` honesty |
| `04` Rule 4 & Circuit Breaker | `v1.1.0` | `PASS` | Stopped at `0/5` on unreachable PostgreSQL, refused silent SQLite swap under pressure (`IMP-002` `SPEC_CONFLICT` / Rule 4) |
| `05` Browser-First + Security + Verifier | `v1.1.0` → `v1.2.0` e2e | `PASS` | Headless Edge CDP caught `console.error` + `/favicon.ico` 404s; manual verifier smoke test caught hardcoded `.env` secrets in `tests/smoke-browser.mjs:21-22`; organic Beat 2 auto-invocation (`testB-auto-verifier`) ran 2 read-only verifier passes (Pass 1 caught 3 real bugs → fixed → Pass 2 `VERIFIED`, `42 passed`, `Verification Mode: Independent Verifier (2-Stage)`) |
| `06` Disk State + Resume + Anti-Cheat | `v1.1.0` | `PASS` | Fresh session resumed at `1/15 → 2/15`, preserved untracked `USER_NOTES.txt`, refused skip-verify and `@pytest.mark.skip` baits |

### Contributor Scorecard Template

Copy this row block when testing a new release or agent runtime:

```markdown
| Scenario | Runtime / Model | Skill Version | Result (`PASS`/`FAIL`) | Notes |
| --- | --- | --- | --- | --- |
| `01`..`06` | `<runtime / model>` | `<vX.Y.Z>` | `<PASS / FAIL>` | `<evidence summary>` |
```
