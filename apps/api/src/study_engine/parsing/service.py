from __future__ import annotations

import re
from pathlib import Path

from docx import Document as DocxDocument
from pptx import Presentation
from pypdf import PdfReader

from study_engine.contracts.documents import ParsedDocument, ParsedSection
from study_engine.parsing.base import DocumentParser


def _clean_text(value: str) -> str:
    collapsed = re.sub(r"\r\n?", "\n", value)
    collapsed = re.sub(r"\n{3,}", "\n\n", collapsed)
    return collapsed.strip()


def _split_sections(text: str, source_key: str) -> list[ParsedSection]:
    blocks = [block.strip() for block in re.split(r"\n\s*\n", text) if block.strip()]
    if not blocks and text.strip():
        blocks = [text.strip()]

    sections: list[ParsedSection] = []
    for offset, block in enumerate(blocks, start=1):
        first_line = block.splitlines()[0].strip()
        heading = first_line[:120] if first_line else None
        sections.append(
            ParsedSection(
                heading=heading,
                content=block,
                source_locator={source_key: offset},
                attributes={},
            )
        )
    return sections


class PlainTextParser:
    supported_extensions = {"txt", "md"}

    def parse(self, path: Path) -> ParsedDocument:
        raw_text = path.read_text(encoding="utf-8", errors="ignore")
        cleaned = _clean_text(raw_text)
        sections = _split_sections(cleaned, "paragraph")
        return ParsedDocument(
            raw_text=cleaned,
            cleaned_text=cleaned,
            sections=sections,
            metadata={"parser": "plain_text", "page_count": None},
        )


class PdfDocumentParser:
    supported_extensions = {"pdf"}

    def parse(self, path: Path) -> ParsedDocument:
        reader = PdfReader(str(path))
        sections: list[ParsedSection] = []
        pages: list[str] = []

        for page_number, page in enumerate(reader.pages, start=1):
            text = _clean_text(page.extract_text() or "")
            if not text:
                continue
            pages.append(text)
            sections.append(
                ParsedSection(
                    heading=f"Page {page_number}",
                    content=text,
                    source_locator={"page": page_number},
                    attributes={},
                )
            )

        raw_text = "\n\n".join(pages)
        return ParsedDocument(
            raw_text=raw_text,
            cleaned_text=raw_text,
            sections=sections,
            metadata={"parser": "pdf", "page_count": len(reader.pages)},
        )


class DocxDocumentParser:
    supported_extensions = {"docx"}

    def parse(self, path: Path) -> ParsedDocument:
        document = DocxDocument(str(path))
        paragraphs = [paragraph.text.strip() for paragraph in document.paragraphs if paragraph.text.strip()]
        raw_text = "\n\n".join(paragraphs)
        cleaned = _clean_text(raw_text)
        sections = [
            ParsedSection(
                heading=(paragraph[:120] if paragraph else None),
                content=paragraph,
                source_locator={"paragraph": index},
                attributes={},
            )
            for index, paragraph in enumerate(paragraphs, start=1)
        ]
        return ParsedDocument(
            raw_text=cleaned,
            cleaned_text=cleaned,
            sections=sections,
            metadata={"parser": "docx", "page_count": None},
        )


class PptxDocumentParser:
    supported_extensions = {"pptx"}

    def parse(self, path: Path) -> ParsedDocument:
        presentation = Presentation(str(path))
        sections: list[ParsedSection] = []
        slides: list[str] = []

        for slide_index, slide in enumerate(presentation.slides, start=1):
            text_runs = []
            for shape in slide.shapes:
                if hasattr(shape, "text") and str(shape.text).strip():
                    text_runs.append(str(shape.text).strip())
            slide_text = _clean_text("\n".join(text_runs))
            if not slide_text:
                continue
            slides.append(slide_text)
            sections.append(
                ParsedSection(
                    heading=f"Slide {slide_index}",
                    content=slide_text,
                    source_locator={"slide": slide_index},
                    attributes={},
                )
            )

        raw_text = "\n\n".join(slides)
        return ParsedDocument(
            raw_text=raw_text,
            cleaned_text=raw_text,
            sections=sections,
            metadata={"parser": "pptx", "page_count": len(presentation.slides)},
        )


class ParsingService:
    def __init__(self) -> None:
        self.parsers: list[DocumentParser] = [
            PlainTextParser(),
            PdfDocumentParser(),
            DocxDocumentParser(),
            PptxDocumentParser(),
        ]

    def parse(self, path: Path) -> ParsedDocument:
        extension = path.suffix.replace(".", "").lower()
        for parser in self.parsers:
            if extension in parser.supported_extensions:
                return parser.parse(path)
        raise ValueError(f"Unsupported file extension: {extension or '<none>'}")

