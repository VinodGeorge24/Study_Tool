from __future__ import annotations

import uuid

from fastapi import APIRouter, Depends, File, Form, UploadFile, status
from sqlalchemy.orm import Session

from app.db.session import get_session
from app.models.enums import DocumentKind
from app.schemas.document import DocumentListResponse, DocumentRead
from app.services.ingestion_service import IngestionService

router = APIRouter(prefix="/workspaces/{workspace_id}/documents", tags=["documents"])
service = IngestionService()


@router.get("", response_model=DocumentListResponse)
def list_documents(workspace_id: uuid.UUID, session: Session = Depends(get_session)) -> DocumentListResponse:
    documents = service.list_documents(session, workspace_id)
    return DocumentListResponse(items=documents)


@router.post("/upload", response_model=DocumentRead, status_code=status.HTTP_201_CREATED)
async def upload_document(
    workspace_id: uuid.UUID,
    kind: DocumentKind = Form(...),
    file: UploadFile = File(...),
    session: Session = Depends(get_session),
) -> DocumentRead:
    return await service.ingest_upload(session, workspace_id, file, kind)

