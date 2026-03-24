from __future__ import annotations

from pathlib import Path
from typing import Protocol

from study_engine.contracts.documents import ParsedDocument


class DocumentParser(Protocol):
    supported_extensions: set[str]

    def parse(self, path: Path) -> ParsedDocument:
        ...

