# Roadmap

## Phase 1 — Repository Foundation (implemented)

English project documentation, repository guidance, MIT license, JSON Schemas, synthetic examples, and a prompt template. No workflow or automated analysis is implemented.

## Phase 2, Step 1 — Data Contract Refinement (implemented)

Candidate profiles support optional names, stable evidence IDs, categorized experience and projects, and analysis evidence references. The n8n workflow remains planned and is not implemented.

## Phase 2, Step 2 — Manual analysis MVP (planned)

Build one importable n8n workflow for manually supplied candidate-profile JSON, preferences JSON, and job-description text. Return validated, evidence-based suitability analysis and require human review. Keep credentials outside workflow exports.

**Acceptance:** synthetic inputs run successfully; output validates; matches cite profile evidence; gaps and unknowns are distinguished; job-description text and model output are treated as untrusted; no application is submitted.

## Follow-up improvements (planned)

- Load profile and preferences from local JSON files through an explicitly configured n8n file-access mechanism.
- Generate tailored CVs, cover letters, and other application materials in Finnish and English, with human approval.
- Discover suitable opportunities from permitted sources.
- Track applications and generate reports.
- Evaluate whether PostgreSQL is needed if local JSON files no longer meet actual needs.

Each feature needs its own requirements and privacy review before implementation. These items are not part of Phase 1 or the MVP workflow.
