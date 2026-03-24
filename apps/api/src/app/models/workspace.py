from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, UUIDPrimaryKeyMixin

if TYPE_CHECKING:
    from app.models.document import Document, ProcessingJob
    from app.models.generation import GenerationRun
    from app.models.intelligence import ExamPatternProfile, FactUnit, Topic
    from app.models.study_asset import StudyAsset


class Workspace(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "workspaces"

    name: Mapped[str] = mapped_column(String(200))
    slug: Mapped[str] = mapped_column(String(220), unique=True, index=True)
    description: Mapped[str | None] = mapped_column(Text(), nullable=True)

    documents: Mapped[list["Document"]] = relationship(back_populates="workspace", cascade="all, delete-orphan")
    processing_jobs: Mapped[list["ProcessingJob"]] = relationship(
        back_populates="workspace",
        cascade="all, delete-orphan",
    )
    topics: Mapped[list["Topic"]] = relationship(back_populates="workspace", cascade="all, delete-orphan")
    fact_units: Mapped[list["FactUnit"]] = relationship(back_populates="workspace", cascade="all, delete-orphan")
    exam_pattern_profiles: Mapped[list["ExamPatternProfile"]] = relationship(
        back_populates="workspace",
        cascade="all, delete-orphan",
    )
    generation_runs: Mapped[list["GenerationRun"]] = relationship(
        back_populates="workspace",
        cascade="all, delete-orphan",
    )
    study_assets: Mapped[list["StudyAsset"]] = relationship(
        back_populates="workspace",
        cascade="all, delete-orphan",
    )
