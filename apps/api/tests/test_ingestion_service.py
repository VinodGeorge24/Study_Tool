from __future__ import annotations

from io import BytesIO
from pathlib import Path

import pytest
from fastapi import UploadFile
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.models import DocumentStatus, DocumentKind, FactUnit, Topic, Workspace
from app.services.ingestion_service import IngestionService
from app.services.storage import LocalFileStorage


def _create_session() -> Session:
    engine = create_engine(
        "sqlite+pysqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine, autoflush=False, autocommit=False, expire_on_commit=False)
    return session_factory()


@pytest.mark.anyio
async def test_ingestion_persists_topics_and_facts(tmp_path: Path) -> None:
    session = _create_session()
    workspace = Workspace(name="Biology", slug="biology")
    session.add(workspace)
    session.commit()
    session.refresh(workspace)

    service = IngestionService()
    service.storage = LocalFileStorage(tmp_path)

    upload = UploadFile(
        file=BytesIO(
            (
                "Photosynthesis\n\nPhotosynthesis is the process by which plants convert light energy "
                "into chemical energy. ATP is produced during the light-dependent reactions."
            ).encode("utf-8")
        ),
        filename="lecture.txt",
    )

    document = await service.ingest_upload(session, workspace.id, upload, DocumentKind.CONTENT)

    topics = list(session.scalars(select(Topic).where(Topic.workspace_id == workspace.id)))
    facts = list(session.scalars(select(FactUnit).where(FactUnit.workspace_id == workspace.id)))

    assert document.status == DocumentStatus.READY
    assert any(topic.title == "Photosynthesis" for topic in topics)
    assert any("chemical energy" in fact.content for fact in facts)

