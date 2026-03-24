from __future__ import annotations

import uuid

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models import GenerationRun, GenerationStatus, Workspace
from app.schemas.generation import GenerationRequestCreate
from study_engine.prompts.catalog import PromptCatalog


class GenerationService:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.prompt_catalog = PromptCatalog()

    def submit_request(
        self,
        session: Session,
        workspace_id: uuid.UUID,
        payload: GenerationRequestCreate,
    ) -> tuple[GenerationRun, str]:
        workspace = session.get(Workspace, workspace_id)
        if workspace is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workspace not found.")

        prompt_key = self.prompt_catalog.resolve(payload.asset_type.value)

        if self.settings.ai_provider == "stub":
            run_status = GenerationStatus.BLOCKED
            message = "Generation is scaffolded but blocked until a real AI provider is configured."
        else:
            run_status = GenerationStatus.PENDING
            message = "Generation request recorded. Worker execution is the next implementation step."

        run = GenerationRun(
            workspace_id=workspace_id,
            asset_type=payload.asset_type,
            status=run_status,
            title=payload.title,
            difficulty=payload.difficulty,
            question_count=payload.question_count,
            request_payload=payload.model_dump(mode="json"),
            diagnostics={
                "ai_provider": self.settings.ai_provider,
                "prompt_key": prompt_key,
                "next_step": "Wire a background worker and model provider to execute the run.",
            },
        )
        session.add(run)
        session.commit()
        session.refresh(run)
        return run, message

