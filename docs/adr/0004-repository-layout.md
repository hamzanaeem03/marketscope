# ADR-0004: Repository layout

- **Status:** Accepted (owner decision D3)
- **Date:** 2026-11-26

## Context

The planning documents put `core/` and `assistant/` at the top level of the repo (run as `python -m core.pipeline`). The repository already uses a `src/` layout, with the package at `src/marketscope/`. ADR-0002 adds a FastAPI service and a Django project.

## Decision

```text
src/marketscope/core/        framework-free: ingestion, storage, features, models, evaluation
src/marketscope/assistant/   framework-free: LLM client, retrieval, RAG, agent tools
src/marketscope/api/         FastAPI app (thin)
web/                         Django project (thin), imports marketscope
tests/  notebooks/  reports/  models/  data/  docs/
```

- The package is installed in editable mode from `pyproject.toml` (`pip install -e .`).
- Modules run as `python -m marketscope.core.pipeline`.
- The Django project lives outside `src/`, which is the normal Django structure.

## Consequences

**Benefits**
- With the `src/` layout, tests run against the *installed* package, so packaging mistakes surface early rather than "works on my machine".
- The generic names `core` and `assistant` are namespaced under `marketscope`, so they can't clash with other installed packages.
- There is one package, and the import rules ([architecture](../architecture.md#import-rules)) can be enforced.

**Costs**
- A one-time editable install is needed before imports work. This also fixes known issue K2.
- Commands are slightly longer (`marketscope.core.pipeline` vs `core.pipeline`).

## Alternatives considered

- **Top-level `core/` and `assistant/` packages**, as in the original plan. Shorter commands and no install step, but the top-level names are generic and import behaviour depends on the working directory.
