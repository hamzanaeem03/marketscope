# MarketScope — Handoff

> **Read this first.** This is the single source of truth for the project's **current state**: what MarketScope is, what's done, what's in progress, what's next and what's still undecided. It's written so that a person or an AI assistant with no prior context can pick up the work.
>
> **Last updated:** 2026-11-26 · **Stage:** M0 — Setup & tooling (in progress) · **Next coding milestone:** M1 — News ingestion

---

## 1. TL;DR

- **What:** a market intelligence platform for a small, fixed list of stocks. It collects news and prices, analyses them with ML, NLP and deep learning models, and answers questions through an AI assistant that cites its sources. It is **not** a trading tool and gives no buy/sell advice.
- **Where we are:** planning is done and consolidated into `docs/`. The stack, storage, layout, news source and tickers are decided ([ADR index](adr/README.md)). The code is a skeleton: one Python package containing a course exercise. No product features exist yet.
- **Working on now:** M0, the repo tooling.
- **Next action:** the M0 setup session, then M1's first task: `NewsArticle` + `NewsFetcher`.
- **Supported tickers:** AAPL, MSFT, NVDA, TSLA, JPM ([scope.md](scope.md#supported-tickers)).
- **Biggest risk:** news history only builds up from the day collection starts, so daily collection should begin as early as possible ([R1](#9-risks)).

## 2. What MarketScope is

MarketScope ingests news and price data for a fixed list of supported tickers. It cleans the data and engineers features, then evaluates ML/NLP/DL models on it. An AI layer on top answers grounded, cited questions and explains what the models predicted and why.

| Part | Contains | Demonstrates |
|---|---|---|
| `marketscope.core` | Ingestion, cleaning, features, ML/NLP/DL models, evaluation | Data science |
| `marketscope.assistant` + `marketscope.api` | RAG over collected news, a tool-using agent, the model & AI API | AI engineering |
| `web/` | The product web app: accounts, watchlists, pages | Full-stack product engineering |

Ground rules:
- **Positioning:** "market intelligence platform", never "AI stock predictor". Predictions are exploratory model outputs, shown with a model card and a not-financial-advice disclaimer.
- **Built alongside a weekend AI & Data Science course.** A feature is added only after its concept has been covered (the *learning gate*, [§10](#10-learning-gates)).
- **Target quality is production-grade:** security, privacy, accessibility, scalability, reliability. See [production-standards.md](production-standards.md).
- **Part-time, a few hours a week.** The owner is an experienced web developer (JavaScript stack) who is new to Python data science and ML. Explain DS/ML concepts thoroughly; general software engineering needs less explanation.

Details: [scope.md](scope.md) · [architecture.md](architecture.md) · [roadmap.md](roadmap.md)

## 3. Status at a glance

| # | Milestone | Course phase | Status |
|---|---|---|---|
| M0 | Setup & tooling | — | 🔄 In progress |
| M1 | News ingestion foundation | Python (taught) | ⏳ Next |
| M2 | Web app v0 (Django) | Django (being taught) | ⏸ Waiting on M1 data (or fixtures, R6) |
| M3 | Price data & pipeline | NumPy & Pandas | ⬜ Not started |
| M4 | Exploratory analysis | Visualization | ⬜ Not started |
| M5 | Direction classifier | Machine learning | ⬜ Not started |
| M6 | News sentiment | NLP | ⬜ Not started |
| M7 | LSTM model (completes `core`) | Deep learning | ⬜ Not started |
| M8 | RAG with citations | GenAI + self-study | ⬜ Not started |
| M9 | Agent | Agentic AI | ⬜ Not started |
| M10 | Model & AI API | FastAPI | ⬜ Not started |
| M11 | Hardening & launch | Career + self-study | ⬜ Not started |

Legend: ✅ done · 🔄 in progress · ⏳ next · ⏸ blocked/waiting · ⬜ not started. Deliverables per milestone are in [roadmap.md](roadmap.md).

## 4. Done

- **2026-08-11:** repository created with Python package skeleton `src/marketscope/`.
- README with vision, goals and disclaimer.
- `.gitignore` covering Python artefacts, virtualenvs, `.env` files, keys/certificates, `data/raw/` and `data/processed/`.
- `src/marketscope/main.py`: a course exercise that prints a four-line banner. It isn't a product feature and will be replaced in M1.
- **2026-11-26:** planning consolidated into `docs/` (scope, feature tiers, milestones, course mapping, architecture, production standards, ADRs, AI-assistant instructions).
- **2026-11-26:** decisions D1–D5 made:
  - Django + FastAPI ([ADR-0002](adr/0002-django-and-fastapi.md))
  - raw files + PostgreSQL with pgvector ([ADR-0003](adr/0003-storage-raw-files-and-postgres-pgvector.md))
  - `src/` layout ([ADR-0004](adr/0004-repository-layout.md))
  - RSS news ([ADR-0005](adr/0005-news-from-rss-feeds.md))
  - tickers AAPL, MSFT, NVDA, TSLA, JPM ([scope.md](scope.md#supported-tickers))
- Course: the *Python for Data Science* phase is complete.

## 5. In progress

- **Documentation set** (this folder, plus [AGENTS.md](../AGENTS.md)): created 2026-11-26, awaiting the owner's review and first commit.
- **Course:** Django is being taught now. The instructor moved it ahead of NumPy/Pandas.

## 6. Next up (in order)

1. **Owner:** review and commit the documentation set.
2. **M0 setup session:** recreate the venv; add `pyproject.toml` (ruff, mypy, pytest); pre-commit with secret scanning; GitHub Actions CI; `LICENSE`; `.env.example`; folder skeleton; Docker Compose with PostgreSQL + pgvector. Full list in [roadmap.md › M0](roadmap.md#m0--setup--tooling).
3. **M1, task 1:** the `NewsArticle` data class and `NewsFetcher` for RSS feeds. The owner writes the code from requirements and hints, then gets a review.
4. **Start news collection, several times a day,** as soon as the fetcher works ([R1, R9](#9-risks)).
5. **M2 (Django web app v0)**, ideally submitted as the course's Django project (D6).
6. **Owner:** settle D6–D9 in [§7](#7-pending-decisions) when possible; D6 and D9 need the instructor.

## 7. Pending decisions

| ID | Decision | Recommendation | Blocks |
|---|---|---|---|
| D6 | Can course projects be MarketScope pieces? | Ask the instructor. This is the biggest lever on the time budget ([R2](#9-risks)). | M2 timing, all later milestones |
| D7 | Timeline | Accept that the build runs past the course's end. Protect M7, M8 and M10 when cutting. | Planning |
| D8 | Course order after Django | Information needed from the owner. | Sequencing of M3+ |
| D9 | The course's DL project expects an image/text task; the plan uses an LSTM on prices | Ask the instructor. The alternative is applying the LSTM to headline text for the course. | M7 |

D1–D5 were resolved on 2026-11-26 (see [§4](#4-done)).

When a decision is made: remove it here, record it in the relevant ADR or doc, and add a line to the [session log](#15-session-log).

## 8. Known issues

| ID | Issue | Fix | When |
|---|---|---|---|
| K1 | `.venv` was created before the project folder moved, so its activation scripts point at the old location. After activating, `python` may silently resolve to the system Python. | Delete and recreate `.venv`. | M0 |
| K2 | The package isn't installed, so `python -m marketscope.main` fails. Only `python src/marketscope/main.py` works. | `pyproject.toml` + editable install. | M0 |
| K3 | `notebooks/` and `tests/` exist locally but are empty, so git doesn't track them. | Add `.gitkeep` (or real files). | M0 |
| K4 | `.env.*` in `.gitignore` also ignores `.env.example`. | Add `!.env.example`. | M0 |
| K5 | No `LICENSE` file (the plan says MIT). | Add `LICENSE`. | M0 |
| K6 | `main.py` is a course exercise with leftover instruction comments. | Replace with the real CLI. | M1 |

## 9. Risks

| ID | Risk | Impact | Mitigation |
|---|---|---|---|
| R1 | **News history can't be backfilled.** Free feeds only serve recent articles, so history accumulates from the day collection starts. Sentiment (M6) trains on whatever has been collected by then. | High | Run daily collection as soon as the M1 fetcher works. Back up `data/raw/` (R7). |
| R2 | **Time budget.** The original plan budgets about 250–280 project hours. A few hours a week gives roughly 70–140 hours over 8 months, and the production-grade goal adds work. | High | Course projects as MarketScope pieces (D6); accept a longer timeline (D7); keep each piece minimal; cut order in [scope.md](scope.md#if-time-runs-short). |
| R3 | **yfinance is unofficial** and occasionally breaks. Yahoo's data is meant for personal use, which matters for a public deployment. | Medium | Put prices behind a `PriceProvider` interface. Check terms before any public launch and swap providers if needed. |
| R4 | **News source terms and stability.** Feeds change; redistributing article text may breach terms. | Medium | Store headline, link, source, timestamp and short summary only; record each source's terms; keep sources swappable. |
| R5 | **Course order after Django is unknown.** | Medium | Milestones follow the taught order; re-sequence M3+ once known (D8). |
| R6 | **The Django course project may be due before M1 has real data.** | Medium | Build M2 against fixture articles; swap in real data later. |
| R7 | **Raw data isn't in git** (`data/raw/` is ignored, correctly). A lost disk means lost, irreplaceable history. | Medium | Keep a synced backup of `data/raw/` (e.g. a cloud-synced folder). |
| R8 | **Markets are noisy.** Models may barely beat a naive baseline. | Expected | Always compare against a baseline and report honestly. This is why the product is framed as intelligence, not prediction. |
| R9 | **Feeds only hold their latest items.** A busy ticker (TSLA especially) can publish more between two fetches than the feed holds, and the missed articles leave no trace ([ADR-0005](adr/0005-news-from-rss-feeds.md)). | Medium | Fetch several times a day. Log a warning when a fetch shares no articles with the previous one for that feed, because that means a gap. |

## 10. Learning gates

**Rule:** the project uses 🟢 concepts freely, 🟡 concepts with guidance, and never 🔴 concepts. The exception is topics the course never covers: they're unlocked by self-study just before the milestone that needs them (list in [roadmap.md › Self-study](roadmap.md#self-study-topics)).

| Area | Gate | Notes |
|---|---|---|
| Python: syntax, collections, control flow, functions, files, exceptions, OOP | 🟢 | Course phase complete |
| Engineering tooling: Git, CI, Docker, testing, REST/auth concepts, HTML/CSS | 🟢 | Known from professional web development; use the Python equivalents |
| Django | 🟡 | Being taught now |
| Bootstrap, n8n | 🟡 / 🔴 | Announced by the instructor as extra topics; timing unconfirmed. n8n stays Tier 4 for MarketScope |
| NumPy, Pandas, visualization, ML, NLP, DL, GenAI, agents, FastAPI | 🔴 | Not yet taught |

Update this table whenever a class covers something new.

## 11. Running the project today

Only the course exercise runs. From the repo root, on Windows:

```powershell
.venv\Scripts\python.exe src\marketscope\main.py
```

If the venv is broken (K1), recreate it first with `python -m venv .venv`. No tests, dependencies or services exist yet; M0 adds them and records the commands in [AGENTS.md](../AGENTS.md#commands).

## 12. Repository map (today)

```text
marketscope/
├── src/marketscope/
│   ├── __init__.py        # package marker (empty)
│   └── main.py            # course exercise: prints a banner (K6)
├── docs/                  # project documentation — start here (this file)
├── notebooks/  tests/     # empty locally, not tracked yet (K3)
├── AGENTS.md              # instructions for AI coding assistants
├── CLAUDE.md              # imports AGENTS.md for Claude Code
├── README.md
└── .gitignore
```

## 13. Documentation map

| Document | Holds | Update when |
|---|---|---|
| [HANDOFF.md](HANDOFF.md) | Current state, decisions, risks, log | **Every work session** |
| [roadmap.md](roadmap.md) | Milestones, deliverables, course mapping, self-study list | A deliverable completes or the course order changes |
| [scope.md](scope.md) | In/out of scope, feature tiers, cut order | Rarely; log every change here |
| [architecture.md](architecture.md) | Components, data flow, boundaries, deployment | An ADR is accepted or the structure changes |
| [production-standards.md](production-standards.md) | The quality bar, as a tracked checklist | An item is implemented |
| [adr/](adr/README.md) | One record per significant decision | A decision is made; never rewrite accepted ADRs, supersede them |
| [AGENTS.md](../AGENTS.md) | How AI assistants should work here | The working agreement or commands change |

The original planning documents (scope & features, month-by-month plan, earlier portfolio roadmap) and the planning conversations live outside the repo. **This `docs/` folder supersedes them.**

## 14. Keeping this file current

At the end of every work session, whether done by a human or an AI assistant:

1. Update the header (date, stage) and the [§3](#3-status-at-a-glance) status table.
2. Update §4 Done, §5 In progress and §6 Next up.
3. Move resolved decisions out of §7 and into an ADR or the relevant doc; add new issues and risks to §8 and §9.
4. Tick completed items in [roadmap.md](roadmap.md) and [production-standards.md](production-standards.md).
5. Add a dated entry to §15, newest first. Log entries are never edited or deleted.

Keep this file short: detail belongs in the specific doc, linked from here.

## 15. Session log

- **2026-11-26:** Owner decisions recorded:
  - D1–D3 accepted: ADR-0002, ADR-0003 and ADR-0004 set to Accepted.
  - D5: RSS accepted and recorded as ADR-0005.
  - D4: the owner delegated the last two tickers. The assistant picked TSLA (news volume, sentiment signal) and JPM (sector diversity); reasons in scope.md.
  - Added risk R9 (feeds only hold their latest items); M1 now collects several times a day.
  - "Proposed" markers removed from README, AGENTS.md, scope.md and architecture.md.
- **2026-11-26:** Codebase review. Consolidated the planning documents and planning conversations into `docs/`. Recorded the course change (Django taught right after Python). Proposed the stack (ADR-0002, ADR-0003, ADR-0004) and set a production-grade quality bar. Logged known issues K1–K6 and risks R1–R8. README updated to match.
- **2026-08-11:** Repository initialised: package skeleton, README, `.gitignore`, course banner exercise.
