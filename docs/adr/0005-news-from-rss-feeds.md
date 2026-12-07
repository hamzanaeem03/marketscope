# ADR-0005: News from RSS feeds

- **Status:** Accepted (owner decision D5)
- **Date:** 2026-11-26

## Context

- M1 needs a news source for the five supported tickers ([scope.md › Supported tickers](../scope.md#supported-tickers)).
- News must be collected daily and kept, because history can't be backfilled later (risk R1).
- The project is meant to run as a public deployment (Tier 3 live demo), so the source's terms have to allow that, not just local development.
- The two realistic options were:
  - a news API such as NewsAPI
  - RSS feeds published by news sites and finance portals
- NewsAPI's free plan has been limited to development use, and its paid plans cost far more than a portfolio project justifies. Check its current terms before relying on this.

## Decision

- **Collect news from public RSS feeds**, starting with per-ticker feeds.
  - The specific feeds are chosen in M1.
  - Each feed and its terms of use are listed in a sources table (roadmap M1, risk R4).
- **Store only** the headline, link, source name, publish time (UTC) and the feed's own short summary. Never store the full article text.
- **Hide the source behind the `NewsFetcher` interface**, so a feed (or a paid API later) can be replaced without touching the rest of `core`.

## Consequences

**Benefits**
- No API key, account or cost, so M1 has no secrets to manage.
- RSS is plain XML over HTTP, which makes it good practice for the HTTP, parsing and error-handling skills M1 is meant to teach.
- Feeds already provide exactly the fields we're allowed to store: headline, link and summary.

**Costs**
- **Feeds only show the latest items.** Each feed holds a fixed number of recent items. A busy ticker such as TSLA can publish more than that between two fetches, and the gap is silent (risk R9).
  - So collection runs several times a day, and deduplication absorbs the overlap between runs.
- **No history.** Collection has to start early (R1).
- **Feeds are unstable.** They change format or disappear without notice. So the fetcher needs:
  - timeouts and error handling
  - tests against recorded fixtures
  - isolation between feeds, so one failing feed doesn't stop the others
- **One article, several tickers.** The same article can appear in several tickers' feeds. M1's data model has to decide how one article relates to more than one ticker, because it affects deduplication.
- **Terms differ per feed,** and some restrict commercial use or redistribution. Each source's terms are recorded before the source is used (R4).

## Alternatives considered

- **NewsAPI, free plan.** Clean JSON and keyword search, but the free plan is limited to development use, so it can't back a public deployment.
- **Paid news APIs.** They solve history and volume, but the cost isn't justified at this stage. They stay possible later behind `NewsFetcher`.
- **Scraping article pages.** Brittle, often against the site's terms, and pointless here because full text can't be stored anyway.
