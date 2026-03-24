from __future__ import annotations

from study_engine.contracts.documents import ParsedDocument, ParsedSection
from study_engine.extraction.service import BaselineKnowledgeExtractor


def test_baseline_extractor_creates_topics_and_facts() -> None:
    parsed_document = ParsedDocument(
        raw_text=(
            "Photosynthesis\n\nPhotosynthesis is the process by which plants convert light energy "
            "into chemical energy. ATP is produced during the light-dependent reactions."
        ),
        cleaned_text=(
            "Photosynthesis\n\nPhotosynthesis is the process by which plants convert light energy "
            "into chemical energy. ATP is produced during the light-dependent reactions."
        ),
        sections=[
            ParsedSection(
                heading="Photosynthesis",
                content=(
                    "Photosynthesis is the process by which plants convert light energy into chemical "
                    "energy. ATP is produced during the light-dependent reactions."
                ),
                source_locator={"paragraph": 1},
            )
        ],
        metadata={},
    )

    extractor = BaselineKnowledgeExtractor()

    topics = extractor.extract_topics(parsed_document)
    facts = extractor.extract_facts(parsed_document)

    assert any(topic.title == "Photosynthesis" for topic in topics)
    assert any("chemical energy" in fact.content for fact in facts)
    assert any(fact.fact_type == "definition" for fact in facts)

