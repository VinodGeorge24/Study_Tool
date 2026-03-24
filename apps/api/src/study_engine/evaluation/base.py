from __future__ import annotations

from typing import Protocol

from study_engine.contracts.evaluation import EvaluationIssue, EvaluationReport
from study_engine.contracts.generation import StudyArtifactDraft


class ArtifactEvaluator(Protocol):
    def evaluate(self, artifact: StudyArtifactDraft) -> EvaluationReport:
        ...


class BaselineArtifactEvaluator:
    def evaluate(self, artifact: StudyArtifactDraft) -> EvaluationReport:
        if artifact.items:
            return EvaluationReport(passed=True, metrics={"item_count": float(len(artifact.items))})

        return EvaluationReport(
            passed=False,
            issues=[
                EvaluationIssue(
                    code="no_items",
                    message="The generated artifact contains no study items.",
                    severity="error",
                )
            ],
            metrics={"item_count": 0.0},
        )

