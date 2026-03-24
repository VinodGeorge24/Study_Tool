from __future__ import annotations

import uuid
from typing import TYPE_CHECKING

from sqlalchemy import Enum, ForeignKey, Integer, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import AssetType, GenerationStatus, SupportLevel

if TYPE_CHECKING:
    from app.models.generation import GenerationRun
    from app.models.workspace import Workspace


class StudyAsset(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "study_assets"

    workspace_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), index=True)
    generation_run_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("generation_runs.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    asset_type: Mapped[AssetType] = mapped_column(Enum(AssetType, native_enum=False))
    title: Mapped[str] = mapped_column(String(255))
    status: Mapped[GenerationStatus] = mapped_column(Enum(GenerationStatus, native_enum=False))
    config: Mapped[dict[str, object]] = mapped_column(JSON(), default=dict)

    workspace: Mapped["Workspace"] = relationship(back_populates="study_assets")
    generation_run: Mapped["GenerationRun | None"] = relationship(back_populates="study_assets")
    items: Mapped[list["StudyAssetItem"]] = relationship(back_populates="study_asset", cascade="all, delete-orphan")


class StudyAssetItem(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "study_asset_items"

    study_asset_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("study_assets.id", ondelete="CASCADE"), index=True)
    position: Mapped[int] = mapped_column(Integer())
    item_type: Mapped[str] = mapped_column(String(80))
    prompt: Mapped[str] = mapped_column(Text())
    answer: Mapped[str] = mapped_column(Text())
    explanation: Mapped[str | None] = mapped_column(Text(), nullable=True)
    support_level: Mapped[SupportLevel] = mapped_column(Enum(SupportLevel, native_enum=False))
    source_references: Mapped[list[dict[str, object]]] = mapped_column(JSON(), default=list)
    metadata_json: Mapped[dict[str, object]] = mapped_column(JSON(), default=dict)

    study_asset: Mapped[StudyAsset] = relationship(back_populates="items")
