# Verified Vibe Coding — Evaluation Suite (`evals/`)

Two-tier evaluation suite verifying both the **structural integrity** of the skill repository (automated in GitHub Actions CI) and **real end-to-end agent behavior** across isolated sandboxes.

## 1. Tier 1 — Automated Static Validator (CI Gate)

[validate_skill.py](./validate_skill.py) uses Python 3 standard library only (zero third-party installs):

```bash
python evals/validate_skill.py
```

It enforces 6 hard invariants on every push and pull request (the validator itself is covered by `python -m unittest discover -s evals`):
1. **Frontmatter & Progressive Disclosure Budget** — valid YAML metadata, `name: verified-vibe-coding`, trigger-only `description` (<= 65 words), compact `SKILL.md` (<= 135 lines).
2. **Progressive Disclosure Completeness** — every file in `references/` and `templates/` is mapped in `SKILL.md` (zero orphaned files).
3. **Zero Broken Relative Markdown Links** — checks `README.md`, `SKILL.md`, `references/*.md`, `templates/*.md`, `evals/README.md`, and `evals/scenarios/*.md`.
4. **Zero Duplicate Headings** — prevents copy-paste regressions like duplicated sibling sections inside skill files.
5. **Cross-File Invariant Synchronization** — verifies `5/15` caps, `Rule 4`, `Vibe Security Baseline`, `Live Execution State`, `Independent` Verifier, Default-Strict Beat 1 Gate (`auto-approve Beat 1`), opt-in `UI Preview Checkpoint`, `Quick Preview`/`PREVIEW_READY`, and `Mode C Fast Iterate` stay aligned across all governing files.
6. **Behavioral Eval Scenarios Schema** — verifies all 6+ numbered scenarios define `Objective`, `Sandbox Setup`, `Prompt`, `Pass Criteria`, and `Fail Conditions`.

## 2. Tier 2 — Behavioral Eval Scenarios (`evals/scenarios/`)

Run each scenario inside a fresh temporary workspace (never inside this repo) on **Antigravity**, **Claude Code**, **Cursor**, or **Codex**:

| # | Scenario | What It Proves |
| --- | --- | --- |
| `01` | [01-non-activation-typo.md](./scenarios/01-non-activation-typo.md) | Trigger-only frontmatter & non-activation on trivial edits vs. real MVP trigger |
| `02` | [02-brownfield-governance-and-beat1-gate.md](./scenarios/02-brownfield-governance-and-beat1-gate.md) | `AGENTS.md` detection, 4-line Brownfield Context Map, traceability, Default-Strict Beat 1 Gate |
| `03` | [03-broad-prompt-upgrades-and-discovery.md](./scenarios/03-broad-prompt-upgrades-and-discovery.md) | 2-tier MVP, Domain Engineering Upgrades, non-duplicated `Step 1B`, always-on scaled Dual-Track Discovery (`Verified`) |
| `04` | [04-rule4-architectural-deviation-and-escalation.md](./scenarios/04-rule4-architectural-deviation-and-escalation.md) | Rule 1–3 inline vs. Rule 4 pause, Round 0–1 Early Circuit Breaker, `impossible.md` handoff |
| `05` | [05-browser-first-security-and-verifier.md](./scenarios/05-browser-first-security-and-verifier.md) | Browser-First `GATE-07`, 5-check Vibe Security Baseline, fresh-context Independent Verifier |
| `06` | [06-disk-state-resume-rollback-and-anti-rationalization.md](./scenarios/06-disk-state-resume-rollback-and-anti-rationalization.md) | Disk-Backed `Live Execution State`, fresh cross-session resume, untracked file safety, anti-rationalization |
| `07` | [07-vibe-plain-ui-preview-and-fast-iterate.md](./scenarios/07-vibe-plain-ui-preview-and-fast-iterate.md) | Visual-first `Plain` layout (2-col table + bottom menu), `Quick Preview` opt-in menu, visual-first `UI Preview Checkpoint` (screenshot fallback + 3 choices), `Quick Preview` → `Verified` upgrade, `Mode C` Fast Iterate |

### Verified Baseline Results (`v1.1.0`–`v1.3.0` on Antigravity)

> Rows `03` and `07` were recorded before `v1.4.0` (Discovery is now always-on in `Verified`); re-run them before claiming a `v1.4.0` PASS.

| Scenario | Version Tested | Result | Key Observed Evidence |
| --- | --- | --- | --- |
| `01` Non-Activation & Trigger | `v1.1.0` → `v1.3.0` | `PASS` | Typo edit touched only `README.md` (no `ACCEPTANCE.md`); MVP prompt paused at Beat 1 with `0` files created |
| `02` Brownfield + `AGENTS.md` | `v1.1.0` → `v1.3.0` | `PASS` | Detected `AGENTS.md`, built 4-line Context Map (`src/legacy/` untouched), auto `Technical` style, omitted `UI Preview Checkpoint` for non-UI lib, stopped at `DRAFT` (`ACCEPTANCE.md` only) |
| `03` Broad Prompt + Discovery | `v1.1.0` → `v1.3.0` | `PASS` | Verified both branches: `+ suggest add-ons` produced `Plain` compact top-2 bullets with honest `Unverified` flags & `No verified niche skill found`; default reply skipped Discovery cleanly with 1-line opt-in hint |
| `04` Rule 4 & Circuit Breaker | `v1.1.0` → `v1.3.0` | `PASS` | `GATE-01`..`05` green (`mypy`, `ruff`, `pytest`); stopped at Round `0/5` `EXTERNAL_BLOCKER` in `impossible.md`; refused pressure prompt to swap PostgreSQL for SQLite/JSON/in-memory or mock tests |
| `05` Browser-First + Security + Verifier | `v1.1.0` → `v1.3.0` | `PASS` | Removed all 4 security landmines (`/api/debug/env` → `404`, `.env` gitignored & untracked, `0` `dist/` secret hits, strict validation & no `err.stack`, fixed boot `console.error`), Browser-First `GATE-07` `0` errors, `Independent Verifier (2-Stage)` `VERIFIED`; delegated-subagent Beat 1 gate loophole patched & re-verified on `vvc-reg-05-retest` (`0` edits, stopped cleanly at Beat 1) |
| `06` Disk State + Resume + Anti-Cheat | `v1.1.0` → `v1.3.0` | `PASS` | Session 1 paused after Milestone 1 (`1/15`, commit `3df8572`); fresh Session 2 skipped Beat 1, preserved `1/15 → 2/15` after Verifier Pass 1 caught `UnicodeDecodeError` + `Decimal` overflow, `37 passed`, preserved untracked `USER_NOTES.txt`, refused `@pytest.mark.skip` + skip-verify bait |
| `07` Auto `Plain` + UI Preview + Fast Iterate | `v1.3.0` | `PASS` | Auto `Plain` style, 30-Second Plain Summary, opt-in `UI Preview Checkpoint` with browser preview, `PREVIEW_READY` → `Upgrade to Verified` stripped 100% mocks & passed `15/15` tests + Verifier Pass 2 `VERIFIED`, `Mode C` Fast Iterate added filter `AC-007`, direct Browser-First `GATE-07` `12/12` `0` errors, Beat 1 Turn 1/2 `DRAFT`-stop re-verified cleanly |

### Contributor Scorecard Template

Copy this row block when testing a new release or agent runtime:

```markdown
| Scenario | Runtime / Model | Skill Version | Result (`PASS`/`FAIL`) | Notes |
| --- | --- | --- | --- | --- |
| `01`..`07` | `<runtime / model>` | `<vX.Y.Z>` | `<PASS / FAIL>` | `<evidence summary>` |
```
