# Stack Gates Catalog (Layer 2 Reference)

Use this reference to populate **Layer 2 (`GATE-01`..`GATE-07`)** in `ACCEPTANCE.md` with exact, runnable commands tailored to the chosen stack.

---

## 1. Brownfield Discovery Rule (Check Native Scripts First)

Before selecting any generic command, inspect existing project definitions and reuse native commands:
- `package.json` → `scripts` (`build`, `typecheck`, `lint`, `test`, `test:e2e`)
- `pyproject.toml` → `[tool.pytest]`, `[tool.ruff]`, `[tool.mypy]`, `[project.scripts]`
- `Makefile` / `justfile` → existing verification targets
- `.github/workflows/*.yml` → CI commands the repository already treats as authoritative

Only invent a new command when the repository does not yet define one.

---

## 2. Gate Mapping by Archetype

Gates run strictly in tier order: **Static (`GATE-01`..`GATE-04`) → Logic (`GATE-05`..`GATE-06`) → Runtime (`GATE-07`)**.

### Web App (TypeScript / JavaScript — Vite, React, Next.js, Vue, Svelte)

| Gate | Tier | Typical Exact Command | Notes |
| --- | --- | --- | --- |
| `GATE-01` | Static | `npm ci` / `pnpm install --frozen-lockfile` / `bun install` | Use `npm install` on first Greenfield setup before lockfile exists |
| `GATE-02` | Static | `npm run build` / `pnpm build` | Must exit `0` with bundle emitted |
| `GATE-03` | Static | `npx tsc --noEmit` (or `npm run typecheck`) | `N/A` if plain JS with no typecheck config |
| `GATE-04` | Static | `npm run lint` (ESLint / Biome) | Fail on errors; avoid silencing rules |
| `GATE-05` | Logic | `npx vitest run` / `npm test -- --watchAll=false` | Non-interactive mode required (never watch mode) |
| `GATE-06` | Logic | `npx playwright test` / integration test script | `N/A` only if MVP has no browser/API integration layer and reason is recorded |
| `GATE-07` | Runtime | **Browser-Verified Runtime** (preferred: headless Playwright / browser tool) or HTTP fallback | Prefer browser check asserting HTTP 200, 0 `console.error`, 0 uncaught `pageerror`, 0 unexpected 4xx/5xx network errors, primary UI rendered, and `AC-001` flow works. HTTP-only probe is fallback-only for SPAs because `index.html` can return HTTP 200 while JS crashes to a blank screen. |

### Backend API (Node/TS, Python FastAPI/Flask/Django, Go, Rust)

| Gate | Tier | Typical Exact Command | Notes |
| --- | --- | --- | --- |
| `GATE-01` | Static | `npm ci` / `uv sync` / `pip install -e ".[dev]"` / `go mod download` / `cargo fetch` | Local venv/project deps only |
| `GATE-02` | Static | `npm run build` / `go build ./...` / `cargo build` / `python -m compileall src` | Use `N/A` for pure interpreted Python only if `compileall` adds no value |
| `GATE-03` | Static | `npx tsc --noEmit` / `mypy src` / `pyright` / `go vet ./...` | Rust typecheck is covered by `cargo check`/`cargo build` |
| `GATE-04` | Static | `npm run lint` / `ruff check .` / `golangci-lint run` / `cargo clippy -- -D warnings` | Stick to the repo's configured linter |
| `GATE-05` | Logic | `npx vitest run` / `pytest -q` / `go test ./...` / `cargo test` | Assert business logic & edge cases |
| `GATE-06` | Logic | `pytest tests/integration -q` / API `TestClient` or supertest suite | Covers all `MUST` endpoints + error codes (`400`/`404`/`409`) |
| `GATE-07` | Runtime | Start server locally → probe health + primary CRUD/flow → stop cleanly | Run inside a single command so ports do not leak |

### CLI Tool (Node/TS, Python Typer/Click, Go, Rust)

| Gate | Tier | Typical Exact Command | Notes |
| --- | --- | --- | --- |
| `GATE-01` | Static | `npm ci` / `uv sync` / `go mod download` / `cargo fetch` | Local environment only |
| `GATE-02` | Static | `npm run build` / `go build -o ./bin/<app> .` / `cargo build` / `python -m compileall src` | Verifies packaging/entry point compiles |
| `GATE-03` | Static | `npx tsc --noEmit` / `mypy src` / `go vet ./...` | `N/A` if ecosystem lacks separate typecheck |
| `GATE-04` | Static | `npm run lint` / `ruff check .` / `cargo clippy -- -D warnings` | Keep strict defaults |
| `GATE-05` | Logic | `npx vitest run` / `pytest -q` / `go test ./...` / `cargo test` | Pure functions, parsers, flag validation |
| `GATE-06` | Logic | Subprocess CLI test suite against temp dirs | Asserts stdout/stderr, exit codes, and generated files |
| `GATE-07` | Runtime | Run built CLI on a temp fixture (`--help`, happy path exit `0`, invalid input non-zero) | Clean up temp dir afterwards |

