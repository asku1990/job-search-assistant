import copy
import sys
import unittest
from pathlib import Path

from jsonschema.exceptions import SchemaError, ValidationError


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import validate_data  # noqa: E402


class ValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.profile_schema = validate_data.load_json(
            ROOT / "schemas" / "candidate-profile.schema.json"
        )
        cls.profile = validate_data.load_json(
            ROOT / "examples" / "candidate-profile.example.json"
        )
        cls.analysis = validate_data.load_json(
            ROOT / "examples" / "suitability-analysis.example.json"
        )

    def test_all_schemas_examples_and_references_validate(self):
        self.assertEqual(validate_data.validate_repository(ROOT), (3, 3))

    def test_candidate_full_name_is_optional(self):
        candidate = copy.deepcopy(self.profile)
        candidate.pop("full_name", None)
        validate_data.validate_document(self.profile_schema, candidate)

    def test_schema_rejects_invalid_candidate_document(self):
        invalid_candidate = copy.deepcopy(self.profile)
        invalid_candidate["projects"][0]["project_type"] = "employment"
        with self.assertRaises(ValidationError):
            validate_data.validate_document(self.profile_schema, invalid_candidate)

    def test_schema_rejects_invalid_schema_definition(self):
        invalid_schema = {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "type": "not-a-json-schema-type",
        }
        with self.assertRaises(SchemaError):
            validate_data.check_schema(invalid_schema)

    def test_duplicate_evidence_ids_are_rejected_across_sections(self):
        duplicate_profile = copy.deepcopy(self.profile)
        duplicate_profile["projects"][0]["evidence_id"] = duplicate_profile[
            "skills"
        ][0]["evidence_id"]
        with self.assertRaises(validate_data.SemanticValidationError):
            validate_data.collect_evidence_ids(duplicate_profile)

    def test_missing_profile_evidence_id_is_rejected(self):
        invalid_candidate = copy.deepcopy(self.profile)
        invalid_candidate["skills"][0].pop("evidence_id")
        with self.assertRaises(ValidationError):
            validate_data.validate_document(self.profile_schema, invalid_candidate)

    def test_empty_or_invalid_profile_evidence_id_is_rejected(self):
        for evidence_id in ("", "   ", "Skill_Python"):
            with self.subTest(evidence_id=evidence_id):
                invalid_candidate = copy.deepcopy(self.profile)
                invalid_candidate["skills"][0]["evidence_id"] = evidence_id
                with self.assertRaises(ValidationError):
                    validate_data.validate_document(
                        self.profile_schema, invalid_candidate
                    )

    def test_invalid_experience_type_is_rejected(self):
        invalid_candidate = copy.deepcopy(self.profile)
        invalid_candidate["experience"][0]["experience_type"] = "employment"
        with self.assertRaises(ValidationError):
            validate_data.validate_document(self.profile_schema, invalid_candidate)

    def test_missing_or_empty_match_evidence_ids_are_rejected(self):
        for evidence_ids in (None, []):
            with self.subTest(evidence_ids=evidence_ids):
                invalid_analysis = copy.deepcopy(self.analysis)
                if evidence_ids is None:
                    invalid_analysis["matches"][0].pop("evidence_ids")
                else:
                    invalid_analysis["matches"][0]["evidence_ids"] = evidence_ids
                with self.assertRaises(ValidationError):
                    validate_data.validate_document(
                        validate_data.load_json(
                            ROOT / "schemas" / "suitability-analysis.schema.json"
                        ),
                        invalid_analysis,
                    )

    def test_analysis_profile_id_must_match_candidate_profile(self):
        mismatched_analysis = copy.deepcopy(self.analysis)
        mismatched_analysis["profile_id"] = "different-profile"
        with self.assertRaises(validate_data.SemanticValidationError):
            validate_data.validate_analysis_semantics(
                mismatched_analysis, self.profile
            )

    def test_unresolved_analysis_evidence_references_are_rejected(self):
        for section in ("matches", "gaps", "unknowns"):
            with self.subTest(section=section):
                invalid_analysis = copy.deepcopy(self.analysis)
                invalid_analysis[section].append(
                    {
                        "requirement": "Example requirement",
                        "evidence": "Example evidence",
                        "reason": "Example reason",
                        "evidence_ids": ["missing-evidence"],
                    }
                )
                if section == "matches":
                    invalid_analysis[section][-1].pop("reason")
                with self.assertRaises(validate_data.SemanticValidationError):
                    validate_data.validate_analysis_semantics(
                        invalid_analysis, self.profile
                    )

    def test_invalid_analysis_evidence_id_format_is_rejected(self):
        invalid_analysis = copy.deepcopy(self.analysis)
        invalid_analysis["matches"][0]["evidence_ids"] = ["  "]
        with self.assertRaises(validate_data.SemanticValidationError):
            validate_data.validate_analysis_semantics(invalid_analysis, self.profile)


if __name__ == "__main__":
    unittest.main()
