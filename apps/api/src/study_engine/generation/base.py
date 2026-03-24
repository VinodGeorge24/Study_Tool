from __future__ import annotations

from typing import Protocol

from study_engine.contracts.generation import StudyArtifactDraft, StudyGenerationRequest


class StudyGenerator(Protocol):
    def generate(self, request: StudyGenerationRequest) -> StudyArtifactDraft:
        ...


class StubStudyGenerator:
    def generate(self, request: StudyGenerationRequest) -> StudyArtifactDraft:
        return StudyArtifactDraft(
            title=request.title,
            asset_type=request.asset_type,
            items=[],
            diagnostics={
                "status": "stub",
                "message": "Plug a real AI provider into the generation pipeline before enabling execution.",
            },
        )

