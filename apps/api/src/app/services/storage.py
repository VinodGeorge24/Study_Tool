from __future__ import annotations

import uuid
from pathlib import Path


class LocalFileStorage:
    def __init__(self, root: Path) -> None:
        self.root = root

    def save(self, workspace_id: uuid.UUID, document_id: uuid.UUID, filename: str, content: bytes) -> Path:
        safe_name = Path(filename).name or f"{document_id}.bin"
        target_dir = self.root / str(workspace_id) / str(document_id)
        target_dir.mkdir(parents=True, exist_ok=True)
        target_path = target_dir / safe_name
        target_path.write_bytes(content)
        return target_path

