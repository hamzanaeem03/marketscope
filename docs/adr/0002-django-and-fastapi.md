# ADR-0002: Django for the product web app, FastAPI for the model & AI service

- **Status:** Accepted (owner decision D1)
- **Date:** 2026-11-26

## Context

- MarketScope is the owner's flagship portfolio project and must be production-grade.
- The owner wants industry-standard Python frameworks. Node.js/Next.js are explicitly excluded.
- The course teaches Django now and FastAPI later. Each phase has a course project ("web interface for DS output", "deploy a classifier with FastAPI").
- The product needs two different things:
  - A user-facing web app: accounts, sessions, watchlists, pages, an admin panel. This is security-sensitive and form-heavy.
  - A service for models and LLM calls: slow, I/O-bound requests, typed inputs and outputs, and a different scaling profile.

## Decision

- **Django** runs the product web app: accounts, sessions, watchlists, staff admin, and server-rendered pages (Django templates + Bootstrap, with HTMX for interactivity). It also hosts the Celery tasks for scheduled jobs (Celery + Redis).
- **FastAPI** runs the model & AI service: `/v1/ask`, `/v1/predict`, `/v1/sentiment`, `/v1/news`. It's async, validated with Pydantic, and self-documenting via OpenAPI.
- **Both are thin layers.** All logic lives in `marketscope.core` and `marketscope.assistant`.
- Django calls FastAPI over internal HTTP with a short-lived service token.
- **Fallback:** if time runs short, ship FastAPI only (with its Swagger UI as the demo surface), and Django stays a course exercise.

## Consequences

**Benefits**
- Django's built-in auth, password hashing, CSRF protection, admin and migrations cover the security-sensitive parts, so nothing is hand-rolled.
- FastAPI is the common choice for serving models and LLM apps. Async fits slow LLM calls, and typed schemas and auto-generated docs come for free.
- The compute-heavy model/LLM service scales independently of the web app.
- Both course phases become project work rather than separate exercises.
- A clear interview story: "Django for the product, FastAPI for the model service."

**Costs**
- Two services to run, test and deploy.
- Service-to-service authentication to build.
- More moving parts on a small time budget (see risk R2).
- Open question: how streamed answers reach the browser, either proxied through Django or sent directly from FastAPI with a short-lived token ([architecture O2](../architecture.md#open-design-questions)).

## Alternatives considered

- **FastAPI only**, with Jinja2 templates or HTMX for pages. Simpler, but auth, admin and migrations would have to be hand-assembled, and the Django course project would sit outside MarketScope. Kept as the fallback.
- **Django only**, with Django REST Framework. One framework, but models would be served inside the web process and the AI-engineering story is weaker.
- **Next.js or React frontend.** Rejected by the owner's choice to explore the Python stack.
