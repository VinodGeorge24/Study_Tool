from __future__ import annotations

import re
from collections import Counter

from study_engine.contracts.documents import ParsedDocument, ParsedSection
from study_engine.contracts.extraction import FactCandidate, TopicCandidate

GENERIC_HEADING_PATTERN = re.compile(r"^(page|slide|paragraph|section)\s+\d+$", re.IGNORECASE)
TOKEN_PATTERN = re.compile(r"[A-Za-z][A-Za-z\-]{3,}")
SENTENCE_SPLIT_PATTERN = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9])")
LIST_PREFIX_PATTERN = re.compile(r"^([-*]\s+|\d+[.)]\s+)")
STOPWORDS = {
    "about",
    "after",
    "also",
    "because",
    "between",
    "chapter",
    "class",
    "course",
    "during",
    "each",
    "exam",
    "figure",
    "from",
    "have",
    "into",
    "lecture",
    "might",
    "notes",
    "page",
    "question",
    "sample",
    "section",
    "should",
    "slide",
    "study",
    "table",
    "that",
    "their",
    "there",
    "these",
    "they",
    "this",
    "topic",
    "when",
    "which",
    "will",
    "with",
    "your",
}


def _normalize_whitespace(value: str) -> str:
    return " ".join(value.split()).strip()


def _normalize_topic_title(value: str) -> str:
    return _normalize_whitespace(value.strip(" -:\t"))


def _is_topic_phrase(value: str | None) -> bool:
    if not value:
        return False

    candidate = _normalize_topic_title(value)
    if not candidate or GENERIC_HEADING_PATTERN.match(candidate):
        return False
    if candidate.endswith((".", "!", "?")):
        return False

    words = candidate.split()
    if not 1 <= len(words) <= 8:
        return False

    lowercase = candidate.lower()
    if any(verb in lowercase for verb in (" is ", " are ", " was ", " were ", " have ", " has ")):
        return False

    return True


def _sentence_preview(value: str, max_length: int = 180) -> str:
    cleaned = _normalize_whitespace(value)
    if len(cleaned) <= max_length:
        return cleaned
    return f"{cleaned[: max_length - 3].rstrip()}..."


def _iter_terms(value: str) -> set[str]:
    return {
        token.lower()
        for token in TOKEN_PATTERN.findall(value)
        if token.lower() not in STOPWORDS and len(token) >= 4
    }


def _topic_source_from_section(section: ParsedSection) -> tuple[str | None, str]:
    if _is_topic_phrase(section.heading):
        return _normalize_topic_title(section.heading), "heading"

    first_line = section.content.splitlines()[0].strip() if section.content.splitlines() else ""
    if _is_topic_phrase(first_line):
        return _normalize_topic_title(first_line), "lead_phrase"

    return None, "keyword"


def _split_sentences(value: str) -> list[str]:
    return [
        _normalize_whitespace(part)
        for part in SENTENCE_SPLIT_PATTERN.split(value)
        if _normalize_whitespace(part)
    ]


class BaselineKnowledgeExtractor:
    def extract_topics(self, parsed_document: ParsedDocument) -> list[TopicCandidate]:
        candidates: dict[str, TopicCandidate] = {}
        section_term_counts: Counter[str] = Counter()

        for section in parsed_document.sections:
            title, source = _topic_source_from_section(section)
            if title:
                key = title.casefold()
                current = candidates.get(key)
                confidence = 0.84 if source == "heading" else 0.72

                if current is None or current.confidence < confidence:
                    candidates[key] = TopicCandidate(
                        title=title,
                        summary=_sentence_preview(section.content),
                        confidence=confidence,
                        metadata={
                            "source": source,
                            "source_locator": section.source_locator,
                        },
                    )

            section_term_counts.update(_iter_terms(section.content))

        minimum_frequency = 1 if len(parsed_document.sections) <= 2 else 2
        for term, count in section_term_counts.most_common(6):
            if count < minimum_frequency:
                continue

            title = term.upper() if len(term) <= 4 else term.title()
            key = title.casefold()
            if key in candidates:
                continue

            candidates[key] = TopicCandidate(
                title=title,
                summary=None,
                confidence=min(0.45 + (count * 0.08), 0.68),
                metadata={
                    "source": "keyword_frequency",
                    "document_frequency": count,
                },
            )

        return sorted(candidates.values(), key=lambda item: (-item.confidence, item.title.lower()))

    def extract_facts(self, parsed_document: ParsedDocument) -> list[FactCandidate]:
        facts: list[FactCandidate] = []
        seen: set[str] = set()

        for section in parsed_document.sections:
            accepted_for_section = 0
            for candidate_text, candidate_source in self._candidate_units(section):
                normalized = candidate_text.casefold()
                if normalized in seen:
                    continue

                score = self._score_fact(candidate_text, candidate_source)
                if score < 0.6:
                    continue

                facts.append(
                    FactCandidate(
                        fact_type=self._classify_fact(candidate_text, candidate_source),
                        content=candidate_text,
                        confidence=min(score, 0.92),
                        source_locator={
                            **section.source_locator,
                            "heading": section.heading,
                        },
                        support_level="direct",
                    )
                )
                seen.add(normalized)
                accepted_for_section += 1

                if accepted_for_section >= 3 or len(facts) >= 24:
                    break

            if len(facts) >= 24:
                break

        return facts

    def _candidate_units(self, section: ParsedSection) -> list[tuple[str, str]]:
        lines = [_normalize_whitespace(line) for line in section.content.splitlines() if _normalize_whitespace(line)]
        candidates: list[tuple[str, str]] = []

        for line in lines:
            if len(line.split()) < 4 or line.endswith("?"):
                continue

            if LIST_PREFIX_PATTERN.match(line) or (":" in line and len(line.split(":")[0].split()) <= 6):
                normalized_line = LIST_PREFIX_PATTERN.sub("", line).strip()
                candidates.append((normalized_line, "line"))

        for sentence in _split_sentences(section.content):
            if len(sentence.split()) < 4 or sentence.endswith("?"):
                continue
            candidates.append((sentence, "sentence"))

        return candidates

    def _score_fact(self, value: str, candidate_source: str) -> float:
        word_count = len(value.split())
        if word_count > 38:
            return 0.0

        score = 0.42
        lowercase = value.lower()

        if 5 <= word_count <= 24:
            score += 0.15
        if candidate_source == "line":
            score += 0.05
        if ":" in value and len(value.split(":")[0].split()) <= 6:
            score += 0.18
        if any(marker in lowercase for marker in (" is ", " are ", " refers to ", " means ", " defined as ")):
            score += 0.16
        if any(char.isdigit() for char in value):
            score += 0.08
        if any(marker in lowercase for marker in ("causes", "results in", "includes", "consists of", "requires")):
            score += 0.08

        return score

    def _classify_fact(self, value: str, candidate_source: str) -> str:
        lowercase = value.lower()

        if ":" in value and len(value.split(":")[0].split()) <= 6:
            return "definition"
        if any(marker in lowercase for marker in (" is ", " are ", " refers to ", " means ", " defined as ")):
            return "definition"
        if any(char.isdigit() for char in value):
            return "numeric_fact"
        if candidate_source == "line":
            return "list_item"
        return "statement"
