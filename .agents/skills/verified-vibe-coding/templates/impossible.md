# impossible.md — Escalation & Blocker Report

> **Purpose:** Clean handoff log when the autonomous loop stops safely so no tokens or changes are wasted — supporting both human unblocking and **Model-to-Future-Model Handoff** when technical blockers exceed the current model's capability.
> **Project:** `<project-name>`
> **Linked Contract:** `ACCEPTANCE.md`
> **Overall Status:** `CLEAR` | `ACTION_REQUIRED`
> **Unresolved Blockers:** `<count>`
> **Session Repair Rounds Used:** `<total> / 15`
> **Last Updated:** `<YYYY-MM-DD>`

## Agent Rules (When to Escalate Here)

Log an entry and **STOP retrying that issue** if any trigger applies:
1. **`MAX_ROUNDS_REACHED`:** 5 distinct-hypothesis repair rounds failed on the same `AC-XXX` or `GATE-XX`.
2. **`EXTERNAL_BLOCKER`:** Missing API key, credentials, database access, OS permission, network restriction, or unavailable third-party service.
3. **`SPEC_CONFLICT`:** Two requirements contradict each other, or the spec is impossible under the chosen stack/constraints.
4. **`GUARDRAIL_HIT`:** Fixing the issue requires an action needing human approval (bulk delete, global system config, production data, paid service, deployment, architectural deviation (Rule 4)).
5. **`SESSION_CAP_REACHED`:** Total repair rounds across the autonomous session reached **15** (prevents runaway thrashing across multiple issues).

### Owner Assignment Rule (`FUTURE_MODEL` vs. `HUMAN`)

Assign exactly one `Owner` to every `IMP-XXX` entry:
- **`FUTURE_MODEL`:** For `MAX_ROUNDS_REACHED` and `SESSION_CAP_REACHED` — technical, logic, or architectural blockers beyond the current model's capability, preserved so a newer/stronger model can resume directly from `impossible.md`.
- **`HUMAN`:** For `EXTERNAL_BLOCKER`, `SPEC_CONFLICT`, and `GUARDRAIL_HIT` — blockers requiring human decisions, API keys/credentials, external access, or explicit safety approval.

Before stopping:
- **Early circuit-breaker:** Do NOT burn rounds 2–5 retrying an `EXTERNAL_BLOCKER`, `GUARDRAIL_HIT`, or `SPEC_CONFLICT` — escalate immediately at Round 0 or 1 once confirmed. Repeating the same hypothesis or cosmetic tweak does not count as a valid new round.
- Do NOT leave destructive hacks, commented-out tests, or fake stubs in place. Revert failed experimental edits that broke previously passing gates.
- Keep unrelated passing features intact and report clearly what still works.

---

## Blocker Summary

| Blocker ID | Linked AC / Gate | Trigger Reason | Owner | Rounds Used | Severity | Status |
| --- | --- | --- | --- | --- | --- | --- |
| `IMP-001` | `<AC-001 / GATE-05>` | `<MAX_ROUNDS_REACHED / SESSION_CAP_REACHED / EXTERNAL_BLOCKER / SPEC_CONFLICT / GUARDRAIL_HIT>` | `<FUTURE_MODEL / HUMAN>` | `<X / 5>` | `<HIGH / MED>` | `OPEN` |

<!-- Add rows as needed; change Status to RESOLVED once unblocked -->

---

## Detailed Blocker Entries

### `IMP-001` — `<Concise Title of the Unresolved Problem>`

- **Linked Item(s):** `<AC-XXX, GATE-XX>`
- **Trigger Reason:** `MAX_ROUNDS_REACHED` | `SESSION_CAP_REACHED` | `EXTERNAL_BLOCKER` | `SPEC_CONFLICT` | `GUARDRAIL_HIT`
- **Owner:** `FUTURE_MODEL` | `HUMAN` *(Use `FUTURE_MODEL` for `MAX_ROUNDS_REACHED` / `SESSION_CAP_REACHED`; use `HUMAN` for `EXTERNAL_BLOCKER` / `SPEC_CONFLICT` / `GUARDRAIL_HIT`)*
- **Rounds Attempted:** `<X> / 5` *(Note: external/guardrail/conflict triggers may stop at Round 0 or 1)*
- **Status:** `OPEN` | `RESOLVED`
- **Affected Files:** `<path/to/file1>`, `<path/to/file2>`
- **Workspace Hygiene:** `<Reverted failed attempt? Yes/No — post-rollback verification command & exit code confirming passing gates remain green>`

