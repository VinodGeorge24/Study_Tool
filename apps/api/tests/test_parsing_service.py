from __future__ import annotations

from pathlib import Path

from study_engine.parsing.service import ParsingService


def test_plain_text_parser_creates_sections(tmp_path: Path) -> None:
    sample = tmp_path / "lecture.txt"
    sample.write_text("Photosynthesis\n\nPlants convert light into chemical energy.", encoding="utf-8")

    parsed = ParsingService().parse(sample)

    assert parsed.metadata["parser"] == "plain_text"
    assert len(parsed.sections) == 2
    assert parsed.sections[0].heading == "Photosynthesis"

