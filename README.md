# MarketScope

AI-powered market intelligence platform built as a long-term learning and portfolio project.

MarketScope collects news and price data for five stocks (AAPL, MSFT, NVDA, TSLA, JPM), analyses it with machine learning, NLP and deep learning models, and answers questions through an AI assistant that cites its sources. It combines data engineering, data science, generative AI, retrieval-augmented generation (RAG), agentic AI, and production web/API engineering in one end-to-end system.

## Project Status

🚧 **Early development: setup and planning (milestone M0).**

The project is being developed incrementally alongside an AI & Data Science course. Features are added as the corresponding concepts are learned and practiced. For exactly what's done, in progress and next, see **[docs/HANDOFF.md](docs/HANDOFF.md)**.

## Development setup (Windows PowerShell)

Install Python **3.12** and Git. Docker Desktop with Linux containers is needed for the local database; the current Python exercise and tests run without it.

From the repository root:

```powershell
python --version  # must show 3.12.x
python -m venv .venv
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -e ".[dev]"
.venv\Scripts\python.exe -m pre_commit install
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

The editable install makes `marketscope` importable while source edits take effect immediately, like developing a linked local package. The `dev` extra installs the development tools. All commands below use the venv directly, so activation isn't required. If you move the repository, recreate `.venv` at its new location and reinstall the tools and hook.

On Linux/macOS, create the venv with `python3.12 -m venv .venv`, replace `.venv\Scripts\python.exe` with `.venv/bin/python`, and use `cp .env.example .env`.

## Development commands

```powershell
# Current course exercise (no news ingestion yet)
.venv\Scripts\python.exe -m marketscope.main

# ESLint / Prettier equivalents
.venv\Scripts\python.exe -m ruff check .
.venv\Scripts\python.exe -m ruff format --check .

# Static type checking
.venv\Scripts\python.exe -m mypy

# Jest equivalent, with coverage
.venv\Scripts\python.exe -m pytest --cov --cov-report=term-missing

# File hygiene, lint, formatting, and the staged-secret hook
.venv\Scripts\python.exe -m pre_commit run --all-files

# Audit installed third-party dependencies (uses the network)
.venv\Scripts\python.exe -m pip_audit --local --skip-editable --timeout 30

