from __future__ import annotations

from enum import StrEnum


class DocumentKind(StrEnum):
    CONTENT = "content"
    SAMPLE_EXAM = "sample_exam"
    REFERENCE = "reference"


class DocumentStatus(StrEnum):
    UPLOADED = "uploaded"
    PROCESSING = "processing"
    READY = "ready"
    FAILED = "failed"


class ProcessingJobType(StrEnum):
    INGESTION = "ingestion"
    PATTERN_ANALYSIS = "pattern_analysis"
    GENERATION = "generation"


class ProcessingJobStatus(StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class AssetType(StrEnum):
    FLASHCARDS = "flashcards"
    PRACTICE_EXAM = "practice_exam"
    QUESTION_BANK = "question_bank"
    STUDY_GUIDE = "study_guide"
    REVIEW_SHEET = "review_sheet"


class GenerationStatus(StrEnum):
    PENDING = "pending"
    BLOCKED = "blocked"
    COMPLETED = "completed"
    FAILED = "failed"


class SupportLevel(StrEnum):
    DIRECT = "direct"
    INFERRED = "inferred"
    WEAK = "weak"

