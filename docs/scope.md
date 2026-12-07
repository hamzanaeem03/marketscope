# Scope & Features

This document defines what MarketScope includes, what it deliberately excludes, and every feature by priority tier. **Scope is fixed.** New ideas go into Tier 4 (see [Changing scope](#changing-scope)).

Based on the original scope document, updated 2026-11-26 ([changes](#changes-from-the-original-scope-document)).

## Product summary

MarketScope is a market intelligence system for a fixed list of supported stocks. It does five things:

- ingests news and price data
- evaluates ML, NLP and deep learning models on that data
- answers grounded, cited questions about a stock
- explains what its own models predicted and why
- serves all of this through a production-style API and web app

It is an educational and portfolio project. It does not give financial advice.

## Supported tickers

The list is fixed (decision D4, 2026-11-26). Changing it is a scope change; see [Changing scope](#changing-scope).

| Ticker | Company | Sector | Why it's in the set |
|---|---|---|---|
| AAPL | Apple | Technology | Steady, heavy news coverage. Already used in the course exercise. |
| MSFT | Microsoft | Technology | Software and cloud; large and relatively stable. |
| NVDA | NVIDIA | Technology | Volatile, driven by the AI news cycle. |
| TSLA | Tesla | Consumer discretionary | One of the most-covered and most volatile large caps. Lots of opinion-heavy news makes it a hard, useful test for sentiment. |
| JPM | JPMorgan Chase | Financials | Moves with interest rates and the wider economy rather than product news. Stops the set from being five tech stocks that move together. |

All five are large and heavily traded, with long price histories and wide free news coverage.

## Questions it answers

- "What happened with AAPL this week, and which articles say so?"
- "What's the recent news sentiment around MSFT?"
- "What does the model predict for NVDA, and how reliable is that model?"
- "Give me a daily brief for my watchlist."

Questions it refuses to answer as advice: "Should I buy X?" It answers with information and the disclaimer, never a recommendation.

## In scope

**Data & pipeline**
- News ingestion for the [supported tickers](#supported-tickers) from RSS feeds ([ADR-0005](adr/0005-news-from-rss-feeds.md))
- Historical price ingestion behind a provider interface (yfinance first)
- Cleaning, deduplication, alignment of news to trading days, merge by date
- Features: returns, rolling averages, rolling volatility
- Config-driven pipeline; one command rebuilds everything from raw data

**Modelling**
- One classical ML model: an up/down direction classifier with a time-based split, compared against a naive baseline
- One NLP sentiment pipeline (TF-IDF baseline), integrated as a model feature
- One deep learning model: an LSTM on price sequences, compared with the classifier on the same test period
- A model card for every model, with limitations and a not-financial-advice disclaimer
- Saved, versioned model artifacts, loaded (not retrained) when serving

**AI layer**
- Article embeddings in a vector store (pgvector, [ADR-0003](adr/0003-storage-raw-files-and-postgres-pgvector.md))
- Retrieval-augmented answers with enforced source citations
- A "not enough information" fallback instead of ungrounded answers
- One agent with 4 read-only tools: `get_latest_news`, `get_sentiment_summary`, `get_model_prediction`, `generate_daily_brief`

**Product web app** ([ADR-0002](adr/0002-django-and-fastapi.md))
- Django app with user accounts, a per-user watchlist chosen from the supported tickers, ticker pages (headlines, sentiment, prediction), "Ask MarketScope", and an admin panel for staff

**API**
- FastAPI service: `/v1/ask`, `/v1/news/{ticker}`, `/v1/sentiment/{ticker}`, `/v1/predict/{ticker}`
- Pydantic schemas, async I/O, authentication, rate limits, consistent errors (never a raw 500), OpenAPI docs

**Engineering**
- The quality bar in [production-standards.md](production-standards.md)
- pytest suite, lint and type checks in CI, Docker Compose for the full stack
- README, architecture docs, decision records, demo video

## Out of scope

Each of these was cut deliberately; none is an oversight.

- Trading, brokerage, order execution, or buy/sell recommendations
- Multi-tenancy, organisations or fine-grained roles. Scope is user accounts plus staff admin only.
- User-added arbitrary tickers. A fixed supported list keeps ingestion and storage bounded.
- Real-time or streaming price data. Scheduled batch ingestion is enough.
- Fine-tuning any model
- Storing or redistributing full article text
- Node.js / Next.js, by the owner's choice: the project explores the Python web stack
- Kubernetes. Docker Compose plus a hosting platform is the right size.

## Feature tiers

### Tier 1: Must-have (this *is* the project)

- [ ] `NewsArticle`, `NewsFetcher` (RSS), `NewsRepository` with dedup; daily scheduled collection
- [ ] Price ingestion behind a provider interface, merged with news by trading day
- [ ] Features: returns, rolling averages, rolling volatility
- [ ] Reproducible, config-driven pipeline entry point
- [ ] EDA notebook + written findings
- [ ] Direction classifier: time-based split, baseline comparison, model card
- [ ] TF-IDF sentiment, integrated as a feature and re-evaluated
- [ ] LSTM: training curves, comparison with the classifier, model card
- [ ] Article embeddings + vector search
- [ ] RAG answers with enforced citations
- [ ] Agent with at least 3 tools (plain functions first)
- [ ] API: `/ask`, `/news`, `/sentiment`, `/predict` with Pydantic schemas and authentication
- [ ] Web app v0: accounts, watchlist, ticker pages
- [ ] pytest suite covering pipeline, models and agent tools, running in CI
- [ ] README with setup instructions that work on a fresh clone

### Tier 2: Production-level differentiators

- [ ] RAG "not enough information" guardrail
- [ ] 4th agent tool: `generate_daily_brief`
- [ ] Structured logging everywhere (no print statements)
- [ ] Graceful error handling: never a raw 500
- [ ] Config for tickers, date ranges and model parameters
- [ ] Docker Compose bringing up the full stack
- [ ] CI: lint, type-check, tests and security scans on every push
- [ ] `architecture.md` + ADRs for key decisions
- [ ] Rate limiting on the API *(moved up from Tier 3)*
- [ ] Per-call LLM tracing: tokens, cost, latency *(restored from the earlier roadmap)*
- [ ] Accessibility baseline, WCAG 2.2 AA *(new)*
- [ ] Threat model for the LLM layer *(new)*

### Tier 3: Flagship polish

- [ ] Demo video (3–5 min)
- [ ] Deployed live instance (fallback: local Docker Compose + screenshots)
- [ ] Load test with published latency numbers
- [ ] Metrics view: request volume, error rate, latency
- [ ] Per-user API keys for third-party API access

### Tier 4: Stretch (only after Tiers 1–3 are done and demoable)

- [ ] MLflow experiment tracking
- [ ] Second DL model (CNN on candlestick chart images)
- [ ] n8n workflows, e.g. an emailed daily brief; revisit once the course teaches n8n
- [ ] Multi-agent collaboration (separate research/analysis/report agents)
- [ ] Fine-tuned finance-specific sentiment model
- [ ] Streaming / real-time prices

## Non-negotiables (never cut)

These are cheap in hours and expensive in credibility if missing:

- A model card for every model
- Time-based splits and no data leakage
- Enforced citations in RAG answers
- Tests running in CI
- Secrets never committed or logged
- The not-financial-advice framing

## If time runs short

1. **Protect** M7 (deep learning), M8 (RAG) and M10 (API). These prove the most.
2. **Cut in this order:**
   - Tier 4
   - Tier 3: deployment falls back to local Compose + screenshots
   - The Django web app: fall back to FastAPI + Swagger UI (ADR-0002 fallback)
3. **Never cut** the non-negotiables above.
4. A finished `core` alone (through M7) is still a presentable data science project. That's a fallback, not a failure.

## Changing scope

When a new idea comes up mid-project, write it into Tier 4 and keep going. Changing anything above Tier 4 needs a dated line in the [HANDOFF session log](HANDOFF.md#15-session-log) explaining why.

## Changes from the original scope document

Changes made 2026-11-26:

- **Django web app and user accounts are now in scope.** Previously out of scope or Tier 3. Decided in ADR-0002.
- **pgvector replaces FAISS** as the vector store. Decided in ADR-0003.
- **Celery + Redis replace the cron-style `run_daily` script** for scheduling. Decided in ADR-0002.
- **The five tickers are named:** AAPL, MSFT, NVDA, TSLA, JPM.
- **The Next.js frontend idea from the planning conversations is dropped.**
- **The fixed supported-ticker list is now explicit**, and user-added tickers are out of scope.
- **Tier 2 additions:** rate limiting moves up from Tier 3; LLM call tracing, the accessibility baseline and the LLM threat model are added.
- **`NewsArticle` stores a short summary instead of the full article text**, for licensing reasons.
- **[production-standards.md](production-standards.md) is added** as the quality bar for every tier.
