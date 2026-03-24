from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class EvaluationIssue:
    code: str
    message: str
    severity: str = "warning"


@dataclass(slots=True)
class EvaluationReport:
    passed: bool
    issues: list[EvaluationIssue] = field(default_factory=list)
    metrics: dict[str, float] = field(default_factory=dict)

