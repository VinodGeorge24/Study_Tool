from __future__ import annotations

import uuid

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Document, FactUnit, Topic, Workspace


class WorkspaceInsightService:
    def _require_workspace(self, session: Session, workspace_id: uuid.UUID) -> None:
        if session.get(Workspace, workspace_id) is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workspace not found.")

    def list_topics(self, session: Session, workspace_id: uuid.UUID) -> list[dict[str, object]]:
        self._require_workspace(session, workspace_id)

        statement = (
            select(Topic)
            .where(Topic.workspace_id == workspace_id)
            .order_by(Topic.confidence.desc(), Topic.title.asc())
        )

        items: list[dict[str, object]] = []
        for topic in session.scalars(statement):
            metadata_json = topic.metadata_json or {}
            source_document_ids = list(metadata_json.get("source_document_ids", []))
            items.append(
                {
                    "id": topic.id,
                    "workspace_id": topic.workspace_id,
                    "title": topic.title,
                    "summary": topic.summary,
                    "confidence": topic.confidence,
                    "source_document_count": len(source_document_ids),
                    "source_document_ids": source_document_ids,
                    "created_at": topic.created_at,
                    "updated_at": topic.updated_at,
                }
            )

        return items

    def list_facts(self, session: Session, workspace_id: uuid.UUID, limit: int) -> list[dict[str, object]]:
        self._require_workspace(session, workspace_id)

        statement = (
            select(FactUnit, Document.filename)
            .outerjoin(Document, Document.id == FactUnit.document_id)
            .where(FactUnit.workspace_id == workspace_id)
            .order_by(FactUnit.confidence.desc(), FactUnit.created_at.desc())
            .limit(limit)
        )

        items: list[dict[str, object]] = []
        for fact, filename in session.execute(statement):
            items.append(
                {
                    "id": fact.id,
                    "workspace_id": fact.workspace_id,
                    "document_id": fact.document_id,
                    "document_filename": filename,
                    "fact_type": fact.fact_type,
                    "content": fact.content,
                    "support_level": fact.support_level,
                    "confidence": fact.confidence,
                    "source_locator": fact.source_locator,
                    "created_at": fact.created_at,
                    "updated_at": fact.updated_at,
                }
            )

        return items

