from __future__ import annotations

import uuid
from typing import TYPE_CHECKING

from sqlalchemy import Enum, ForeignKey, Integer, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import DocumentKind, DocumentStatus, ProcessingJobStatus, ProcessingJobType

if TYPE_CHECKING:
    from app.models.workspace import Workspace


class Document(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "documents"

    workspace_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), index=True)
    kind: Mapped[DocumentKind] = mapped_column(Enum(DocumentKind, native_enum=False))
    status: Mapped[DocumentStatus] = mapped_column(Enum(DocumentStatus, native_enum=False))
    filename: Mapped[str] = mapped_column(String(255))
    file_extension: Mapped[str] = mapped_column(String(20))
    media_type: Mapped[str] = mapped_column(String(120))
    storage_path: Mapped[str] = mapped_column(String(500))
    page_count: Mapped[int | None] = mapped_column(Integer(), nullable=True)

    workspace: Mapped["Workspace"] = relationship(back_populates="documents")
    versions: Mapped[list["DocumentVersion"]] = relationship(back_populates="document", cascade="all, delete-orphan")
    jobs: Mapped[list["ProcessingJob"]] = relationship(back_populates="document")


class DocumentVersion(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "document_versions"

    document_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("documents.id", ondelete="CASCADE"), index=True)
    version_number: Mapped[int] = mapped_column(Integer(), default=1)
    checksum: Mapped[str | None] = mapped_column(String(64), nullable=True)
    raw_text: Mapped[str] = mapped_column(Text())
    cleaned_text: Mapped[str] = mapped_column(Text())
    section_index: Mapped[list[dict[str, object]]] = mapped_column(JSON(), default=list)

    document: Mapped[Document] = relationship(back_populates="versions")
    sections: Mapped[list["DocumentSection"]] = relationship(
        back_populates="document_version",
        cascade="all, delete-orphan",
    )


class DocumentSection(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "document_sections"

    document_version_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("document_versions.id", ondelete="CASCADE"),
        index=True,
    )
    sequence: Mapped[int] = mapped_column(Integer())
    heading: Mapped[str | None] = mapped_column(String(255), nullable=True)
    content: Mapped[str] = mapped_column(Text())
    word_count: Mapped[int] = mapped_column(Integer())
    source_locator: Mapped[dict[str, object]] = mapped_column(JSON(), default=dict)
    attributes: Mapped[dict[str, object]] = mapped_column(JSON(), default=dict)

    document_version: Mapped[DocumentVersion] = relationship(back_populates="sections")


class ProcessingJob(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "processing_jobs"

    workspace_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("workspaces.id", ondelete="CASCADE"), index=True)
    document_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("documents.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    job_type: Mapped[ProcessingJobType] = mapped_column(Enum(ProcessingJobType, native_enum=False))
    status: Mapped[ProcessingJobStatus] = mapped_column(Enum(ProcessingJobStatus, native_enum=False))
    error_message: Mapped[str | None] = mapped_column(Text(), nullable=True)
    diagnostics: Mapped[dict[str, object]] = mapped_column(JSON(), default=dict)

    workspace: Mapped["Workspace"] = relationship(back_populates="processing_jobs")
    document: Mapped[Document | None] = relationship(back_populates="jobs")
