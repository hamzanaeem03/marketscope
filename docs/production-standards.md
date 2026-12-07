# Production Standards

This is the quality bar MarketScope is built to, written as a checklist so progress can be tracked. **Production-grade is a property of how each piece is built, not a phase at the end.** Each item carries a tag saying when it applies:

- **[M0]:** from day one. These are cheap now and painful to retrofit.
- **[M1]…[M11]:** applies when that milestone builds the relevant layer ([roadmap.md](roadmap.md)).
- **[Launch]:** before any public deployment.

A milestone isn't done until its tagged items are ticked.

## Security

- [x] [M0] `.env` files, keys and certificates are ignored by git
- [ ] [M0] `.env.example` committed, listing every setting with no real values (file prepared; owner commit pending)
- [x] [M0] Secret scanning configured in pre-commit and CI (gitleaks); local hook/history scans pass and GitHub push protection verified enabled
- [x] [M0] Dependency audit in CI (pip-audit) + Dependabot updates configured
- [x] [M0] Security lint rules enabled (ruff's `S` / bandit rules)
- [ ] [M1] Every outbound HTTP call has a timeout and error handling
- [ ] [M1] Data is fetched only from configured source URLs, never user-supplied ones (no SSRF)
- [ ] [M1] Ticker input is validated against the supported list everywhere it enters the system
- [ ] [M2] Django's built-in auth only, no hand-rolled auth; Argon2 password hashing
- [ ] [M2] Production settings: `DEBUG` off, `SECRET_KEY` from env, `ALLOWED_HOSTS`, secure cookies, HSTS, CSRF, security headers incl. a Content-Security-Policy
- [ ] [M2] Django admin restricted to staff accounts
- [ ] [M8] Article text inside prompts is treated as untrusted data: clearly delimited, never followed as instructions
- [ ] [M8] LLM output is always escaped when rendered (no raw HTML, no `|safe`)
- [ ] [M8] `docs/threat-model.md` written against the OWASP Top 10 for LLM Applications
- [ ] [M9] Agent tools are read-only, have no side effects and validate their arguments
- [ ] [M10] Service-to-service auth between Django and FastAPI; API keys stored hashed
- [ ] [M10] Per-user/per-key rate limits, which also cap LLM spend; spending limit set on the LLM provider account
- [ ] [Launch] HTTPS only; security review against the OWASP Top 10 (web) and the LLM Top 10

## Privacy & encryption

Encryption protects data that is actually sensitive. Encrypting public data adds complexity without adding protection, so first classify the data:

| Data | Classification | Protection |
|---|---|---|
| News headlines, links, summaries | Public | Integrity only; respect source terms |
| Prices, features | Public | Integrity only |
| Model artifacts | Internal | Versioned; not secret |
| User email | Personal | Collected only because it's needed; deletable with the account |
| Passwords | Secret | **Hashed** (Argon2), never encrypted, never logged |
| Session cookies / service tokens | Secret | HttpOnly + Secure cookies; short-lived tokens |
| Provider API keys (LLM, data) | Secret | Env vars / platform secret store; never in code, logs or git |
| Third-party API keys issued to users (Tier 3) | Secret | Stored hashed; shown once |
| Questions users ask the assistant | Personal (free text) | Retention limit; secrets redacted in traces; disclosed in a privacy note |
| Logs and LLM traces | Internal | No secrets or personal data; retention limit |

- [ ] [M2] Collect only email + password; support account deletion
- [ ] [M8] Redaction and a retention limit for stored questions and LLM traces
- [ ] [Launch] TLS everywhere (platform-managed); database encryption at rest (managed provider default); encrypted backups
- [ ] [Launch] Privacy note on the site: what's stored, what's sent to the LLM provider, how long it's kept

## Accessibility (WCAG 2.2 AA)

- [ ] [M2] Semantic HTML: landmarks, heading order, a label for every form field
- [ ] [M2] Every action works by keyboard; focus is always visible
- [ ] [M2] Text contrast ≥ 4.5:1 (≥ 3:1 for large text and UI components)
- [ ] [M2] **Meaning is never carried by colour alone.** Up/down uses ▲/▼ and text, not just green/red; about 1 in 12 men have red-green colour blindness.
- [ ] [M2] Automated accessibility check in CI (axe-core via pa11y-ci or Playwright)
- [ ] [M4] Every chart has a text summary and a data-table alternative
- [ ] [M8] Answers that load or stream in are announced to screen readers (`aria-live`)
- [ ] [Launch] Manual audit: a keyboard-only pass and a screen-reader pass (NVDA)

## Scalability & performance

- [ ] [M2] Web and API processes are stateless (sessions in the DB or Redis), so they can scale horizontally
- [ ] [M2] Slow work (ingestion, embeddings, batch predictions) runs in background workers, never inside a request
- [ ] [M3] Database indexes for ticker + date queries; pagination on every list
- [ ] [M10] Models are loaded once at startup; daily predictions are precomputed and cached
- [ ] [M10] Async I/O for LLM and other external calls
- [ ] [Launch] Load test (k6 or Locust); publish p50/p95 latency and throughput in the README

## Reliability

- [ ] [M1] Retries with backoff for transient failures; ingestion is idempotent, so a re-run creates no duplicates
- [ ] [M8] Graceful degradation when the LLM is unavailable: a clear message, never a raw 500
- [ ] [M10] `/health` (liveness) and `/ready` (DB, Redis, models loaded) endpoints
- [ ] [M10] Consistent error response schema across the API
- [ ] [Launch] Database backups, with a restore that has actually been tested

## Observability

- [ ] [M1] Structured logging instead of `print`; no secrets or personal data in logs
- [ ] [M2] A request ID propagated from web to API and included in every log line
- [ ] [M2] Error tracking (e.g. Sentry)
- [ ] [M8] Per-LLM-call trace: prompt, response, tokens, cost, latency (e.g. Langfuse)
- [ ] [M10] Basic metrics: request volume, error rate, latency

## Code quality & delivery

- [x] [M0] ruff (lint + format), mypy, pytest with coverage, pre-commit hooks configured
- [x] [M0] CI on every push and PR: lint, type-check, tests, security scans configured
- [ ] [M0] Owner pushes the setup; hosted CI verified green on `main`
- [ ] [M0] Conventional Commits; at least one commit per week
- [ ] [M1] Tests never hit the network (recorded fixtures)
- [ ] [M3] Coverage gate on `core` (target ≥ 80%)
- [ ] [M8] RAG evaluation set runs in CI (fixed questions → expected sources)
- [ ] [M11] Docker images build in CI; Compose brings up the full stack

## ML & data quality

- [ ] [M3] Pipeline is reproducible from raw data with one command and is config-driven
- [ ] [M3] Validation checks on pipeline outputs: schema, ranges, nulls
- [ ] [M5] Time-based splits only; no future information in features (news aligned to trading days)
- [ ] [M5] Every model is compared against a naive baseline
- [ ] [M5] A model card and a versioned artifact for every model (applies again in M6 and M7)
- [ ] [M7] Scalers and encoders are fit on training data only

## Data sources & legal

- [ ] [M1] Store headline, link, source, timestamp and a short summary, not full article text
- [ ] [M1] A table of every data source and its terms of use, kept in the docs
- [ ] [M3] Prices behind a provider interface. yfinance is unofficial; check its terms before a public launch and swap providers if needed.
- [ ] [Launch] A not-financial-advice disclaimer on every page that shows predictions

## Evidence

These are claims the project should be able to prove, not just state:

- CI status badge and coverage percentage in the README
- Published load-test numbers
- Accessibility check results
- Threat model and security review notes
- Model cards with honest limitations
- ADRs explaining the major decisions
