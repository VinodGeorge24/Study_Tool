# StudyFoundry PRD

## Product goal

Help students turn their own course materials and sample exams into grounded study assets that feel specific to their class, not generic AI content.

## Core users

- students preparing for quizzes, midterms, and finals
- students with fragmented study materials across notes, slides, PDFs, and old exams
- later: tutors and instructors assembling guided review material

## Primary workflow

1. Create a workspace for a course or exam.
2. Upload source materials and tag each file as content or sample exam.
3. Process files into structured sections with traceability.
4. Review extracted topics and workspace coverage.
5. Generate study assets such as flashcards, study guides, or practice exams.
6. Study in-app or take a practice test.
7. Review performance and regenerate weak areas.

## MVP success criteria

- file upload works reliably for `pdf`, `docx`, `txt`, and `pptx`
- parsed sections are stored with source locators
- generation requests can target a workspace with explicit configuration
- the architecture cleanly separates parsing, extraction, pattern analysis, generation, and evaluation
- the UI makes the workspace-to-study flow obvious

## Differentiators

- sample exam pattern analysis, not just flashcard generation
- source-grounded outputs with provenance metadata
- explicit evaluation layer for support, duplication, and style alignment

## Non-goals for the first pass

- billing
- advanced auth
- mobile app
- OCR-heavy document handling
- real-time collaboration

