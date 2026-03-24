# StudyFoundry Foundation Plan

## Scope

Set up the first production-minded foundation for StudyFoundry in a new repository.

## Task 1: Repository guidance and architecture docs

Files:

- `AGENTS.md`
- `README.md`
- `docs/architecture.md`
- `docs/plans/2026-03-23-study-platform-foundation.md`

Verification:

- Review the docs for stack consistency and clear layer separation.

Expected outcome:

- Future sessions can follow stable project guidance and understand the architecture.

## Task 2: Backend API and schema scaffold

Files:

- `apps/api/pyproject.toml`
- `apps/api/alembic.ini`
- `apps/api/alembic/env.py`
- `apps/api/alembic/versions/*.py`
- `apps/api/src/app/**`
- `apps/api/src/study_engine/**`

Verification:

- `uv sync --project apps/api`
- `uv run --project apps/api pytest`

Expected outcome:

- FastAPI app boots, schema exists, and the ingestion/generation service boundaries are explicit.

## Task 3: Frontend scaffold

Files:

- `apps/web/package.json`
- `apps/web/tsconfig.json`
- `apps/web/app/**`
- `apps/web/components/**`
- `apps/web/lib/**`

Verification:

- `pnpm install --dir apps/web`
- `pnpm --dir apps/web lint`

Expected outcome:

- Next.js app renders the core student workflow shell and can later connect to the API without restructuring.

## Task 4: Local infrastructure

Files:

- `.env.example`
- `infra/docker-compose.yml`

Verification:

- `docker compose -f infra/docker-compose.yml config`

Expected outcome:

- Local PostgreSQL can be started with one command.

## Execution notes

- The first pass should be honest about what is scaffolded versus production-complete.
- Do not implement fake AI quality; create typed extension points instead.
- Preserve source provenance in the schema from day one.

