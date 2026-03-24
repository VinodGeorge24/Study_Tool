from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class TopicCandidate:
    title: str
    summary: str | None = None
    confidence: float = 0.0
    metadata: dict[str, object] = field(default_factory=dict)


@dataclass(slots=True)
class FactCandidate:
    fact_type: str
    content: str
    confidence: float
    source_locator: dict[str, object]
    support_level: str = "direct"

