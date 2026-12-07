# Architecture

> **Status: accepted target design, mostly not built yet.** It follows [ADR-0002](adr/0002-django-and-fastapi.md), [ADR-0003](adr/0003-storage-raw-files-and-postgres-pgvector.md), [ADR-0004](adr/0004-repository-layout.md) and [ADR-0005](adr/0005-news-from-rss-feeds.md), all accepted 2026-11-26. See [Current state](#current-state) for what exists today.

## Current state

As of 2026-12-07 there is one installable Python package, `src/marketscope/`, which contains a course exercise and empty package placeholders. M0 adds development tools, packaging checks, CI configuration and a local PostgreSQL + pgvector Compose service ([ADR-0006](adr/0006-development-tooling.md)). There are no product services or collected data yet. Current verification and remaining setup work are tracked in [HANDOFF.md](HANDOFF.md).

## Target overview

```text
 Browser
    │ HTTPS
    ▼
 web/  (Django) ─────── internal HTTP + service token ──────► marketscope.api  (FastAPI)
 accounts, sessions, watchlists,                              /v1/ask   /v1/predict
 pages, staff admin                                           /v1/sentiment  /v1/news
    │                                                                 │
    │ imports                                                         │ imports
    ▼                                                                 ▼
 marketscope.core  ◄──────────────── imports ──────────────── marketscope.assistant
 ingestion, cleaning, features,                               LLM client, retrieval,
 models, evaluation                                           RAG, agent tools
    │                                                                 │
    ▼                                                                 ▼
 ┌──────────────────────────────────────────────────────────────────────────┐
 │  PostgreSQL + pgvector     ·     data/raw/ (files)     ·     Redis       │
 └──────────────────────────────────────────────────────────────────────────┘
    ▲
    │ scheduled jobs: ingestion, predictions, embeddings
 Celery worker + scheduler  (runs marketscope.core)

 External services: RSS news feeds · price provider (yfinance) · LLM provider (OpenAI)
```

**Design idea:** all logic lives in two framework-free packages, `core` and `assistant`. Django and FastAPI are thin layers on top. That keeps the logic testable without a web server, lets either framework be replaced, and lets the compute-heavy model/LLM service scale independently of the web app.

## Components

| Component | Responsibility | Must not |
|---|---|---|
| `marketscope.core` | Fetch news and prices; raw storage; cleaning; features; train, evaluate and load models | Import Django, FastAPI, LangChain or `assistant` |
| `marketscope.assistant` | LLM client; embeddings and retrieval; RAG with citations; the agent and its tools | Give tools side effects; trust article text as instructions |
| `marketscope.api` (FastAPI) | HTTP layer for models and AI: auth, validation, rate limits, error mapping | Contain business logic; train models during a request |
| `web/` (Django) | Accounts, sessions, watchlists, pages, staff admin; defines Celery tasks | Contain business logic; call the LLM directly |
| Celery worker + scheduler | Scheduled ingestion, batch predictions, embedding updates | Run inside web requests |
| PostgreSQL + pgvector | Users, tickers, articles, prices, features, predictions, embeddings | — |
| `data/raw/` | Source data exactly as fetched; the rebuild source of truth | Be edited in place; be committed to git |
| Redis | Celery broker, cache, rate-limit counters | Hold the only copy of anything |

### Import rules

- `core` imports nothing from `assistant`, `api` or `web`.
- `assistant` may import `core`.
- `api` imports `core` and `assistant`.
- `web` imports `core` and talks to `api` over HTTP. It doesn't import `assistant`.

These can be enforced automatically later, e.g. with import-linter in CI.

## Key flows

**Daily ingestion**
1. The scheduler triggers the worker.
2. `core` fetchers pull RSS feeds and prices.
3. Raw responses are saved under `data/raw/`.
4. Cleaned, deduplicated rows are written to PostgreSQL.
5. From M5: features and predictions are computed. From M8: embeddings for new articles.

**Viewing a ticker page**
1. Browser → Django view.
2. The view reads articles and the latest *precomputed* prediction from PostgreSQL.
3. The page is rendered on the server. No model runs during the request.

**Asking a question**
1. Browser → Django → FastAPI `/v1/ask`.
2. The agent chooses tools, which call `core` functions and pgvector retrieval.
3. The LLM writes an answer that must cite the retrieved articles.
4. Django renders the answer as escaped text with source links.
5. If retrieval is weak, the answer is an explicit "not enough information".

## Storage

The storage design is set out in [ADR-0003](adr/0003-storage-raw-files-and-postgres-pgvector.md).

- **Raw zone:** `data/raw/news/` and `data/raw/prices/` hold data exactly as fetched. It is never modified, so the whole pipeline can be rebuilt from it.
- **Serving store:** PostgreSQL holds clean, queryable data for the apps.
- **Vectors:** pgvector stores article embeddings in the same database, so vector search can be filtered by ticker and date in SQL.
- **Model artifacts:** versioned files (e.g. `models/direction_classifier/v1/`) are written by training and loaded at API startup.

## Cross-cutting concerns

| Concern | Approach |
|---|---|
| Configuration | Environment variables → a typed settings object. Every variable is listed in `.env.example`; there's no config in code. |
| Logging | Structured (JSON) logs. One request ID flows from Django through FastAPI. Secrets and personal data are never logged. |
| Errors | `core` raises specific exceptions (`FetchError`, `RateLimitError`, …). `api` and `web` turn them into user-safe responses with a consistent error body, and never show stack traces to clients. |
| Auth | Browser ↔ Django: session cookies (HttpOnly, Secure, SameSite) + CSRF. Django → FastAPI: a short-lived signed service token. Third-party API keys (Tier 3) are stored hashed, with per-key rate limits. |
| Caching | The worker precomputes daily outputs (predictions, sentiment). Redis caches hot reads. |
| Secrets | Environment variables locally; the platform's secret store in deployment. The LLM provider account has a spending cap. |

Full checklist: [production-standards.md](production-standards.md).

## Deployment

| Service | Process | Notes |
|---|---|---|
| `web` | Django (gunicorn) | Stateless; scale horizontally |
| `api` | FastAPI (uvicorn) | Stateless; scales independently of `web` |
| `worker` | Celery worker | Background jobs |
| `scheduler` | Celery beat | Exactly one instance |
| `db` | PostgreSQL + pgvector | Persistent volume; backups |
| `redis` | Redis | Broker and cache |

**Local:** Docker Compose runs everything. **Live demo (Tier 3):** a managed hosting platform, e.g. Render, Railway or Fly.io. No Kubernetes; it's unjustified at this scale.

## Repository layout

The layout below is set by [ADR-0004](adr/0004-repository-layout.md).

```text
marketscope/
├── src/marketscope/
│   ├── core/          # framework-free: ingestion, storage, features, models, evaluation
│   ├── assistant/     # framework-free: LLM client, retrieval, RAG, agent tools
│   └── api/           # FastAPI app (thin)
├── web/               # Django project (thin): accounts, pages, admin, Celery tasks
├── tests/             # mirrors src/ and web/
├── notebooks/         # EDA and experiments, not production code
├── reports/           # model cards, EDA findings
├── models/            # versioned model artifacts (git policy decided in M5)
├── data/              # raw/ and processed/ (ignored by git)
├── docs/              # this documentation
├── docker-compose.yml
└── pyproject.toml
```

## Open design questions

| ID | Question | Leaning | Decide in |
|---|---|---|---|
| O1 | Who owns the database schema? | Django migrations own the whole schema (one migration system); FastAPI reads with SQLAlchemy/psycopg | M2 |
| O2 | How do streamed answers reach the browser? | Proxy through Django, or the browser calls FastAPI directly with a short-lived token | M10 |
| O3 | Where do model artifacts live in deployment? | Baked into the API image vs object storage | M10–M11 |
| O4 | How is news aligned to trading days? | News after US market close (16:00 ET) counts toward the next session; store timestamps in UTC | M3 |
