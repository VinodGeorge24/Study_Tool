from __future__ import annotations

import hashlib
import uuid

from fastapi import HTTPException, UploadFile, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models import (
    Document,
    DocumentKind,
    DocumentSection,
    DocumentStatus,
    DocumentVersion,
    FactUnit,
    ProcessingJob,
    ProcessingJobStatus,
    ProcessingJobType,
    SupportLevel,
    Topic,
    Workspace,
)
from app.services.storage import LocalFileStorage
from study_engine.contracts.extraction import FactCandidate, TopicCandidate
from study_engine.extraction.service import BaselineKnowledgeExtractor
from study_engine.parsing.service import ParsingService


class IngestionService:
    def __init__(self) -> None:
        settings = get_settings()
        self.storage = LocalFileStorage(settings.uploads_dir)
        self.parsing_service = ParsingService()
        self.knowledge_extractor = BaselineKnowledgeExtractor()

    async def ingest_upload(
        self,
        session: Session,
        workspace_id: uuid.UUID,
        file: UploadFile,
        kind: DocumentKind,
    ) -> Document:
        workspace = session.get(Workspace, workspace_id)
        if workspace is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workspace not found.")

        filename = file.filename or "uploaded-file"
        extension = filename.rsplit(".", maxsplit=1)[-1].lower() if "." in filename else ""
        media_type = file.content_type or "application/octet-stream"

        document = Document(
            workspace_id=workspace_id,
            kind=kind,
            status=DocumentStatus.PROCESSING,
            filename=filename,
            file_extension=extension,
            media_type=media_type,
            storage_path="pending",
        )
        job = ProcessingJob(
            workspace_id=workspace_id,
            job_type=ProcessingJobType.INGESTION,
            status=ProcessingJobStatus.RUNNING,
            diagnostics={},
        )
        document.jobs.append(job)
        session.add(document)
        session.commit()
        session.refresh(document)
        session.refresh(job)

        try:
            payload = await file.read()
            stored_path = self.storage.save(workspace_id, document.id, filename, payload)
            parsed = self.parsing_service.parse(stored_path)

            document.storage_path = str(stored_path)
            document.page_count = parsed.metadata.get("page_count")
            document.status = DocumentStatus.READY

            version = DocumentVersion(
                document_id=document.id,
                version_number=1,
                checksum=hashlib.sha256(payload).hexdigest(),
                raw_text=parsed.raw_text,
                cleaned_text=parsed.cleaned_text,
                section_index=[
                    {
                        "sequence": index,
                        "heading": section.heading,
                        "locator": section.source_locator,
                    }
                    for index, section in enumerate(parsed.sections, start=1)
                ],
            )
            session.add(version)
            session.flush()

            for index, section in enumerate(parsed.sections, start=1):
                session.add(
                    DocumentSection(
                        document_version_id=version.id,
                        sequence=index,
                        heading=section.heading,
                        content=section.content,
                        word_count=len(section.content.split()),
                        source_locator=section.source_locator,
                        attributes=section.attributes,
                    )
                )

            topic_candidates = self.knowledge_extractor.extract_topics(parsed)
            fact_candidates = self.knowledge_extractor.extract_facts(parsed)
            self._persist_topics(session, workspace_id, document.id, topic_candidates)
            self._persist_facts(session, workspace_id, document.id, fact_candidates)

            job.status = ProcessingJobStatus.COMPLETED
            job.diagnostics = {
                **parsed.metadata,
                "topic_count": len(topic_candidates),
                "fact_count": len(fact_candidates),
            }
            session.commit()
            session.refresh(document)
            return document
        except Exception as exc:
            session.rollback()
            document = session.get(Document, document.id)
            job = session.get(ProcessingJob, job.id)
            if document is not None:
                document.status = DocumentStatus.FAILED
            if job is not None:
                job.status = ProcessingJobStatus.FAILED
                job.error_message = str(exc)
            session.commit()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Document ingestion failed: {exc}",
            ) from exc

    def list_documents(self, session: Session, workspace_id: uuid.UUID) -> list[Document]:
        if session.get(Workspace, workspace_id) is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workspace not found.")

        statement = (
            select(Document)
            .where(Document.workspace_id == workspace_id)
            .order_by(Document.created_at.desc())
        )
        return list(session.scalars(statement))

    def _persist_topics(
        self,
        session: Session,
        workspace_id: uuid.UUID,
        document_id: uuid.UUID,
        topic_candidates: list[TopicCandidate],
    ) -> None:
        existing_topics = {
            topic.title.casefold(): topic
            for topic in session.scalars(select(Topic).where(Topic.workspace_id == workspace_id))
        }

        for candidate in topic_candidates:
            key = candidate.title.casefold()
            source_locator = candidate.metadata.get("source_locator")
            if key in existing_topics:
                topic = existing_topics[key]
                topic.confidence = max(topic.confidence, candidate.confidence)
                if candidate.summary and not topic.summary:
                    topic.summary = candidate.summary

                metadata_json = dict(topic.metadata_json or {})
                document_ids = list(metadata_json.get("source_document_ids", []))
                if str(document_id) not in document_ids:
                    document_ids.append(str(document_id))
                metadata_json["source_document_ids"] = document_ids

                locators = list(metadata_json.get("source_locators", []))
                if source_locator and source_locator not in locators:
                    locators.append(source_locator)
                metadata_json["source_locators"] = locators
                metadata_json["sources"] = sorted(
                    {*(metadata_json.get("sources", [])), candidate.metadata.get("source", "baseline")}
                )
                topic.metadata_json = metadata_json
                continue

            topic = Topic(
                workspace_id=workspace_id,
                title=candidate.title,
                summary=candidate.summary,
                confidence=candidate.confidence,
                metadata_json={
                    "source_document_ids": [str(document_id)],
                    "source_locators": [source_locator] if source_locator else [],
                    "sources": [candidate.metadata.get("source", "baseline")],
                },
            )
            session.add(topic)
            existing_topics[key] = topic

    def _persist_facts(
        self,
        session: Session,
        workspace_id: uuid.UUID,
        document_id: uuid.UUID,
        fact_candidates: list[FactCandidate],
    ) -> None:
        for candidate in fact_candidates:
            session.add(
                FactUnit(
                    workspace_id=workspace_id,
                    document_id=document_id,
                    fact_type=candidate.fact_type,
                    content=candidate.content,
                    support_level=SupportLevel(candidate.support_level),
                    confidence=candidate.confidence,
                    source_locator=candidate.source_locator,
                )
            )
