#!/usr/bin/env python3
"""Validate repository JSON Schemas, examples, and evidence references."""

import json
import re
import sys
from pathlib import Path
from typing import Any

from jsonschema.validators import validator_for


ROOT = Path(__file__).resolve().parents[1]

EXAMPLE_SCHEMA_PAIRS = (
    ("candidate-profile.example.json", "candidate-profile.schema.json"),
    ("preferences.example.json", "preferences.schema.json"),
    ("suitability-analysis.example.json", "suitability-analysis.schema.json"),
)
PROFILE_EVIDENCE_SECTIONS = (
    "skills",
    "experience",
    "projects",
    "education",
    "languages",
)
ANALYSIS_EVIDENCE_SECTIONS = ("matches", "gaps", "unknowns")
EVIDENCE_ID_PATTERN = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


class SemanticValidationError(ValueError):
    """Raised when valid JSON fails cross-document data contract checks."""


def load_json(path: Path) -> Any:
    """Load a JSON document from a repository path."""
    with path.open(encoding="utf-8") as file:
        return json.load(file)


def check_schema(schema: dict[str, Any]) -> Any:
    """Check a schema using the validator for its declared JSON Schema draft."""
    if "$schema" not in schema:
        raise ValueError("JSON Schema document must declare `$schema`")

    validator_class = validator_for(schema, default=None)
    if validator_class is None:
        raise ValueError(f"Unsupported JSON Schema draft: {schema['$schema']}")

    validator_class.check_schema(schema)
    return validator_class


def validate_document(schema: dict[str, Any], document: Any) -> None:
    """Validate one instance against a schema; semantic checks are separate."""
    check_schema(schema)(schema).validate(document)


def collect_evidence_ids(profile: dict[str, Any]) -> set[str]:
    """Return unique evidence IDs, rejecting duplicates across all sections."""
    evidence_ids: set[str] = set()
    for section in PROFILE_EVIDENCE_SECTIONS:
        for item in profile.get(section, []):
            evidence_id = item["evidence_id"]
            if not EVIDENCE_ID_PATTERN.fullmatch(evidence_id):
                raise SemanticValidationError(
                    f"Invalid evidence_id in {section}: {evidence_id!r}"
                )
            if evidence_id in evidence_ids:
                raise SemanticValidationError(
                    f"Duplicate evidence_id across candidate profile: {evidence_id}"
                )
            evidence_ids.add(evidence_id)
    return evidence_ids


def validate_analysis_semantics(
    analysis: dict[str, Any], profile: dict[str, Any]
) -> None:
    """Check profile identity and evidence references after schema validation."""
    if analysis["profile_id"] != profile["profile_id"]:
        raise SemanticValidationError(
            "Analysis profile_id does not match candidate profile profile_id"
        )

    profile_ids = collect_evidence_ids(profile)
    for section in ANALYSIS_EVIDENCE_SECTIONS:
        for item in analysis.get(section, []):
            for evidence_id in item.get("evidence_ids", []):
                if not EVIDENCE_ID_PATTERN.fullmatch(evidence_id):
                    raise SemanticValidationError(
                        f"Invalid evidence_id in {section}: {evidence_id!r}"
                    )
                if evidence_id not in profile_ids:
                    raise SemanticValidationError(
                        f"Unresolved evidence_id in {section}: {evidence_id}"
                    )


def validate_repository(root: Path = ROOT) -> tuple[int, int]:
    """Validate all schemas and JSON examples, then check evidence semantics."""
    schema_documents: dict[str, dict[str, Any]] = {}
    schema_count = 0
    for schema_path in sorted((root / "schemas").glob("*.schema.json")):
        schema = load_json(schema_path)
        check_schema(schema)
        schema_documents[schema_path.name] = schema
        schema_count += 1

    examples: dict[str, Any] = {}
    for example_name, schema_name in EXAMPLE_SCHEMA_PAIRS:
        example = load_json(root / "examples" / example_name)
        validate_document(schema_documents[schema_name], example)
        examples[example_name] = example

    profile = examples["candidate-profile.example.json"]
    analysis = examples["suitability-analysis.example.json"]
    collect_evidence_ids(profile)
    validate_analysis_semantics(analysis, profile)
    return schema_count, len(EXAMPLE_SCHEMA_PAIRS)


def main() -> int:
    try:
        schema_count, example_count = validate_repository()
    except Exception as error:
        print(f"Validation failed: {error}", file=sys.stderr)
        return 1

    print(
        f"Validation passed: {schema_count} schemas, {example_count} JSON examples, "
        "and evidence ID semantics."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
