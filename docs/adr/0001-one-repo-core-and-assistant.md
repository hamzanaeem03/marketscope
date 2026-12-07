# ADR-0001: One repository with `core` and `assistant` modules

- **Status:** Accepted
- **Date:** 2026-11-26 (records a decision made during planning)

## Context

An early roadmap proposed two separate repositories:
- *MarketScope Core:* data science, i.e. data pipeline and ML/NLP/DL models
- *MarketScope Assistant:* AI engineering, i.e. RAG, agent and API

The Assistant consumes Core's outputs. The project is built by one person, part-time.

## Decision

Use one repository with two internal modules:
- `core`: data, features, models and evaluation. It's framework-free.
- `assistant`: RAG and the agent. It depends on `core`.

The API and web layers sit on top (see [ADR-0002](0002-django-and-fastapi.md) and [ADR-0004](0004-repository-layout.md)).

## Consequences

**Benefits**
- One CI pipeline, one dependency setup and one commit history covering the whole build.
- `assistant` calls into `core` directly, with no cross-repo versioning or packaging.
- The "two disciplines, one product" story is visible in one place.

**Costs**
- Module boundaries need discipline. `core` must never import `assistant`, `api` or `web`; [architecture.md](../architecture.md#import-rules) lists the rules, and CI can enforce them later.

## Alternatives considered

- **Two repositories.** Rejected: it duplicates tooling, needs versioned releases between repos, and splits the history and the story.
