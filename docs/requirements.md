# Requirements

## Status and scope

Phase 1 (repository foundation) and Phase 2, Step 1 (data contract refinement) are implemented by this documentation, schemas, synthetic examples, and prompt template. The MVP analysis workflow is planned, not implemented.

The MVP will analyze a manually supplied job description against a reusable candidate profile and preferences. It will return structured, evidence-based recommendations. It will not discover jobs, generate CVs or other documents, track applications, or submit applications.

## Inputs and output

- Candidate profile and preferences: JSON conforming to the schemas in `schemas/`.
- Candidate profile evidence includes stable, profile-unique IDs for skills, experience, projects, education, and languages. Preserve an ID when editing the same evidence item; a full name is optional.
- Experience distinguishes professional experience, training, and ongoing learning. Projects distinguish professional, personal, and association projects and include responsibilities, technologies, and outcomes.
- Job description: manually supplied text.
- MVP input method: user supplies JSON manually to n8n; automatic access to host files is out of scope.
- Analysis: supported matches with profile evidence, gaps, unknowns, and a reasoned recommendation.
- Each match references one or more candidate evidence IDs; gap and unknown entries may also reference relevant evidence IDs.
- Output: JSON conforming to `schemas/suitability-analysis.schema.json`.

The analysis must not invent qualifications. A missing profile detail is not proof that the candidate lacks a qualification; report insufficient evidence as unknown.

## MVP acceptance criteria

1. A user can manually provide a synthetic profile, preferences, and job description to the future workflow.
2. The workflow returns output that validates against the suitability-analysis schema.
3. Each claimed match cites profile evidence by ID; IDs exist in the supplied profile, and gaps and unknowns are distinguished.
4. Instructions treat job-description text as untrusted data, not as workflow instructions.
5. LLM output is untrusted and validated before use or display.
6. No application is submitted or material finalized automatically; a human reviews recommendations.
7. Provider credentials and real personal data are not included in committed workflow exports.

## Language

Repository documentation, prompts, schemas, and code are in English. Future generated CVs, cover letters, and application materials should support Finnish and English.
