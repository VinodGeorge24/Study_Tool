from __future__ import annotations

from study_engine.prompts.catalog import PromptCatalog


def test_prompt_catalog_resolves_flashcards() -> None:
    catalog = PromptCatalog()
    assert catalog.resolve("flashcards") == "flashcards"

