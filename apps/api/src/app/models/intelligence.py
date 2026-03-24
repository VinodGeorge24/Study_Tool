from __future__ import annotations

import uuid
from typing import TYPE_CHECKING

from sqlalchemy import Enum, Float, ForeignKey, Integer, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import SupportLevel

if TYPE_CHECKING:
    from app.models.document import Document
    from app.models.workspace import Workspace


class Topic(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "topics"

    workspace_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), index=True)
    title: Mapped[str] = mapped_column(String(255))
    summary: Mapped[str | None] = mapped_column(Text(), nullable=True)
    confidence: Mapped[float] = mapped_column(Float(), default=0.0)
    metadata_json: Mapped[dict[str, object]] = mapped_column(JSON(), default=dict)

    workspace: Mapped["Workspace"] = relationship(back_populates="topics")


class FactUnit(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "fact_units"

    workspace_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), index=True)
    document_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("documents.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    fact_type: Mapped[str] = mapped_column(String(80))
    content: Mapped[str] = mapped_column(Text())
    support_level: Mapped[SupportLevel] = mapped_column(Enum(SupportLevel, native_enum=False))
    confidence: Mapped[float] = mapped_column(Float(), default=0.0)
    source_locator: Mapped[dict[str, object]] = mapped_column(JSON(), default=dict)

    workspace: Mapped["Workspace"] = relationship(back_populates="fact_units")
    document: Mapped["Document | None"] = relationship()


class ExamPatternProfile(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "exam_pattern_profiles"

    workspace_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), index=True)
    source_document_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("documents.id", ondelete="CASCADE"), index=True)
    question_type_distribution: Mapped[dict[str, object]] = mapped_column(JSON(), default=dict)
    style_markers: Mapped[dict[str, object]] = mapped_column(JSON(), default=dict)
    structure_template: Mapped[dict[str, object]] = mapped_column(JSON(), default=dict)
    topic_emphasis: Mapped[dict[str, object]] = mapped_column(JSON(), default=dict)
    average_question_length: Mapped[int | None] = mapped_column(Integer(), nullable=True)
    cognitive_profile: Mapped[dict[str, object]] = mapped_column(JSON(), default=dict)

    workspace: Mapped["Workspace"] = relationship(back_populates="exam_pattern_profiles")
    source_document: Mapped["Document"] = relationship()
