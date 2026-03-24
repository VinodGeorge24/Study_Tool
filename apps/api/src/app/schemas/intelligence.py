from __future__ import annotations

import uuid

from pydantic import BaseModel, Field

from app.models.enums import SupportLevel
from app.schemas.common import TimestampedModel


class TopicRead(TimestampedModel):
    workspace_id: uuid.UUID
    title: str
    summary: str | None
    confidence: float
    source_document_count: int = 0
    source_document_ids: list[str] = Field(default_factory=list)


class TopicListResponse(BaseModel):
    items: list[TopicRead]


class FactRead(TimestampedModel):
    workspace_id: uuid.UUID
    document_id: uuid.UUID | None
    document_filename: str | None
    fact_type: str
    content: str
    support_level: SupportLevel
    confidence: float
    source_locator: dict[str, object]


class FactListResponse(BaseModel):
    items: list[FactRead]