# Build a wheel and source distribution
.venv\Scripts\python.exe -m build
```

To apply formatting, run `ruff format .` through the same venv Python. Keep the ruff versions in `pyproject.toml` and `.pre-commit-config.yaml` in sync when updating. The first pre-commit run downloads isolated hook environments, including the Go toolchain if needed for gitleaks. Gitleaks checks **staged changes** at commit time; CI separately scans git history. The tests use no network or database. The initial smoke test runs the installed module from a temporary directory so a missing package install is caught. Coverage currently measures only the exercise; the `core` coverage gate starts in M3.

GitHub Actions runs lint, formatting, types, tests, dependency audits, package builds, file hygiene, secret scanning and a database smoke check. Package checks run on Windows and Linux. Dependabot is configured for weekly Python, Actions and Compose updates. GitHub secret scanning and push protection were verified enabled on 2026-12-07. After the owner pushes these files, check the Actions tab for a successful run before marking M0 complete.

## Local database

Set `POSTGRES_PASSWORD` to your own local password in the ignored `.env` file, then start Docker Desktop and run:

```powershell
docker compose config --quiet
docker compose up -d --wait --wait-timeout 120
docker compose ps
docker compose exec db psql -U marketscope -d marketscope -c "SELECT extversion FROM pg_extension WHERE extname = 'vector';"
docker compose down
```

Compose runs PostgreSQL 17 with pgvector 0.8.7, binds it to `127.0.0.1:5432`, and keeps its data in the `marketscope_postgres_data` Docker volume when stopped. Change `POSTGRES_PORT` in `.env` if 5432 is in use. The initialization script enables pgvector when a **new** database volume is created. If the volume already exists without the extension, run `docker compose exec db psql -U marketscope -d marketscope -c "CREATE EXTENSION IF NOT EXISTS vector;"`.

These commands assume the example database/user names. If you change them, use your configured names with `psql`. PostgreSQL initialization variables apply when the volume is first created; editing the password in `.env` later doesn't change an existing database password. The Python app does not connect to this database yet.

Tool configuration follows the official [ruff documentation](https://docs.astral.sh/ruff/configuration/), [pre-commit documentation](https://pre-commit.com/), [pytest-cov subprocess guidance](https://pytest-cov.readthedocs.io/en/latest/subprocess-support.html), and [pgvector image instructions](https://github.com/pgvector/pgvector#docker).

## Goals

The main goals of MarketScope are to:

* Build a reproducible market and news data pipeline
* Practice real-world data cleaning and feature engineering
* Experiment with classical machine learning models
* Explore NLP-based sentiment analysis
* Compare classical ML approaches with deep learning
* Build a citation-grounded RAG system
* Develop a tool-using AI agent
* Expose AI capabilities through a production-style API and web app
* Meet production standards for security, privacy, accessibility and scalability
* Practice testing, Docker, Git, and CI/CD
* Document the development and learning process

## What It Will Answer

* "What happened with AAPL this week, and which articles say so?"
* "What's the recent news sentiment around MSFT?"
* "What does the model predict for NVDA, and how reliable is that model?"
* "Give me a daily brief for my watchlist."

## Technology

Target stack. M0 sets up development tooling and the local database; application features are still planned. The reasons for each choice are in [docs/adr/](docs/adr/README.md).

* **Data & ML:** Python, NumPy, Pandas, Matplotlib, Seaborn, scikit-learn, TensorFlow / Keras
* **Data sources:** RSS news feeds, yfinance prices
* **NLP & AI:** TF-IDF sentiment, OpenAI API, embeddings, LangChain
* **Product & API:** Django, FastAPI, Pydantic, Bootstrap, HTMX
* **Data stores:** PostgreSQL with pgvector, Redis
* **Engineering:** pytest, ruff, mypy, Docker, GitHub Actions, Celery

## Project Structure

Today the repository holds the installable package skeleton, documentation and M0 tooling. Application directories are placeholders. The target layout ([ADR-0004](docs/adr/0004-repository-layout.md)):

```text
marketscope/
├── src/marketscope/
│   ├── core/          # data ingestion, features, ML/DL models
│   ├── assistant/     # LLM, RAG, agent
│   └── api/           # FastAPI service
├── web/               # Django web app
├── tests/
├── notebooks/
├── reports/           # model cards, analysis write-ups
├── docs/              # documentation (start with docs/HANDOFF.md)
└── README.md
```

## Documentation

| Document | What it covers |
|---|---|
| [docs/HANDOFF.md](docs/HANDOFF.md) | Current state: done, in progress, next, open decisions, risks |
| [docs/scope.md](docs/scope.md) | What's in and out of scope; feature tiers |
| [docs/roadmap.md](docs/roadmap.md) | Milestones and how they map to the course |
| [docs/architecture.md](docs/architecture.md) | System design, components and data flow |
| [docs/production-standards.md](docs/production-standards.md) | Security, privacy, accessibility, scalability and quality bar |
| [docs/adr/](docs/adr/README.md) | Architecture decision records |
| [AGENTS.md](AGENTS.md) | Instructions for AI coding assistants |

## Learning Approach

MarketScope is being built alongside an AI & Data Science course.

New functionality will be introduced only after the underlying concepts have been covered and practiced. The goal is not simply to complete the application, but to understand the reasoning, implementation, and engineering decisions behind each component.

## Development Roadmap

Milestones follow the order the course teaches each topic (details in [docs/roadmap.md](docs/roadmap.md)):

* **M0:** Setup & tooling
* **M1:** News ingestion
* **M2:** Web app v0 (Django)
* **M3:** Price data & pipeline
* **M4:** Exploratory analysis
* **M5:** Direction classifier (machine learning)
* **M6:** News sentiment (NLP)
* **M7:** LSTM model (deep learning)
* **M8:** RAG with citations
* **M9:** Agent
* **M10:** Model & AI API (FastAPI)
* **M11:** Hardening & launch

## Disclaimer

MarketScope is an educational and software engineering project. It is not intended to provide financial advice, investment recommendations, or trading instructions.

## Author

Built as a personal learning and portfolio project.