### Automation / Data Script (Python, Node, PowerShell/Bash)

| Gate | Tier | Typical Exact Command | Notes |
| --- | --- | --- | --- |
| `GATE-01` | Static | `uv sync` / `npm ci` / `N/A — stdlib only` | Explicitly note stdlib-only if no deps |
| `GATE-02` | Static | `python -m compileall .` / syntax parser check (`pwsh` AST or `bash -n`) | Catches syntax errors across all scripts |
| `GATE-03` | Static | `mypy .` / `pyright` / `npx tsc --noEmit` / `N/A` | Mark `N/A` if pure shell/PowerShell without typechecker |
| `GATE-04` | Static | `ruff check .` / `PSScriptAnalyzer` / `shellcheck` / `npm run lint` | Mark `N/A` only if tool is unavailable locally (note reason) |
| `GATE-05` | Logic | `pytest -q` / `npx vitest run` / `Invoke-Pester` | Unit tests for transforms, filtering, edge cases |
| `GATE-06` | Logic | Fixture-based script run asserting output schema/counts | Confirm idempotency (running twice yields expected state) |
| `GATE-07` | Runtime | Execute script with `--dry-run` or isolated temp input/output dir | Never touch real user/production files in smoke tests |

### Mobile App (Flutter, React Native / Expo)

| Gate | Tier | Typical Exact Command | Notes |
| --- | --- | --- | --- |
| `GATE-01` | Static | `flutter pub get` / `npm ci` | Local project deps only |
| `GATE-02` | Static | `flutter build apk --debug` / `npx expo export` (if SDK available) | If native SDK is absent, mark `N/A` or escalate `EXTERNAL_BLOCKER` honestly |
| `GATE-03` | Static | `flutter analyze` / `npx tsc --noEmit` | Strict static checking |
| `GATE-04` | Static | `dart format --output=none --set-exit-if-changed .` / `npm run lint` | Check formatting & lint rules |
| `GATE-05` | Logic | `flutter test` / `npx jest --watchAll=false` | Unit + widget/component tests |
| `GATE-06` | Logic | Integration tests (if emulator/host driver exists) | Otherwise `N/A — no simulator/device in headless environment` |
| `GATE-07` | Runtime | Emulator/device launch & primary flow check | If no emulator/device exists, NEVER fake a pass: state limitation explicitly or escalate `EXTERNAL_BLOCKER` |

---

## 3. Reliable Runtime Smoke Test (`GATE-07`) Rules

1. **Always non-interactive:** Pass CI/headless/non-watch flags (`--watchAll=false`, `--run`, `-q`, `--no-input`) so verification commands never hang waiting for stdin.
2. **Self-contained Start → Probe → Stop (mandatory for servers):**
   - Launch the server, poll a readiness endpoint with a bounded timeout (e.g., 10–30 s), execute the real primary-flow probe (e.g., HTTP request asserting status code and JSON/HTML payload), and terminate the server process cleanly **inside the same shell command**.
   - On Windows or sandboxed environments, a server started in one command may be unreachable from later commands — keeping start, probe, and stop together ensures reliable testing and avoids leaked ports.
3. **Temp-directory isolation:**
   - For CLIs, scrapers, or file-processing scripts, run smoke tests against freshly created temporary inputs/outputs and remove the temp directory before finishing.
4. **Verify both happy path and failure path:**
   - Primary input succeeds (exit code `0` / HTTP `2xx` + expected payload).
   - Invalid input fails cleanly (non-zero exit / HTTP `4xx` + readable error, no unhandled stack crash).
5. **Browser-First Policy for Web UIs:**
   - For Web Apps / SPAs, prioritize headless browser verification (Playwright, built-in browser subagent, or DevTools) checking DOM render, zero `console.error` / uncaught `pageerror`, zero unexpected 4xx/5xx network errors, and the primary `AC-001` user flow.
   - Fall back to an HTTP/HTML probe **only** when no headless browser or browser tool is available locally — record that limitation explicitly in `ACCEPTANCE.md` (`Evidence`) and flag live visual/runtime confirmation inside Layer 3 (`Human Check`).

---

## 4. Explicit `N/A` Policy

- Mark a gate `N/A` **only** when it genuinely does not apply to the chosen stack or local environment (for example: no separate compile step for a pure Python script, or no emulator available for a mobile UI smoke test).
- Always include a **1-line technical rationale** in the `Exact Command` or `Evidence` column.
- Never omit a `GATE-XX` row silently and never leave `<placeholder>` text in an approved contract.
