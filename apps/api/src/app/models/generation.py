from __future__ import annotations

import uuid
from typing import TYPE_CHECKING

from sqlalchemy import Enum, ForeignKey, Integer, JSON, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import AssetType, GenerationStatus

if TYPE_CHECKING:
    from app.models.study_asset import StudyAsset
    from app.models.workspace import Workspace


class GenerationRun(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "generation_runs"

    workspace_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), index=True)
    asset_type: Mapped[AssetType] = mapped_column(Enum(AssetType, native_enum=False))
    status: Mapped[GenerationStatus] = mapped_column(Enum(GenerationStatus, native_enum=False))
    title: Mapped[str] = mapped_column(String(255))
    difficulty: Mapped[str | None] = mapped_column(String(32), nullable=True)
    question_count: Mapped[int | None] = mapped_column(Integer(), nullable=True)
    request_payload: Mapped[dict[str, object]] = mapped_column(JSON(), default=dict)
    diagnostics: Mapped[dict[str, object]] = mapped_column(JSON(), default=dict)

    workspace: Mapped["Workspace"] = relationship(back_populates="generation_runs")
    study_assets: Mapped[list["StudyAsset"]] = relationship(back_populates="generation_run")
