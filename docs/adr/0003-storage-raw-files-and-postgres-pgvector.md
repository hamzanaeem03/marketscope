# ADR-0003: Raw files plus PostgreSQL with pgvector

- **Status:** Accepted (owner decision D2)
- **Date:** 2026-11-26

## Context

The original plan stored raw news as JSON files and used FAISS as the vector store for RAG. Since then:
- the product has gained a multi-user web app (ADR-0002)
- the bar is now production-grade, which means stateless services that can run as several instances

Data comes from external sources that only serve recent history (risk R1), so whatever is fetched has to be preserved exactly.

## Decision

1. **Raw zone.** Everything fetched is saved unchanged under `data/raw/`: JSON for news, and raw files for prices. It is never edited in place and is the source of truth for rebuilding everything downstream. M1 also uses it as file-handling practice. It stays out of git and is backed up separately (risk R7).
2. **PostgreSQL is the serving store** for users, tickers, cleaned articles, prices, features and predictions.
3. **The pgvector extension stores article embeddings** (M8), instead of FAISS.

## Consequences

**Benefits**
- One database to run, secure and back up.
- Embeddings stay transactionally consistent with the articles they belong to. There's no separate index to rebuild or keep in sync across instances.
- Vector search can be combined with ordinary SQL filters, e.g. ticker = AAPL in the last 7 days.
- The pipeline can always be rebuilt from raw data, which makes it reproducible.

**Costs**
- PostgreSQL is needed in local development from M0, run via Docker Compose.
- pgvector is slower than FAISS at very large scale; that's irrelevant at this project's size.
- FAISS is common in tutorials. The concepts (embeddings, similarity search) carry over either way.
- Open question: who owns the schema? The leaning is Django migrations ([architecture O1](../architecture.md#open-design-questions)), to be decided in M2.

## Alternatives considered

- **FAISS.** An in-process index: every service instance needs its own copy, and the index must be rebuilt and redistributed whenever articles change.
- **A hosted vector database** (e.g. Pinecone). Another external service, account and cost, plus a second copy of the data to keep consistent.
- **SQLite.** Simple, but it lacks pgvector and handles concurrent writes from web, API and workers poorly.
- **JSON files only.** Fine for raw storage (kept as the raw zone), but unsuitable for multi-user queries.
