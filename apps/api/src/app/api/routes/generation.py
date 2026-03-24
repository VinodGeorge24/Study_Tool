from __future__ import annotations

import uuid

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db.session import get_session
from app.schemas.generation import GenerationRequestCreate, GenerationRunRead
from app.services.generation_service import GenerationService

router = APIRouter(prefix="/workspaces/{workspace_id}/generation", tags=["generation"])
service = GenerationService()


@router.post("", response_model=GenerationRunRead, status_code=status.HTTP_202_ACCEPTED)
def submit_generation_request(
    workspace_id: uuid.UUID,
    payload: GenerationRequestCreate,
    session: Session = Depends(get_session),
) -> GenerationRunRead:
    run, message = service.submit_request(session, workspace_id, payload)
    return GenerationRunRead(
        id=run.id,
        workspace_id=run.workspace_id,
        asset_type=run.asset_type,
        status=run.status,
        title=run.title,
        difficulty=run.difficulty,
        question_count=run.question_count,
        request_payload=run.request_payload,
        diagnostics=run.diagnostics,
        created_at=run.created_at,
        updated_at=run.updated_at,
        message=message,
    )
