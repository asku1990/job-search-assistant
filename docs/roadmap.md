# Roadmap

## Phase 1 — Repository Foundation (implemented)

English project documentation, repository guidance, MIT license, JSON Schemas, synthetic examples, and a prompt template.

## Phase 2, Step 1 — Data Contract Refinement (implemented)

Candidate profiles support optional names, stable evidence IDs, categorized experience and projects, and analysis evidence references.

## Phase 2, Step 2 — Manual analysis MVP (implemented)

The [importable n8n workflow](../workflows/README.md) accepts manually supplied candidate-profile JSON, preferences JSON, and job-description text. It returns validated, evidence-based suitability analysis for human review. Credentials are configured in n8n.

**Acceptance:** synthetic inputs run successfully; output validates; matches cite profile evidence; gaps and unknowns are distinguished; job-description text and model output are treated as untrusted; no application is submitted.

## Follow-up improvements (planned)

- Load profile and preferences from local JSON files through an explicitly configured n8n file-access mechanism.
- Generate tailored CVs, cover letters, and other application materials in Finnish and English, with human approval.
- Discover suitable opportunities from permitted sources.
- Track applications and generate reports.
- Evaluate whether PostgreSQL is needed if local JSON files no longer meet actual needs.

Each feature needs its own requirements and privacy review before implementation. These items are not part of Phase 1 or the MVP workflow.
