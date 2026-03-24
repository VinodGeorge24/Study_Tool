# How To Start

This project runs as three local pieces:

- PostgreSQL
- FastAPI backend
- Next.js frontend

## Prerequisites

- Docker Desktop running
- Python 3.12+
- `uv`
- Node.js 24+
- `pnpm`

## 1. Create your environment file

From the repo root, create `.env` from `.env.example`.

PowerShell:

```powershell
Copy-Item .env.example .env
```

The default values are already set up for local development.

## 2. Start PostgreSQL

From the repo root:

```powershell
docker compose -f infra\docker-compose.yml up -d
```

If this fails, start Docker Desktop first and wait for the engine to finish booting.

## 3. Start the API

Open a terminal in the repo root and run:

```powershell
uv sync --project apps/api --extra dev
uv run --project apps/api alembic -c apps/api/alembic.ini upgrade head
uv run --project apps/api uvicorn app.main:app --reload --app-dir apps/api/src
```

The API will be available at:

- [http://localhost:8000](http://localhost:8000)
- [http://localhost:8000/docs](http://localhost:8000/docs)

## 4. Start the web app

Open a second terminal in the repo root and run:

```powershell
pnpm install --dir apps/web
pnpm --dir apps/web dev
```

The web app will be available at:

- [http://localhost:3000](http://localhost:3000)

## 5. First manual test

1. Open [http://localhost:8000/docs](http://localhost:8000/docs)
2. Use `POST /api/v1/workspaces` to create a workspace
3. Use `POST /api/v1/workspaces/{workspace_id}/documents/upload` to upload a `txt`, `pdf`, `docx`, or `pptx` file with `kind=content`
4. Open `http://localhost:3000/workspaces/<workspace_id>`
5. Confirm the workspace page shows extracted topics and grounded fact previews

## Common issues

### Docker error about engine or pipe

Docker Desktop is installed but not running. Start Docker Desktop and retry:

```powershell
docker compose -f infra\docker-compose.yml up -d
```

### API migration path error

Run the Alembic command exactly from the repo root:

```powershell
uv run --project apps/api alembic -c apps/api/alembic.ini upgrade head
```

### Frontend cannot reach the API

Check that:

- the API is running on port `8000`
- `.env` contains `NEXT_PUBLIC_API_BASE_URL=http://localhost:8000`

