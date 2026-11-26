# MarketScope

AI-powered market intelligence platform built as a long-term learning and portfolio project.

MarketScope collects news and price data for five stocks (AAPL, MSFT, NVDA, TSLA, JPM), analyses it with machine learning, NLP and deep learning models, and answers questions through an AI assistant that cites its sources. It combines data engineering, data science, generative AI, retrieval-augmented generation (RAG), agentic AI, and production web/API engineering in one end-to-end system.

## Project Status

🚧 **Early development: setup and planning (milestone M0).**

The project is being developed incrementally alongside an AI & Data Science course. Features are added as the corresponding concepts are learned and practiced. For exactly what's done, in progress and next, see **[docs/HANDOFF.md](docs/HANDOFF.md)**.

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

Planned. The reasons for each choice are in [docs/adr/](docs/adr/README.md).

* **Data & ML:** Python, NumPy, Pandas, Matplotlib, Seaborn, scikit-learn, TensorFlow / Keras
* **Data sources:** RSS news feeds, yfinance prices
* **NLP & AI:** TF-IDF sentiment, OpenAI API, embeddings, LangChain
* **Product & API:** Django, FastAPI, Pydantic, Bootstrap, HTMX
* **Data stores:** PostgreSQL with pgvector, Redis
* **Engineering:** pytest, ruff, mypy, Docker, GitHub Actions, Celery

## Project Structure

Today the repository holds the package skeleton and the documentation. The planned layout ([ADR-0004](docs/adr/0004-repository-layout.md)):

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
