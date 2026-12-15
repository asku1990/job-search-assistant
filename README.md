# Job Search Assistant

![Status](https://img.shields.io/badge/status-under%20development-orange)
![License](https://img.shields.io/badge/license-MIT-blue)

AI-assisted job search and application automation using n8n, structured data, and LLM workflows.

## Project Status

**Under active development.** Phase 1 — Repository Foundation and Phase 2, Step 1 — Data Contract Refinement are implemented. The Python data validator is included; the manual job-analysis workflow remains planned.

**Planned, not implemented:** manual job-description analysis workflow. No workflow export, automated analysis, job discovery, document generation, or application tracking is included yet.

## Repository contents

- `docs/` — requirements, architecture, roadmap, and privacy guidance.
- `schemas/` — JSON Schemas for candidate profiles, preferences, and analysis results.
- `examples/` — synthetic data for development and validation.
- `prompts/` — English prompt template; application materials may eventually be Finnish or English.
- `workflows/` — workflow documentation only; no workflow is implemented yet.

## Local use and n8n

The existing n8n Docker installation is separate from this repository. A container cannot directly read host project files unless an explicit file-access mechanism is configured. The initial MVP will therefore accept the candidate profile, preferences, and job description as manual JSON input. Automated local-file loading is a follow-up improvement, not part of the MVP.

Do not modify the existing n8n installation as part of Phase 1. Before using real data in a future workflow, complete the checklist in [Privacy](docs/privacy.md).

## Schema validation

Schemas use JSON Schema Draft 2020-12. Python and `jsonschema` are development-only validation tools, not runtime requirements. Future n8n workflows and other applications can use the technology-independent JSON contracts without depending on Python.

From the repository root, install the validator and run all checks:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/validate_data.py
python -m unittest discover -s tests -v
```

The script checks each schema against its declared draft, validates every synthetic JSON example, then separately checks profile identity, evidence ID uniqueness, and analysis references. Future workflows must validate input and output against their contracts and enforce semantic integrity at runtime; they do not need to use Python. See [Architecture](docs/architecture.md).

## Documentation

- [Requirements](docs/requirements.md)
- [Architecture](docs/architecture.md)
- [Roadmap](docs/roadmap.md)
- [Privacy and security](docs/privacy.md)

This project is licensed under the [MIT License](LICENSE).
