from __future__ import annotations

import re
import uuid

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Document, StudyAsset, Workspace
from app.schemas.workspace import WorkspaceCreate


def _slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or f"workspace-{uuid.uuid4().hex[:8]}"


class WorkspaceService:
    def list_workspaces(self, session: Session) -> list[dict[str, object]]:
        document_count = func.count(func.distinct(Document.id)).label("document_count")
        asset_count = func.count(func.distinct(StudyAsset.id)).label("asset_count")

        statement = (
            select(Workspace, document_count, asset_count)
            .outerjoin(Document, Document.workspace_id == Workspace.id)
            .outerjoin(StudyAsset, StudyAsset.workspace_id == Workspace.id)
            .group_by(Workspace.id)
            .order_by(Workspace.created_at.desc())
        )

        items: list[dict[str, object]] = []
        for workspace, documents, assets in session.execute(statement):
            items.append(
                {
                    "id": workspace.id,
                    "name": workspace.name,
                    "slug": workspace.slug,
                    "description": workspace.description,
                    "created_at": workspace.created_at,
                    "updated_at": workspace.updated_at,
                    "document_count": documents,
                    "asset_count": assets,
                }
            )
        return items

    def create_workspace(self, session: Session, payload: WorkspaceCreate) -> Workspace:
        base_slug = _slugify(payload.name)
        slug = base_slug
        suffix = 1

        while session.scalar(select(Workspace.id).where(Workspace.slug == slug)):
            suffix += 1
            slug = f"{base_slug}-{suffix}"

        workspace = Workspace(name=payload.name, slug=slug, description=payload.description)
        session.add(workspace)
        session.commit()
        session.refresh(workspace)
        return workspace

    def get_workspace(self, session: Session, workspace_id: uuid.UUID) -> Workspace | None:
        return session.get(Workspace, workspace_id)

