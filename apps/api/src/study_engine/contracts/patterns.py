from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class ExamPatternResult:
    question_type_distribution: dict[str, float] = field(default_factory=dict)
    style_markers: dict[str, object] = field(default_factory=dict)
    structure_template: dict[str, object] = field(default_factory=dict)
    topic_emphasis: dict[str, float] = field(default_factory=dict)
    average_question_length: int | None = None
    cognitive_profile: dict[str, float] = field(default_factory=dict)

