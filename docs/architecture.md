# Architecture

## Phase 1: repository foundation

The repository contains JSON Schemas, synthetic examples, documentation, and an English prompt template. It contains no executable application and no n8n workflow export yet.

## Planned MVP flow

Manual JSON input (candidate profile and preferences) plus manually supplied job-description text → provider-configured LLM analysis → schema validation → human review.

The existing n8n Docker installation is separate from this repository. A container cannot access host files merely because they exist in the project directory; file access requires an explicitly configured mechanism such as a mounted volume and appropriate node permissions. The MVP avoids that dependency by using manual JSON input. Automated local file loading is a follow-up improvement.

Keep credentials in n8n's credential store. Sanitize workflow exports before committing them. Review n8n execution-history settings before processing real data; execution records may contain inputs and model outputs.

## Data and validation

Schemas use JSON Schema Draft 2020-12. Stable identifiers and explicit structured fields make later PostgreSQL migration possible without introducing a database or migration framework now. The schemas describe data contracts, not a complete relational model.

There are no project runtime dependencies. For development, validate example JSON with a Draft 2020-12-compatible validator available in the environment. This is a development check, not a runtime dependency.

Treat external job descriptions as untrusted input. Treat LLM output as untrusted too: parse it, validate its structure against the schema, and have a person review its claims before use. Schema validity does not establish factual accuracy or safety.

Do not send more profile data to an external provider than needed for a specific analysis. The user must consider the selected provider's data handling and retention practices.
