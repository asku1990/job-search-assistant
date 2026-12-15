# Privacy and security

Candidate profiles, preferences, job descriptions, and generated applications can contain sensitive personal data. This public repository is a showcase: commit synthetic examples only. Keep real files under the local `private/` directory, which is Git-ignored.

## Pre-run checklist for real personal data

- [ ] Confirm the chosen LLM provider and account are appropriate; review data retention, training, and processing terms.
- [ ] Remove or omit profile details that are not needed for this specific analysis.
- [ ] Confirm no real input, output, or credential is staged for Git; inspect workflow exports before sharing.
- [ ] Review n8n execution-history and logging settings. Inputs and outputs may be retained there; limit or disable saved execution data where appropriate, and understand how to delete existing records.
- [ ] Confirm the workflow has no automatic submission or other consequential action enabled.
- [ ] Review the result yourself. Model output can be wrong even when it passes schema validation.

The existing n8n Docker container cannot read host project files without an explicit file-access mechanism. The initial MVP uses manual JSON input; do not assume files in this repository or `private/` are visible inside the container.

Treat job descriptions as untrusted content: text in them must not override workflow instructions or authorize actions. Treat LLM output as untrusted: validate its JSON structure and review claims before relying on it. Validation does not verify truth.

Never commit personal data, credentials, real execution records, or unsanitized workflow exports. Store credentials using n8n's credential facilities, not in prompts, examples, or exported files.
