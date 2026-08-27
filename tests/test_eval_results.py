from __future__ import annotations

import importlib.util
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check_eval_results.py"
SPEC = importlib.util.spec_from_file_location("check_eval_results", SCRIPT)
assert SPEC and SPEC.loader
CHECK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECK)


class EvalResultTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        path = ROOT / "evals" / "evals.json"
        cls.definitions = json.loads(path.read_text(encoding="utf-8"))

    def valid_results(self) -> dict:
        cases = []
        for definition in self.definitions["evals"]:
            assertions = [
                {"index": index, "grade": "pass", "reason": "Test grade."}
                for index, _ in enumerate(definition["assertions"])
            ]
            cases.append(
                {
                    "id": definition["id"],
                    "name": definition["name"],
                    "overall": "pass",
                    "artifacts": [f"{definition['name']}.md"],
                    "assertions": assertions,
                    "notes": "Synthetic validator fixture.",
                }
            )
        return {
            "schema_version": "0.1.0",
            "release": "v0.1.0",
            "eval_suite_version": self.definitions["version"],
            "run_date": "2026-08-27",
            "environment": "Synthetic validator fixture",
            "scope": "full",
            "cases": cases,
        }

    def test_complete_result_passes(self) -> None:
        self.assertEqual(CHECK.validate(self.definitions, self.valid_results()), [])

    def test_later_plugin_release_can_reuse_same_eval_suite(self) -> None:
        results = self.valid_results()
        results["release"] = "v0.1.1"
        self.assertEqual(CHECK.validate(self.definitions, results), [])

    def test_missing_case_fails(self) -> None:
        results = self.valid_results()
        results["cases"].pop()
        errors = CHECK.validate(self.definitions, results)
        self.assertTrue(any("missing eval results" in error for error in errors))

    def test_targeted_regression_can_validate_selected_cases(self) -> None:
        results = self.valid_results()
        results["release"] = "v0.1.1"
        results["scope"] = "targeted"
        results["base_release"] = "v0.1.0"
        results["cases"] = [results["cases"][6], results["cases"][10]]
        self.assertEqual(CHECK.validate(self.definitions, results), [])

    def test_targeted_regression_requires_base_release(self) -> None:
        results = self.valid_results()
        results["release"] = "v0.1.1"
        results["scope"] = "targeted"
        results["cases"] = [results["cases"][6]]
        errors = CHECK.validate(self.definitions, results)
        self.assertTrue(any("require a valid base_release" in error for error in errors))

    def test_overall_must_match_grades(self) -> None:
        results = self.valid_results()
        results["cases"][0]["assertions"][0]["grade"] = "fail"
        errors = CHECK.validate(self.definitions, results)
        self.assertTrue(any("overall is inconsistent" in error for error in errors))

    def test_private_artifact_path_fails(self) -> None:
        results = self.valid_results()
        results["cases"][0]["artifacts"] = ["/tmp/report.md"]
        errors = CHECK.validate(self.definitions, results)
        self.assertTrue(any("must not contain private" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
