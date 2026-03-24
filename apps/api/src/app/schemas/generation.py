from __future__ import annotations

import uuid

from pydantic import BaseModel, Field

from app.models.enums import AssetType, GenerationStatus
from app.schemas.common import TimestampedModel


class GenerationRequestCreate(BaseModel):
    asset_type: AssetType
    title: str = Field(min_length=3, max_length=255)
    difficulty: str | None = Field(default=None, max_length=32)
    question_count: int | None = Field(default=None, ge=1, le=200)
    source_document_ids: list[uuid.UUID] = Field(default_factory=list)
    topic_filters: list[str] = Field(default_factory=list)


class GenerationRunRead(TimestampedModel):
    workspace_id: uuid.UUID
    asset_type: AssetType
    status: GenerationStatus
    title: str
    difficulty: str | None
    question_count: int | None
    request_payload: dict[str, object]
    diagnostics: dict[str, object]
    message: str

