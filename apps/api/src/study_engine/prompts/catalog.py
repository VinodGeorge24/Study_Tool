from __future__ import annotations


class PromptCatalog:
    def __init__(self) -> None:
        self.templates = {
            "flashcards": "Generate concise, source-grounded flashcards with direct support references.",
            "practice_exam": "Generate a practice exam aligned to course materials and any available exam pattern profile.",
            "question_bank": "Generate a diverse question bank with answerability and support checks.",
            "study_guide": "Generate a structured study guide organized by major topics and exam-worthy concepts.",
            "review_sheet": "Generate a high-density review sheet focused on recall cues and weak points.",
        }

    def resolve(self, asset_type: str) -> str:
        if asset_type not in self.templates:
            raise ValueError(f"Unsupported asset type: {asset_type}")
        return asset_type

