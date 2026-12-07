# Instructions for AI assistants

This file tells AI coding assistants (Claude, Copilot, Cursor, Codex, ChatGPT and others) how to work on MarketScope. Humans should start at [README.md](README.md) and [docs/HANDOFF.md](docs/HANDOFF.md).

## Read before doing anything

1. [docs/HANDOFF.md](docs/HANDOFF.md): current state, what's next, open decisions, learning gates. **This is the source of truth.**
2. [docs/scope.md](docs/scope.md): what's in and out. Don't build out-of-scope features.
3. [docs/architecture.md](docs/architecture.md) and [docs/adr/](docs/adr/README.md): how the system fits together, and why.
4. [docs/production-standards.md](docs/production-standards.md): the quality bar every change must meet.
5. [docs/roadmap.md](docs/roadmap.md): milestones, deliverables and the course mapping.

## Working agreement

MarketScope is built alongside an AI & Data Science course, and the owner's goal is to understand every line. So:

- **Learning gate.** Only use concepts marked 🟢 or 🟡 in [HANDOFF §10](docs/HANDOFF.md#10-learning-gates). Never introduce 🔴 concepts. If something ahead of the gate is genuinely worth doing, propose it as an explicit exception and let the owner decide.
- **Requirements before code.** When a task uses a newly learned concept, give requirements, expected behaviour, structure and hints, not a finished implementation. Go deeper only if the owner is stuck. Always explain *why*.
- **Weekly loop.** When the owner reports what class covered, respond with:
  1. what the concept means
  2. where it applies in MarketScope
  3. one small concrete task
  4. what *not* to build yet
  5. then review their code
- **Review format.** ✅ good · ⚠️ improve · ❌ don't do this · 💡 how it applies to MarketScope. Then give the next task as a short list (implement, test, commit).
- **Tooling is different.** Repo tooling (pyproject, linters, CI, Docker) can be set up together directly. The owner knows the equivalents from professional web development; frame things through them (Express → FastAPI, Jest → pytest, ESLint → ruff, Mongoose → Django ORM).
- **Depth over features.** New ideas go into Tier 4 of [docs/scope.md](docs/scope.md), not into the current work.
- **Frame it correctly.** It's a market intelligence platform, not a stock predictor. Never produce buy/sell advice.

## Engineering rules

- Python 3.12. Package source lives in `src/marketscope/` ([ADR-0004](docs/adr/0004-repository-layout.md)).
- Logic lives in framework-free `marketscope.core` and `marketscope.assistant`. Django (`web/`) and FastAPI (`marketscope.api`) are thin layers; follow the [import rules](docs/architecture.md#import-rules).
- Build plain functions first, then wrap them in frameworks (functions → LangChain tools → agent).
- Each change meets the [production-standards](docs/production-standards.md) items for its milestone.
- No secrets in code, logs or commits. Config comes from environment variables, and every new one goes into `.env.example`.
- Every external call (HTTP, LLM, data provider) has a timeout and error handling.
- Tests never hit the network; use recorded fixtures.
- ML: time-based splits only, never a random shuffle of time-series data. Fit scalers and encoders on training data only. Always compare against a naive baseline.
- Don't add Node.js or Next.js; that's the owner's explicit choice.
- **Commits:** the owner commits their own work. Don't commit or push unless asked. Messages follow Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`, `test:`, `refactor:`).

## When you finish a session

Update [docs/HANDOFF.md](docs/HANDOFF.md) following its [§14 checklist](docs/HANDOFF.md#14-keeping-this-file-current):
- status table
- Done / In progress / Next
- decisions, risks and issues
- a dated session-log entry

Record any decision that was made in [docs/adr/](docs/adr/README.md).

## Commands

Run from the repository root with Python 3.12. Windows PowerShell (no activation required):

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -e ".[dev]"
.venv\Scripts\python.exe -m pre_commit install
.venv\Scripts\python.exe -m ruff check .
.venv\Scripts\python.exe -m ruff format --check .
.venv\Scripts\python.exe -m mypy
.venv\Scripts\python.exe -m pytest --cov --cov-report=term-missing
.venv\Scripts\python.exe -m pre_commit run --all-files
.venv\Scripts\python.exe -m pip_audit --local --skip-editable --timeout 30
.venv\Scripts\python.exe -m build
.venv\Scripts\python.exe -m marketscope.main
```

For Linux/macOS use `python3.12 -m venv .venv` and `.venv/bin/python`. Database: copy `.env.example` to `.env`, set a local password, start Docker Desktop, then `docker compose up -d --wait --wait-timeout 120`. Stop with `docker compose down`; the volume is retained. Full setup and database verification are in [README.md](README.md#development-setup-windows-powershell). The only runnable app is still the course exercise; the test checks installed-package execution. Tests never need a database or network; the dependency audit and initial tool installation do.
