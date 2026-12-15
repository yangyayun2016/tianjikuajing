# -*- coding: utf-8 -*-
import unittest

from helpers import ROOT, SCRIPTS, load_json
from lib.validate import ValidationError, validate_input, validate_or_raise


class SchemaTests(unittest.TestCase):
    def test_sample_input_validates(self):
        data = load_json(ROOT / "examples/sample-input.json")
        errors = validate_input(data)
        self.assertEqual(errors, [], errors)

    def test_meta_only_validates(self):
        data = load_json(SCRIPTS / "tests/fixtures/meta_only.json")
        self.assertEqual(validate_input(data), [])

    def test_partial_sif_validates(self):
        data = load_json(SCRIPTS / "tests/fixtures/partial_sif.json")
        self.assertEqual(validate_input(data), [])

    def test_missing_meta_fails(self):
        errors = validate_input({"keywords": {}})
        self.assertTrue(any("meta" in e for e in errors))

    def test_missing_required_meta_fields_fail(self):
        errors = validate_input({"meta": {"product_name_zh": "测试"}})
        joined = " ".join(errors)
        self.assertIn("marketplace", joined)
        self.assertIn("report_date", joined)

    def test_empty_required_field_fails(self):
        errors = validate_input({
            "meta": {
                "product_name_zh": "",
                "marketplace": "US",
                "report_date": "2026-12-04",
            }
        })
        self.assertTrue(any("product_name_zh" in e for e in errors))

    def test_wrong_meta_type_fails(self):
        errors = validate_input({
            "meta": {
                "product_name_zh": "测试",
                "marketplace": "US",
                "report_date": "2026-12-04",
                "sop_is_decision_gate": "yes",
            }
        })
        self.assertTrue(any("sop_is_decision_gate" in e for e in errors))

    def test_validate_or_raise(self):
        with self.assertRaises(ValidationError):
            validate_or_raise({"meta": {}})


if __name__ == "__main__":
    unittest.main()
