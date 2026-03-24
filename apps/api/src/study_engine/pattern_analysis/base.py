from __future__ import annotations

from typing import Protocol

from study_engine.contracts.documents import ParsedDocument
from study_engine.contracts.patterns import ExamPatternResult


class ExamPatternAnalyzer(Protocol):
    def analyze(self, parsed_document: ParsedDocument) -> ExamPatternResult:
        ...


class StubExamPatternAnalyzer:
    def analyze(self, parsed_document: ParsedDocument) -> ExamPatternResult:
        return ExamPatternResult()

