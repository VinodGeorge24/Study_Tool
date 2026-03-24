# StudyFoundry Architecture

## Decision summary

- Build in the current repository as a greenfield monorepo.
- Use Next.js for the student-facing product layer.
- Use FastAPI for the API and study-intelligence orchestration.
- Keep study intelligence as a separate Python package inside the backend so it can later become a worker or standalone service without rewriting the product layer.

## System layers

### Product layer

Responsibilities:

- workspaces and course organization
- document upload and tagging
- generation request APIs
- study and test-taking UI
- persistence of user-facing study assets

Primary code:

- `apps/web`
- `apps/api/src/app`

### Study-intelligence engine

Responsibilities:

- file parsing
- document normalization and sectioning
- knowledge extraction
- sample exam pattern analysis
- generation prompt assembly
- artifact evaluation

Primary code:

- `apps/api/src/study_engine`

## Data model overview

### Core entities

- `workspace`: a course or study unit
- `document`: uploaded source file with role metadata such as `content` or `sample_exam`
- `document_version`: extracted text snapshot and structural metadata for a document
- `document_section`: normalized section/span records for traceability
- `processing_job`: async-friendly bookkeeping for ingestion and future background tasks

### Intelligence entities

- `topic`: extracted topic candidates at workspace scope
- `fact_unit`: atomic grounded facts with support metadata
- `exam_pattern_profile`: extracted features from sample exams

### Generation entities

- `generation_run`: a generation request plus configuration and diagnostics
- `study_asset`: saved flashcard set, quiz, review sheet, or practice exam
- `study_asset_item`: individual card or question with explanation and source references

## Ingestion pipeline

1. User uploads a file and tags it as course content or sample exam.
2. API stores the binary through a storage abstraction.
3. Parser dispatch selects a parser based on extension and media type.
4. Parser returns normalized text blocks with source locators.
5. Ingestion service stores:
   - raw text and cleaned text in `document_version`
   - traceable sections in `document_section`
   - job status and diagnostics in `processing_job`
6. A baseline extraction pass derives initial topics and fact units from the parsed sections.
7. Downstream intelligence stages can consume the stored sections without rereading the binary file.

## Sample exam pattern analysis design

The exam-pattern subsystem should produce an `exam_pattern_profile` with:

- question type distribution
- average and median question length
- command verbs
- topic emphasis
- distractor style markers for MCQ-heavy exams
- section structure templates
- answer format expectations
- inferred cognitive demand distribution

The initial scaffold keeps this as a typed service boundary so later implementations can combine deterministic parsing and model-assisted classification.

## Generation pipeline design

1. Select source documents or workspace scope.
2. Build a grounded context pack from facts, topics, and sections.
3. Optionally merge in an `exam_pattern_profile`.
4. Generate candidate study items through task-specific prompt templates.
5. Run evaluation checks:
   - support strength
   - duplicate detection
   - answerability
   - coverage balance
   - exam-style alignment when applicable
6. Persist accepted items as `study_asset_item` records with source references.

## Evaluation strategy

Short term:

- enforce required source references
- flag unsupported or weakly supported content
- reject near-duplicates
- store diagnostics on generation runs
- expose extracted topics and fact previews so the workspace UI can be inspected before generation

Later:

- automatic groundedness scoring
- question difficulty calibration
- exam-style similarity metrics
- human feedback loops for regeneration quality

## Infrastructure notes

- PostgreSQL is the source of truth.
- Local file storage is abstracted so S3-compatible storage can replace it later.
- Background processing is represented in the schema now and can move to a real worker once ingestion and generation workloads justify it.
