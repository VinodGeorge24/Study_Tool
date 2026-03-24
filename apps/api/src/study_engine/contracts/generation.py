from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class StudyGenerationRequest:
    asset_type: str
    title: str
    difficulty: str | None
    question_count: int | None
    source_document_ids: list[str] = field(default_factory=list)
    topic_filters: list[str] = field(default_factory=list)


@dataclass(slots=True)
class StudyArtifactItem:
    item_type: str
    prompt: str
    answer: str
    explanation: str | None = None
    source_references: list[dict[str, object]] = field(default_factory=list)
    support_level: str = "direct"
    metadata: dict[str, object] = field(default_factory=dict)


@dataclass(slots=True)
class StudyArtifactDraft:
    title: str
    asset_type: str
    items: list[StudyArtifactItem]
    diagnostics: dict[str, object] = field(default_factory=dict)

