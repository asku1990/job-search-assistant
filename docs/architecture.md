# Architecture

## Phase 1: repository foundation

The repository foundation consists of JSON Schemas, synthetic examples, documentation, and an English prompt template.

## MVP flow

Candidate profile and preferences set in n8n plus job-description text entered in a form → input validation → model analysis → structured parsing and output validation → browser report for human review. The validated JSON remains available in the **Validate Analysis** node; the report formats it without another model call.

The existing n8n Docker installation is separate from this repository. A container cannot access host files merely because they exist in the project directory; file access requires an explicitly configured mechanism such as a mounted volume and appropriate node permissions. The MVP avoids that dependency by using manual JSON input. Automated local file loading is a follow-up improvement.

Keep credentials in n8n's credential store. Sanitize workflow exports before committing them. Review n8n execution-history settings before processing real data; execution records may contain inputs and model outputs.

## Data and validation

Schemas use JSON Schema Draft 2020-12. Candidate profile evidence items have stable, profile-unique `evidence_id` values in lowercase hyphen-separated format (for example, `experience-sql-learning`); preserve an ID when updating the same item. Analysis references use the same format. Professional experience, training, and ongoing learning are distinguished from professional, personal, and association projects. Projects capture responsibilities, technologies, and outcomes. Full name is optional. These structured fields make later PostgreSQL migration possible without introducing a database or migration framework now. The schemas describe data contracts, not a complete relational model.

Python and `jsonschema` are development-only validation tools. `scripts/validate_data.py` checks schema definitions and validates synthetic JSON examples. In n8n, embedded Draft 2020-12 validators check the candidate profile and preferences before the model call and the parsed analysis after it. Code nodes also reject blank job descriptions, duplicate profile evidence IDs, mismatched profile IDs, and unknown analysis evidence references.

Treat external job descriptions as untrusted input. Treat LLM output as untrusted too: parse it, validate its structure against the schema, escape its text before rendering it as HTML, and have a person review its claims before use. Schema validity does not establish factual accuracy or safety.

Do not send more profile data to an external provider than needed for a specific analysis. The user must consider the selected provider's data handling and retention practices.
