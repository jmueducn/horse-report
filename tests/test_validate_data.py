from __future__ import annotations

import importlib.util
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "plugins" / "horse-report" / "scripts" / "validate_data.py"
SPEC = importlib.util.spec_from_file_location("validate_data", SCRIPT)
assert SPEC and SPEC.loader
VALIDATE_DATA = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATE_DATA)


class ValidateDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        path = ROOT / "plugins" / "horse-report" / "data" / "source-registry.json"
        cls.registry = json.loads(path.read_text(encoding="utf-8"))
        cls.registry_errors, cls.source_ids, cls.source_tiers = VALIDATE_DATA.validate_registry(
            cls.registry
        )

    def valid_record(self) -> dict:
        return {
            "schema_version": "0.1.0",
            "subject": {"name": "Synthetic Test Mare", "country_suffix": "JPN"},
            "research": {
                "as_of_date": "2026-08-27",
                "retrieved_on": "2026-08-27",
                "scope": "Validator fixture only; not a real horse record.",
                "completeness": "partial",
            },
            "claims": [
                {
                    "id": "claim.status",
                    "domain": "status",
                    "field": "fixture_status",
                    "value": "test-only",
                    "status": "confirmed",
                    "evidence_ids": ["evidence.jra"],
                }
            ],
            "evidence": [
                {
                    "id": "evidence.jra",
                    "source_id": "jra",
                    "url": "https://www.jra.go.jp/",
                    "retrieved_on": "2026-08-27",
                    "source_type": "racing_authority",
                    "access_status": "opened",
                    "summary": "Synthetic validator fixture; this does not assert a horse fact.",
                }
            ],
            "conflicts": [],
        }

    def test_checked_in_registry_is_valid(self) -> None:
        self.assertEqual(self.registry_errors, [])

    def test_registry_requires_snapshot_date(self) -> None:
        registry = dict(self.registry)
        registry.pop("updated_on")
        errors, _, _ = VALIDATE_DATA.validate_registry(registry)
        self.assertTrue(any("registry.updated_on" in error for error in errors))

    def test_valid_record_passes(self) -> None:
        errors = VALIDATE_DATA.validate_record(
            self.valid_record(), self.source_ids, self.source_tiers
        )
        self.assertEqual(errors, [])

    def test_missing_evidence_reference_fails(self) -> None:
        record = self.valid_record()
        record["claims"][0]["evidence_ids"] = ["evidence.missing"]
        errors = VALIDATE_DATA.validate_record(record, self.source_ids, self.source_tiers)
        self.assertTrue(any("missing evidence" in error for error in errors))

    def test_social_only_cannot_confirm_a_claim(self) -> None:
        record = self.valid_record()
        record["evidence"][0].update(
            {
                "source_id": "x-attributed",
                "url": "https://x.com/example/status/1",
                "source_type": "social",
            }
        )
        errors = VALIDATE_DATA.validate_record(record, self.source_ids, self.source_tiers)
        self.assertTrue(any("confirmed but has no opened" in error for error in errors))

    def test_unavailable_official_page_cannot_confirm_a_claim(self) -> None:
        record = self.valid_record()
        record["evidence"][0]["access_status"] = "unavailable"
        errors = VALIDATE_DATA.validate_record(record, self.source_ids, self.source_tiers)
        self.assertTrue(any("confirmed but has no opened" in error for error in errors))

    def test_unknown_source_fails(self) -> None:
        record = self.valid_record()
        record["evidence"][0]["source_id"] = "unknown-source"
        errors = VALIDATE_DATA.validate_record(record, self.source_ids, self.source_tiers)
        self.assertTrue(any("not in the source registry" in error for error in errors))

    def test_empty_claims_and_evidence_fail(self) -> None:
        record = self.valid_record()
        record["claims"] = []
        record["evidence"] = []
        errors = VALIDATE_DATA.validate_record(record, self.source_ids, self.source_tiers)
        self.assertTrue(any("claims must be a non-empty array" in error for error in errors))
        self.assertTrue(any("evidence must be a non-empty array" in error for error in errors))

    def test_invalid_evidence_reference_type_fails_cleanly(self) -> None:
        record = self.valid_record()
        record["claims"][0]["evidence_ids"] = [{"not": "an id"}]
        errors = VALIDATE_DATA.validate_record(record, self.source_ids, self.source_tiers)
        self.assertTrue(any("must contain valid IDs" in error for error in errors))

    def test_invalid_access_status_cannot_confirm_a_claim(self) -> None:
        record = self.valid_record()
        record["evidence"][0]["access_status"] = "maybe-opened"
        errors = VALIDATE_DATA.validate_record(record, self.source_ids, self.source_tiers)
        self.assertTrue(any("access_status is invalid" in error for error in errors))
        self.assertTrue(any("confirmed but has no opened" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
