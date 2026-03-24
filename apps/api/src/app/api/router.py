from __future__ import annotations

from fastapi import APIRouter

from app.api.routes import documents, generation, health, workspaces

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(workspaces.router)
api_router.include_router(documents.router)
api_router.include_router(generation.router)

