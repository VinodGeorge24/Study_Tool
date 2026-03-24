# StudyFoundry

StudyFoundry turns course materials and sample exams into grounded study assets. The first foundation pass in this repository focuses on:

- workspaces for course-level organization
- document upload and parsing for `pdf`, `docx`, `txt`, and `pptx`
- traceable storage of extracted text sections
- exam-pattern and generation service interfaces
- a clean student-facing Next.js scaffold

## Positioning

Turn lecture notes, PDFs, slides, and old tests into grounded flashcards, study guides, and practice exams that actually reflect the class.

## Why this is not just Quizlet with AI

- It treats uploaded files as a structured course corpus, not a loose prompt attachment.
- It includes a dedicated exam-pattern analysis layer for sample tests.
- It stores provenance so generated assets can trace back to source sections.
- It separates generation from evaluation so quality checks can improve over time.

## Repository layout

- `apps/web`: Next.js App Router frontend
- `apps/api`: FastAPI backend and study-intelligence engine
- `docs`: architecture and implementation plans
- `infra`: local Docker Compose services

## Local setup

### 1. Start PostgreSQL

```bash
docker compose -f infra/docker-compose.yml up -d
```

### 2. Configure environment

Copy `.env.example` to `.env` and update values as needed.

### 3. Install and run the API

```bash
uv sync --project apps/api
uv run --project apps/api alembic upgrade head
uv run --project apps/api uvicorn app.main:app --reload --app-dir apps/api/src
```

API docs will be available at [http://localhost:8000/docs](http://localhost:8000/docs).

### 4. Install and run the web app

```bash
pnpm install --dir apps/web
pnpm --dir apps/web dev
```

The web app will be available at [http://localhost:3000](http://localhost:3000).

## Foundation status

Implemented now:

- workspace and document schemas
- upload pipeline with parser dispatch
- baseline topic and fact extraction during ingestion
- local file storage abstraction
- study-intelligence contracts for parsing, extraction, pattern analysis, generation, and evaluation
- read endpoints for extracted topics and fact previews
- initial generation request endpoint with honest stub status handling
- student-facing landing page and workspace shell

Planned next:

- background job runner for ingestion and generation
- structured concept and fact extraction
- exam-pattern persistence and similarity scoring
- grounded flashcard and practice-exam generation
- review flows and performance tracking

## Product direction

- Suggested product name: `StudyFoundry`
- Minimal landing-page statement: `Turn course materials and sample exams into grounded study tools that feel like your actual class.`
- Differentiators:
  - sample-exam style modeling, not generic question generation
  - source-grounded study assets with traceability
  - evaluation gates for support, coverage, and duplication
