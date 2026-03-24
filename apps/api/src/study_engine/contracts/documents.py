from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class ParsedSection:
    heading: str | None
    content: str
    source_locator: dict[str, object]
    attributes: dict[str, object] = field(default_factory=dict)


@dataclass(slots=True)
class ParsedDocument:
    raw_text: str
    cleaned_text: str
    sections: list[ParsedSection]
    metadata: dict[str, object] = field(default_factory=dict)

