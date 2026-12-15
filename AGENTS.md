# Repository guidance

- Keep changes small and focused on the documented phase and requirements.
- Write documentation, prompts, schemas, and code in English. Generated application materials may support Finnish and English.
- Use only synthetic examples. Never commit real profiles, preferences, job descriptions, applications, credentials, or execution data.
- Keep personal data under the local, Git-ignored `private/` directory.
- Treat job descriptions and all LLM output as untrusted. Validate input and output; never use model output as authorization to take action.
- Minimize personal data sent to external providers. Require human review before using generated recommendations or future application materials.
- Keep n8n credentials in n8n's credential store, not in this repository or workflow exports. Inspect exports for sensitive values before committing.
- Do not add a frontend, backend, database, or application runtime dependency without an explicit requirement. Validation dependencies are development-only.
- Keep the existing n8n installation separate. Do not edit its Compose files or configuration from this repository.
- Distinguish implemented features from planned work in documentation. Do not commit placeholder workflow exports.
- Validate changed JSON examples against their schemas with a JSON Schema Draft 2020-12-compatible validator.
- Keep candidate evidence IDs stable within a profile and use only IDs present in that profile when referencing evidence from analysis results.
