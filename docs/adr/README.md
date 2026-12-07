# Architecture Decision Records

Each significant decision gets one short file recording its context, the decision, its consequences and the alternatives considered. An **accepted ADR is never rewritten**: when a decision changes, a new ADR supersedes the old one.

**Statuses:** `Proposed` → `Accepted` or `Rejected`. Later, `Superseded by ADR-NNNN`.

| ADR | Title | Status | Date |
|---|---|---|---|
| [0001](0001-one-repo-core-and-assistant.md) | One repository with `core` and `assistant` modules | Accepted | 2026-11-26 |
| [0002](0002-django-and-fastapi.md) | Django for the product web app, FastAPI for the model & AI service | Accepted | 2026-11-26 |
| [0003](0003-storage-raw-files-and-postgres-pgvector.md) | Raw files plus PostgreSQL with pgvector | Accepted | 2026-11-26 |
| [0004](0004-repository-layout.md) | Repository layout | Accepted | 2026-11-26 |
| [0005](0005-news-from-rss-feeds.md) | News from RSS feeds | Accepted | 2026-11-26 |
| [0006](0006-development-tooling.md) | Python packaging and development checks | Accepted | 2026-12-07 |

Planned ADRs: schema ownership (M2), split strategy (M5).

## Template

```markdown
# ADR-NNNN: Title

- **Status:** Proposed | Accepted | Rejected | Superseded by ADR-NNNN
- **Date:** YYYY-MM-DD

## Context
What problem or constraint forces a decision?

## Decision
What we're doing.

## Consequences
What gets easier, what gets harder, what we now have to do.

## Alternatives considered
What else was on the table and why it lost.
```
