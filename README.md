# Job Search Assistant

![Status](https://img.shields.io/badge/status-under%20development-orange)
![License](https://img.shields.io/badge/license-MIT-blue)

AI-assisted job search and application automation using n8n, structured data, and LLM workflows.

## Project Status

**Manual analysis MVP implemented.** Paste a job description into the n8n form to compare it with a candidate profile and preferences. The workflow validates inputs and output, checks evidence references, and displays an English report for human review in the browser.

**Planned:** automatic local-file loading, job discovery, document generation, and application tracking.

## Repository contents

- `docs/` — requirements, architecture, roadmap, and privacy guidance.
- `schemas/` — JSON Schemas for candidate profiles, preferences, and analysis results.
- `examples/` — synthetic data for development and validation.
- `prompts/` — English prompt template; application materials may eventually be Finnish or English.
- `workflows/` — importable n8n workflow and setup instructions.

## Local use and n8n

Follow the [workflow setup instructions](workflows/README.md) to import the workflow, connect a Gemini credential, and run it with synthetic data. The workflow accepts manual input and does not need access to host project files.

Before using real data, complete the checklist in [Privacy](docs/privacy.md).

## Schema validation

Schemas use JSON Schema Draft 2020-12. Python and `jsonschema` are development-only validation tools. The n8n workflow uses embedded JavaScript validators and does not require Python.

From the repository root, install the validator and run all checks:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/validate_data.py
python -m unittest discover -s tests -v
```

The script checks each schema against its declared draft, validates every synthetic JSON example, then separately checks profile identity, evidence ID uniqueness, and analysis references. See [Architecture](docs/architecture.md) for the corresponding runtime checks.

## Documentation

- [Requirements](docs/requirements.md)
- [Architecture](docs/architecture.md)
- [Roadmap](docs/roadmap.md)
- [Privacy and security](docs/privacy.md)

This project is licensed under the [MIT License](LICENSE).
