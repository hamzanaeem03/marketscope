# Roadmap

This file lists MarketScope's milestones, in the order the course teaches their underlying topics. It holds **what each milestone contains**. Current status lives in [HANDOFF §3](HANDOFF.md#3-status-at-a-glance).

- **Pace follows the course, not the calendar.** A milestone starts once its topics are unlocked ([HANDOFF §10](HANDOFF.md#10-learning-gates)). The original plan targeted 8 months; expect it to run longer ([R2](HANDOFF.md#9-risks)).
- **Production practices are part of every milestone**, not saved for the end. A milestone isn't done until the [production-standards](production-standards.md) items tagged with its number are done.
- **Every week ends with at least one commit.**

## Course mapping

The instructor teaches Django right after Python, before NumPy/Pandas. The order after Django isn't confirmed yet (decision D8), so M3 onward may be re-sequenced.

| Taught | Course phase | Gate | Milestone | Course project as a MarketScope piece (D6) |
|---|---|---|---|---|
| 1st | Python for Data Science | 🟢 | M1 | Python challenges (completed) |
| 2nd | Django for AI projects | 🟡 now | M2 | "Web interface for DS output" → MarketScope web app |
| TBC | NumPy & Pandas | 🔴 | M3 | "Data analysis on a real-world dataset" → price + news dataset |
| TBC | Data visualization | 🔴 | M4 | "Visualization dashboard" → EDA report |
| TBC | Machine learning | 🔴 | M5 | "Binary classifier or regressor" → direction classifier |
| TBC | NLP | 🔴 | M6 | "Tweet or review classification" → headline sentiment |
| TBC | Deep learning | 🔴 | M7 | "DL model for an image/text task" → LSTM (⚠ D9: prices are neither) |
| TBC | Generative AI | 🔴 | M8 | "AI assistant / GenAI demo" → RAG assistant |
| TBC | Agentic AI | 🔴 | M9 | "Agent-based PDF reader or planner" → MarketScope agent |
| TBC | FastAPI | 🔴 | M10 | "Deploy a classifier with FastAPI" → model & AI API |
| TBC | Career & portfolio | 🔴 | M11 | Portfolio → MarketScope itself |

The instructor also announced extra topics: HTML/CSS/Bootstrap (used in M2) and n8n (Tier 4 for MarketScope).

## Self-study topics

The course doesn't cover these topics. Each is learned in the weekly review slot just before the milestone that needs it.

| Topic | Needed in | Notes |
|---|---|---|
| pytest, ruff, mypy, pre-commit, GitHub Actions, Docker Compose | M0 | Owner knows the JS equivalents (Jest, ESLint, CI, Docker) |
| HTTP requests, RSS parsing | M1 | |
| Logging, settings from environment variables | M1 | |
| Celery + Redis | M2 | Scheduled ingestion |
| Time-series splits, look-ahead leakage | M5 | The course teaches random splits, which are wrong for time series |
| Embeddings, pgvector, retrieval, RAG evaluation | M8 | The course's GenAI phase stops at prompting and the OpenAI API |
| Prompt injection, OWASP Top 10 for LLM apps | M8 | |
| Service authentication, API keys, rate limiting | M10 | |
| Load testing | M11 | |

---

## M0 — Setup & tooling

**Gate:** none (tooling). **Goal:** a repo where every later commit is automatically linted, type-checked, tested and secret-scanned.

- [x] Repository, package skeleton, README, `.gitignore`
- [x] Documentation set (`docs/`, `AGENTS.md`) created
- [ ] Documentation reviewed by the owner
- [x] Owner decisions D1–D5: ADR-0002 to ADR-0005 accepted, tickers named in [scope.md](scope.md#supported-tickers)
- [x] Recreate `.venv` (K1)
- [x] `pyproject.toml`: metadata, dependencies, dev extras; editable install (K2)
- [x] ruff (lint + format), mypy, pytest + coverage configured
- [x] pre-commit: ruff, secret scanning (gitleaks), file-hygiene hooks
- [x] GitHub Actions: lint, type-check, test and dependency audit configured for every push/PR
- [x] Dependabot configured; GitHub secret scanning and push protection verified enabled on 2026-12-07
- [x] `LICENSE` (MIT) (K5)
- [x] `.env.example` + `!.env.example` in `.gitignore` (K4)
- [x] Folder skeleton per ADR-0004, `.gitkeep` in empty folders (K3)
- [x] `docker-compose.yml` with PostgreSQL + pgvector for local development
- [x] Fill in the "Commands" section of `AGENTS.md`
- [x] Owner committed and pushed the M0 changes via PR #2; hosted CI verified green on `main` at `34b2585`

**Done when:** a fresh clone can be set up by following the README, and CI is green on `main`.

## M1 — News ingestion foundation

**Gate:** Python 🟢. Self-study: HTTP/RSS, logging. **Goal:** collect, dedupe, store and reload news for the supported tickers, every day and without supervision.

- [ ] Supported-ticker list (AAPL, MSFT, NVDA, TSLA, JPM) in configuration
- [ ] `NewsArticle`: ticker, headline, source, url, published_at (UTC), summary. No full article text. Decide how one article relates to several tickers ([ADR-0005](adr/0005-news-from-rss-feeds.md)).
- [ ] `NewsFetcher`: interface + RSS implementation ([ADR-0005](adr/0005-news-from-rss-feeds.md)); timeout, retries, custom exceptions (`FetchError`, `RateLimitError`)
- [ ] `NewsRepository`: save/load raw JSON under `data/raw/news/`; dedupe by normalised URL
- [ ] CLI: fetch one or all tickers and print headlines (replaces the course exercise in `main.py`, K6)
- [ ] Structured logging instead of print
- [ ] Collection entry point, run several times a day with Windows Task Scheduler until Celery arrives in M2 (R9)
- [ ] Tests using recorded RSS fixtures (no network in tests)
- [ ] Backup for `data/raw/` (R7)
- [ ] Sources table: each feed and its terms of use (R4)

**Done when:** one command fetches, dedupes, stores and reloads news for all supported tickers; it runs daily without intervention; tests pass in CI.

## M2 — Web app v0 (Django)

**Gate:** Django 🟡, HTML/CSS 🟢. **Depends on:** M1 data (or fixtures, R6). **Goal:** a signed-in user picks tickers and reads the collected headlines.

- [ ] Django project in `web/` on PostgreSQL; separate dev/prod settings; secrets from the environment
- [ ] Models + migrations: `Ticker` (supported list), `Article`; admin for staff only
- [ ] Idempotent management command that imports collected news from `data/raw/` into PostgreSQL
- [ ] Accounts with Django auth (Argon2 hashing); per-user watchlist from the supported tickers
- [ ] Pages: watchlist; ticker detail with latest headlines (source, date, link). Templates + Bootstrap, semantic HTML.
- [ ] Security baseline: [production-standards](production-standards.md) items tagged M2
- [ ] Accessibility baseline + automated axe check in CI
- [ ] Celery + Redis: daily ingestion becomes a scheduled task
- [ ] Tests for models, views and the import command
- [ ] Decide schema ownership ([architecture O1](architecture.md#open-design-questions)) and record it as an ADR

**Done when:** the user flow works end-to-end under Docker Compose, CI is green and the accessibility check passes.

## M3 — Price data & pipeline

**Gate:** NumPy & Pandas 🔴. **Goal:** one command rebuilds a clean, feature-engineered dataset from raw data.

- [ ] `PriceProvider` interface + yfinance implementation; raw prices cached under `data/raw/prices/`
- [ ] Cleaning: trading-day calendar, missing days and duplicates, each handled explicitly and documented (no blind `dropna()`)
- [ ] Align news to trading days: news after market close counts toward the next session ([architecture O4](architecture.md#open-design-questions))
- [ ] Merge news and prices by trading day
- [ ] Features: daily returns, 5/20-day rolling averages, rolling volatility
- [ ] Pipeline entry point `python -m marketscope.core.pipeline`; tickers, dates and parameters from config
- [ ] Validation checks on pipeline outputs (schema, ranges, nulls)
- [ ] Tests; coverage gate on `core`

**Done when:** deleting the processed data and re-running the pipeline reproduces it exactly.

## M4 — Exploratory analysis

**Gate:** Visualization 🔴.

- [ ] `notebooks/eda.ipynb`: return distributions, price vs news volume, feature correlations, time-based views
- [ ] `reports/eda_findings.md`: 3–4 findings, one plain-English paragraph each
- [ ] Charts follow the accessibility rules: text summary, table alternative, no colour-only meaning

**Done when:** the findings are written down and the owner can explain each one out loud.

## M5 — Direction classifier

**Gate:** Machine learning 🔴. Self-study: time-series splits. **Goal:** one properly evaluated up/down classifier.

- [ ] Time-based train/validation/test split, with the reasoning written in docstrings
- [ ] Naive baseline to beat (majority class)
- [ ] Logistic regression first, then a decision tree, compared against each other and the baseline
- [ ] Confusion matrix, precision, recall and F1, plus a written explanation of why those metrics
- [ ] Model card `reports/model_card_direction_classifier.md`; versioned artifact
- [ ] ADR recording the split strategy

**Done when:** the owner can explain exactly how the split prevents leakage and how the model compares with the baseline.

## M6 — News sentiment

**Gate:** NLP 🔴.

- [ ] Headline preprocessing (cleaning, tokenising)
- [ ] TF-IDF sentiment baseline: either train on a labelled financial-sentence dataset (e.g. Financial PhraseBank), or start with a lexicon scorer. Then apply it to the collected headlines.
- [ ] Daily sentiment per ticker as a pipeline feature
- [ ] Re-run the M5 evaluation with sentiment included and document whether it helped. A documented "no" is a valid result.

**Done when:** sentiment is part of the pipeline and its effect is measured and written up.

## M7 — LSTM model (completes `core`)

**Gate:** Deep learning 🔴.

- [ ] Windowed sequences (e.g. 30 days → next day); scaler fit on training data only
- [ ] Keras Sequential LSTM; training/validation loss curves; explicit overfitting checks
- [ ] Comparison with M5 on the same test period, written up honestly. The LSTM isn't automatically better.
- [ ] Model card `reports/model_card_lstm.md`; versioned artifact
- [ ] Pipeline still reproduces everything; tag `core-v1`

**Done when:** `core` is feature-complete and tagged.

## M8 — RAG with citations

**Gate:** Generative AI 🔴. Self-study: embeddings, pgvector, RAG, prompt injection.

- [ ] Chunk and embed articles; store the vectors in pgvector
- [ ] Retrieve top-k for a question, filtered by ticker and date; check relevance manually
- [ ] Generate answers with enforced citations: every claim points to a source article
- [ ] "Not enough information" fallback when retrieval is weak
- [ ] Prompt-injection defences: article text treated as data, LLM output escaped when displayed
- [ ] Per-call LLM tracing: tokens, cost, latency
- [ ] RAG evaluation set (questions → expected sources), run in CI
- [ ] `docs/threat-model.md`

**Done when:** a question returns a cited, grounded answer, or an honest "not enough information".

## M9 — Agent

**Gate:** Agentic AI 🔴.

- [ ] Plain functions first: `get_latest_news`, `get_sentiment_summary`, `get_model_prediction` (loads saved models), `generate_daily_brief`
- [ ] Wrap them as LangChain tools; a single agent picks tools based on the question
- [ ] Every tool read-only, with validated arguments
- [ ] Test on 8–10 varied questions; fix tool-selection mistakes

**Done when:** the agent answers questions by calling into `core`, so the "two disciplines, one product" story works end-to-end.

## M10 — Model & AI API

**Gate:** FastAPI 🔴. Self-study: service authentication, rate limiting.

- [ ] Endpoints `/v1/ask`, `/v1/news/{ticker}`, `/v1/sentiment/{ticker}`, `/v1/predict/{ticker}` with Pydantic schemas
- [ ] Models loaded at startup; daily outputs precomputed/cached; async for LLM and I/O
- [ ] Auth: service token from Django; optional per-user API keys (Tier 3)
- [ ] Rate limits; consistent error schema; never a raw 500
- [ ] `/health` and `/ready` endpoints
- [ ] Web app uses the API: predictions and "Ask MarketScope" on ticker pages
- [ ] Clean OpenAPI docs

**Done when:** the web app and the Swagger UI both work against the API, and CI is green.

## M11 — Hardening & launch

**Gate:** Career phase + self-study.

- [ ] Docker Compose brings up web, api, worker, scheduler, db and redis
- [ ] CI builds images and runs security scans and accessibility checks
- [ ] Load test; publish p50/p95 latency in the README
- [ ] Security review (OWASP Top 10 + LLM Top 10); accessibility audit (WCAG 2.2 AA: keyboard and screen reader)
- [ ] Deploy (Tier 3), or fall back to local Compose + screenshots
- [ ] Final README and `architecture.md`; demo video (3–5 min)

**Done when:** someone can clone and run it (or visit it), and every claim in the README has evidence behind it.
