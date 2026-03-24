from __future__ import annotations

import uuid

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.db.session import get_session
from app.schemas.intelligence import FactListResponse, TopicListResponse
from app.schemas.workspace import WorkspaceCreate, WorkspaceDetailResponse, WorkspaceListResponse, WorkspaceRead
from app.services.workspace_insight_service import WorkspaceInsightService
from app.services.workspace_service import WorkspaceService

router = APIRouter(prefix="/workspaces", tags=["workspaces"])
service = WorkspaceService()
insight_service = WorkspaceInsightService()


@router.get("", response_model=WorkspaceListResponse)
def list_workspaces(session: Session = Depends(get_session)) -> WorkspaceListResponse:
    return WorkspaceListResponse(items=service.list_workspaces(session))


@router.post("", response_model=WorkspaceRead, status_code=status.HTTP_201_CREATED)
def create_workspace(payload: WorkspaceCreate, session: Session = Depends(get_session)) -> WorkspaceRead:
    return service.create_workspace(session, payload)


@router.get("/{workspace_id}", response_model=WorkspaceDetailResponse)
def get_workspace(workspace_id: uuid.UUID, session: Session = Depends(get_session)) -> WorkspaceDetailResponse:
    workspace = service.get_workspace(session, workspace_id)
    if workspace is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workspace not found.")
    return WorkspaceDetailResponse(workspace=workspace)


@router.get("/{workspace_id}/topics", response_model=TopicListResponse)
def list_topics(workspace_id: uuid.UUID, session: Session = Depends(get_session)) -> TopicListResponse:
    return TopicListResponse(items=insight_service.list_topics(session, workspace_id))


@router.get("/{workspace_id}/facts", response_model=FactListResponse)
def list_facts(
    workspace_id: uuid.UUID,
    limit: int = Query(default=10, ge=1, le=50),
    session: Session = Depends(get_session),
) -> FactListResponse:
    return FactListResponse(items=insight_service.list_facts(session, workspace_id, limit))
