from __future__ import annotations

from pydantic import BaseModel, Field

from app.schemas.common import TimestampedModel


class WorkspaceCreate(BaseModel):
    name: str = Field(min_length=3, max_length=200)
    description: str | None = Field(default=None, max_length=2_000)


class WorkspaceRead(TimestampedModel):
    name: str
    slug: str
    description: str | None


class WorkspaceSummary(WorkspaceRead):
    document_count: int = 0
    asset_count: int = 0


class WorkspaceListResponse(BaseModel):
    items: list[WorkspaceSummary]


class WorkspaceDetailResponse(BaseModel):
    workspace: WorkspaceRead

