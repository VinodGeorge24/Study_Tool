# AGENTS.md

## Project purpose
Build `StudyFoundry`, an AI-powered study platform that turns uploaded course materials and sample exams into grounded flashcards, question banks, study guides, and realistic practice exams.

## Default stack
- Frontend: Next.js App Router with TypeScript
- Backend: FastAPI with SQLAlchemy 2 and Pydantic 2
- Database: PostgreSQL
- Local infra: Docker Compose

If a future session proposes a different stack, it should explain why the change is materially better.

## Working style
- Inspect surrounding code before editing.
- Plan before non-trivial implementation.
- Prefer small, reviewable changes over broad rewrites.
- Run relevant validation after major changes and report what passed and what was not run.
- Document architectural decisions when they affect extensibility or data model shape.

## Product priorities
1. File ingestion and source traceability
2. Knowledge extraction and topic mapping
3. Sample exam pattern analysis
4. Grounded study-asset generation
5. Student study and test-taking UX
6. Evaluation, regeneration, and quality controls

## Architecture rules
- Keep the product layer separate from the study-intelligence engine.
- Keep parsing, extraction, pattern analysis, generation, and evaluation in separate modules.
- Centralize prompts under the study-intelligence engine.
- Use explicit schemas and typed service contracts.
- Preserve source provenance for generated outputs whenever possible.
- Make storage and AI providers swappable behind interfaces.

## Quality bar
- Do not ship generation flows that hide unsupported claims.
- Tag generated content with support strength where possible.
- Avoid placeholder logic that pretends to be final AI quality.
- If a feature is scaffolded but incomplete, make the limitation explicit in code and docs.

## Repository map
- `apps/web`: Next.js student-facing app
- `apps/api`: FastAPI API and orchestration layer
- `apps/api/src/study_engine`: parsing, extraction, pattern analysis, generation, evaluation
- `docs`: architecture, plans, and product notes
- `infra`: local infrastructure such as Docker Compose

## Commands
- Web install: `pnpm install`
- Web dev: `pnpm --dir apps/web dev`
- API install: `uv sync --project apps/api`
- API dev: `uv run --project apps/api uvicorn app.main:app --reload --app-dir apps/api/src`
- API tests: `uv run --project apps/api pytest`

## Early-version non-goals
- Billing and subscriptions
- Enterprise auth
- Native mobile app
- Full OCR pipeline
- Polished production analytics

## Guidance for future Codex sessions
- Prefer extending the existing schemas and service interfaces over bypassing them.
- If you add a new ingestion or generation stage, update `docs/architecture.md`.
- If you add a repeatable workflow, consider promoting it into a repo-level skill or durable guidance update.

