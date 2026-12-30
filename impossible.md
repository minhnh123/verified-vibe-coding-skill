# impossible.md — Escalation & Blocker Report

> **Purpose:** Clean handoff log when the autonomous loop stops safely so no tokens or changes are wasted.
> **Project:** `<project-name>`
> **Linked Contract:** `ACCEPTANCE.md`
> **Overall Status:** `CLEAR` | `ACTION_REQUIRED`
> **Unresolved Blockers:** `<count>`
> **Last Updated:** `<YYYY-MM-DD>`

## Agent Rules (When to Escalate Here)

Log an entry and **STOP retrying that issue** if any trigger applies:
1. **`MAX_ROUNDS_REACHED`:** 5 distinct-hypothesis repair rounds failed on the same `AC-XXX` or `GATE-XX`.
2. **`EXTERNAL_BLOCKER`:** Missing API key, credentials, database access, OS permission, network restriction, or unavailable third-party service.
3. **`SPEC_CONFLICT`:** Two requirements contradict each other, or the spec is impossible under the chosen stack/constraints.
4. **`GUARDRAIL_HIT`:** Fixing the issue requires an action needing human approval (bulk delete, global system config, production data, paid service, deployment).

Before stopping:
- Do NOT leave destructive hacks, commented-out tests, or fake stubs in place. Revert failed experimental edits that broke previously passing gates.
- Keep unrelated passing features intact and report clearly what still works.

---

## Blocker Summary

| Blocker ID | Linked AC / Gate | Trigger Reason | Rounds Used | Severity | Status |
| --- | --- | --- | --- | --- | --- |
| `IMP-001` | `<AC-001 / GATE-05>` | `<MAX_ROUNDS_REACHED / EXTERNAL_BLOCKER / SPEC_CONFLICT / GUARDRAIL_HIT>` | `<X / 5>` | `<HIGH / MED>` | `OPEN` |

<!-- Add rows as needed; change Status to RESOLVED once unblocked -->

---

## Detailed Blocker Entries

### `IMP-001` — `<Concise Title of the Unresolved Problem>`

- **Linked Item(s):** `<AC-XXX, GATE-XX>`
- **Trigger Reason:** `MAX_ROUNDS_REACHED` | `EXTERNAL_BLOCKER` | `SPEC_CONFLICT` | `GUARDRAIL_HIT`
- **Rounds Attempted:** `<X> / 5` *(Note: external/guardrail/conflict triggers may stop at Round 0 or 1)*
- **Status:** `OPEN` | `RESOLVED`
- **Affected Files:** `<path/to/file1>`, `<path/to/file2>`
- **Workspace Hygiene:** `<Reverted failed attempt? Yes/No — confirm previously passing gates remain green>`

#### 1. Failing Signal (Exact Evidence)
- **Command Run:** `<exact command>`
- **Exit Code:** `<code >`
- **Key Error Output (trimmed):**
```text
<paste only the decisive error message / stack trace lines — no giant log dumps>
```

#### 2. Repair Attempt Log (Distinct Hypotheses Only)

> Every round must test a **different hypothesis**. Repeating the same edit does not count as a valid fix strategy.

| Round | Hypothesis | Change Made | Verification Command | Result / Exact Error |
| --- | --- | --- | --- | --- |
| 1 | `<why I thought it failed>` | `<files/lines/config changed>` | `<command>` | `<FAIL: brief exact error>` |
| 2 | `<new hypothesis>` | `<change made>` | `<command>` | `<FAIL: brief exact error>` |
| 3 | `<new hypothesis>` | `<change made>` | `<command>` | `<FAIL: brief exact error>` |
| 4 | `<new hypothesis>` | `<change made>` | `<command>` | `<FAIL: brief exact error>` |
| 5 | `<new hypothesis>` | `<change made>` | `<command>` | `<FAIL: brief exact error>` |

#### 3. Root Cause Diagnosis
- **Most Likely Root Cause:** `<evidence-based explanation>`
- **Ruled Out:** `<what the 5 attempts proved is NOT the cause>`
- **Why Autonomous Execution Stopped:** `<why retrying further risks breakage or cannot succeed without user input>`

#### 4. Current Impact
- **Still Working / Verified:** `<list passing ACs and gates>`
- **Blocked Until Fixed:** `<list blocked ACs and gates>`

#### 5. Exact Action Required from User
Pick the single clearest way to unblock (keep options concrete):

- **Option A (Recommended):** `<exact step, env var, decision, or approval — e.g. add STRIPE_TEST_KEY to .env.local>`
- **Option B (Fallback / Scope Change):** `<alternative approach or scope relaxation — e.g. mock payment webhook in MVP>`

**Re-verification Command After User Fixes It:**
```bash
<exact command to re-run the blocked check>
```

---

## Resolution Log

*(Filled in when a blocker is resolved so the next autonomous run resumes cleanly.)*

- **`IMP-001` (`<YYYY-MM-DD>`):** `<what the user changed/decided>` → Re-ran `<command>` → `<PASS / reopened>`