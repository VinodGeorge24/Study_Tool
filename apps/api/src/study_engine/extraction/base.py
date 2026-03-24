from __future__ import annotations

from typing import Protocol

from study_engine.contracts.documents import ParsedDocument
from study_engine.contracts.extraction import FactCandidate, TopicCandidate


class KnowledgeExtractor(Protocol):
    def extract_topics(self, parsed_document: ParsedDocument) -> list[TopicCandidate]:
        ...

    def extract_facts(self, parsed_document: ParsedDocument) -> list[FactCandidate]:
        ...


class StubKnowledgeExtractor:
    def extract_topics(self, parsed_document: ParsedDocument) -> list[TopicCandidate]:
        return []

    def extract_facts(self, parsed_document: ParsedDocument) -> list[FactCandidate]:
        return []