#### 1. Future-Model Handoff Snapshot
- **Attempted By (Model / Agent & Date):** `<model/agent name, YYYY-MM-DD>`
- **Repo Snapshot (git commit or workspace state):** `<commit SHA / branch / workspace state>`
- **Runtime / Key Versions:** `<OS, language/runtime, key framework/package versions>`
- **Fastest Repro Command:** `<single self-contained command that reproduces the failure>`
- **Key Entry Files:** `<path/to/entry1>`, `<path/to/entry2>`
- **Do-Not-Repeat Dead Ends:** `<summary of disproven hypotheses and dead-end approaches already ruled out>`

#### 2. Failing Signal (Exact Evidence)
- **Command Run:** `<exact command>`
- **Exit Code:** `<code>`
- **Key Error Output (trimmed):**
```text
<paste only the decisive error message / stack trace lines — no giant log dumps>
```

#### 3. Repair Attempt Log (Distinct Hypotheses Only)

> Every round must test a **different hypothesis**. Repeating the same edit does not count as a valid fix strategy.
> **Append-only history:** If a newer model retries this `OPEN` blocker and still fails, **append** a new `##### Model Attempt Block — <Model / Agent, YYYY-MM-DD>` below previous tables — never overwrite or delete earlier model attempts.

| Round | Hypothesis | Change Made | Verification Command | Result / Exact Error |
| --- | --- | --- | --- | --- |
| 1 | `<why I thought it failed>` | `<files/lines/config changed>` | `<command>` | `<FAIL: brief exact error>` |
| 2 | `<new hypothesis>` | `<change made>` | `<command>` | `<FAIL: brief exact error>` |
| 3 | `<new hypothesis>` | `<change made>` | `<command>` | `<FAIL: brief exact error>` |
| 4 | `<new hypothesis>` | `<change made>` | `<command>` | `<FAIL: brief exact error>` |
| 5 | `<new hypothesis>` | `<change made>` | `<command>` | `<FAIL: brief exact error>` |

#### 4. Root Cause Diagnosis
- **Most Likely Root Cause:** `<evidence-based explanation>`
- **Ruled Out:** `<what the prior attempts proved is NOT the cause>`
- **Why Autonomous Execution Stopped:** `<why retrying further risks breakage or cannot succeed with the current model/environment>`

#### 5. Current Impact
- **Still Working / Verified:** `<list passing ACs and gates>`
- **Blocked Until Fixed:** `<list blocked ACs and gates>`

#### 6. Next Action (By Owner)

*(Keep the section matching this entry's `Owner` and remove or mark `N/A` the other.)*

**If `Owner: HUMAN` — Exact Action Required from User:**
- **Option A (Recommended):** `<exact step, env var, decision, or approval — e.g. add STRIPE_TEST_KEY to .env.local>`
- **Option B (Fallback / Scope Change):** `<alternative approach or scope relaxation — e.g. mock payment webhook in MVP>`

**If `Owner: FUTURE_MODEL` — Brief for Next Stronger Model:**
- **Target Outcome:** `<exact AC/gate behavior that must pass>`
- **Unexplored Hypotheses / Leads:** `<promising technical, architectural, or debugging avenues not yet tried>`
- **Non-Negotiable Boundaries (Do Not Break):** `<passing ACs/gates, anti-cheat rules, out-of-scope limits, and invariants>`

**Re-verification Command After Resolution:**
```bash
<exact command to re-run the blocked check and full regression suite>
```

---

## Resolution Log

*(Append-only audit trail. Never overwrite or delete earlier model attempts. If a newer model retries an `OPEN` entry and still fails, **append** a new `Model Attempt Block` beneath that entry's `Repair Attempt Log` and add a retry line here. Mark `Status: RESOLVED` only after full `Static -> Logic -> Runtime` verification passes.)*

- **`IMP-001` (`<YYYY-MM-DD>`, `<model/agent>` — RETRY FAILED, still `OPEN`):** Appended `Model Attempt Block` (`<X> / 5` rounds used); reverted broken edits; dead ends updated.
- **`IMP-001` (`<YYYY-MM-DD>`, `<human or model/agent>` — `RESOLVED`):** `<what changed/decided>` -> Re-ran `<command>` -> `PASS (exit 0)`
