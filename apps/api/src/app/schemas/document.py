from __future__ import annotations

import uuid

from pydantic import BaseModel

from app.models.enums import DocumentKind, DocumentStatus
from app.schemas.common import TimestampedModel


class DocumentRead(TimestampedModel):
    workspace_id: uuid.UUID
    kind: DocumentKind
    status: DocumentStatus
    filename: str
    file_extension: str
    media_type: str
    page_count: int | None


class DocumentListResponse(BaseModel):
    items: list[DocumentRead]
