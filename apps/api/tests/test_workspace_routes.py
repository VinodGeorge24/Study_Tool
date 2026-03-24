from __future__ import annotations

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.db.base import Base
from app.db.session import get_session
from app.main import create_app
from app.models import FactUnit, SupportLevel, Topic, Workspace


def test_workspace_insight_routes_return_topics_and_facts() -> None:
    engine = create_engine(
        "sqlite+pysqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    session_factory = sessionmaker(bind=engine, autoflush=False, autocommit=False, expire_on_commit=False)

    with session_factory() as seed_session:
        workspace = Workspace(name="Chemistry", slug="chemistry")
        seed_session.add(workspace)
        seed_session.commit()
        seed_session.refresh(workspace)

        seed_session.add(
            Topic(
                workspace_id=workspace.id,
                title="Stoichiometry",
                summary="Stoichiometry studies quantitative relationships in chemical reactions.",
                confidence=0.82,
                metadata_json={"source_document_ids": ["doc-1"]},
            )
        )
        seed_session.add(
            FactUnit(
                workspace_id=workspace.id,
                document_id=None,
                fact_type="definition",
                content="A mole represents Avogadro's number of particles.",
                support_level=SupportLevel.DIRECT,
                confidence=0.8,
                source_locator={"paragraph": 1},
            )
        )
        seed_session.commit()
        workspace_id = workspace.id

    app = create_app()

    def override_get_session():
        session: Session = session_factory()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_session] = override_get_session
    client = TestClient(app)

    topics_response = client.get(f"/api/v1/workspaces/{workspace_id}/topics")
    facts_response = client.get(f"/api/v1/workspaces/{workspace_id}/facts")

    assert topics_response.status_code == 200
    assert facts_response.status_code == 200
    assert topics_response.json()["items"][0]["title"] == "Stoichiometry"
    assert "Avogadro" in facts_response.json()["items"][0]["content"]

