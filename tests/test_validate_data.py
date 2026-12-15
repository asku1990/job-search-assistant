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

    def test_unresolved_analysis_evidence_reference_is_rejected(self):
        invalid_analysis = copy.deepcopy(self.analysis)
        invalid_analysis["matches"][0]["evidence_ids"] = ["missing-evidence"]
        with self.assertRaises(validate_data.SemanticValidationError):
            validate_data.validate_analysis_references(invalid_analysis, self.profile)


if __name__ == "__main__":
    unittest.main()
