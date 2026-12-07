# ADR-0006: Python packaging and development checks

- **Status:** Accepted (M0 tooling setup)
- **Date:** 2026-12-07

## Context

The existing `src/` package cannot be imported without installation, and the moved virtual environment contains stale paths. M0 requires a repeatable development setup and automated checks without introducing product concepts ahead of the learning gates.

## Decision

- Use Python 3.12 and the standard `venv` + pip workflow. Define package metadata and tool settings in `pyproject.toml`, with setuptools as the build backend and an editable development install.
- Pin direct development tools in the `dev` extra: ruff for lint/format (including security rules), strict mypy, pytest + coverage, pre-commit, pip-audit, and build. Transitive dependencies are resolved by pip; there is no full dependency lock yet. Revisit that when runtime dependencies arrive in M1.
- Use pre-commit for file hygiene, ruff and staged gitleaks scans. CI also scans git history, audits dependencies, and tests editable and wheel installations on Windows and Linux. Pin CI actions to commit SHAs; Dependabot tracks updates.
- Keep the M0 test focused on installed-package execution outside the checkout. Enable coverage collection in subprocesses; set the product `core` coverage threshold in M3 as planned.
- Use Docker Compose for local PostgreSQL 17 with pgvector 0.8.7, a named data volume, a loopback-only port, a health check and an initialization script. The local password comes from `.env` and has no default. This provisions tooling only; no application schema or vector features are implemented.

## Consequences

- Setup uses familiar standard Python tools and one configuration file, with no additional dependency manager to learn now.
- Package smoke checks catch the known `src/` import problem in both development and distribution installs.
- First-time installation and hook setup need the network. The application tests remain offline.
- GitHub security settings and hosted CI results must be checked separately from the versioned configuration. The owner reviews, commits and pushes the changes.
- PostgreSQL major upgrades and existing-volume initialization need deliberate handling; Docker does not recreate an existing database when `.env` changes.

## Alternatives considered

- **uv or Poetry:** useful dependency managers, but standard pip + venv is sufficient for this skeleton and avoids an extra tool during M0.
- **Adding `src` to `PYTHONPATH`:** hides packaging mistakes instead of verifying the editable/wheel install.
- **Application scaffolding in Django or FastAPI:** beyond M0; frameworks are added only at their milestones and learning gates.
