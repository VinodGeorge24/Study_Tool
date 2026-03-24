# StudyFoundry Data Model

## Workspace layer

- `workspaces`: top-level course or study container
- `documents`: uploaded files with role, status, and storage metadata
- `document_versions`: extracted text snapshots for each document
- `document_sections`: normalized text segments with source locators
- `processing_jobs`: ingestion and future background-job status records

## Intelligence layer

- `topics`: workspace-scoped topic candidates
- `fact_units`: grounded facts with support level and confidence
- `exam_pattern_profiles`: extracted style and structure profiles from sample exams

## Generation layer

- `generation_runs`: requests to create flashcards, exams, question banks, or review sheets
- `study_assets`: saved generated sets
- `study_asset_items`: individual cards or questions with source references and explanations

## Modeling principles

- preserve traceability from generated outputs back to source sections
- keep inference strength explicit via support levels
- store request payloads and diagnostics so generation quality can be audited
- keep room for later additions such as spaced repetition, confidence tracking, and analytics

