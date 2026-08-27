#!/usr/bin/env python3
"""Validate a reviewed result file against evals/evals.json."""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parents[1]
EVALS = ROOT / "evals" / "evals.json"
GRADES = {"pass", "fail", "blocked"}


def load_object(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return value


def valid_date(value: object) -> bool:
    if not isinstance(value, str):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def expected_overall(grades: list[str]) -> str:
    if "fail" in grades:
        return "fail"
    if "blocked" in grades:
        return "blocked"
    return "pass"


def validate(definitions: dict, results: dict) -> list[str]:
    errors: list[str] = []
    if results.get("schema_version") != "0.1.0":
        errors.append("schema_version must be 0.1.0")
    release = results.get("release")
    if not isinstance(release, str) or not re.fullmatch(r"v\d+\.\d+\.\d+", release):
        errors.append("release must identify the tested plugin release")
    if results.get("eval_suite_version") != definitions.get("version"):
        errors.append(f"eval_suite_version must be {definitions.get('version')}")
    if not valid_date(results.get("run_date")):
        errors.append("run_date must be YYYY-MM-DD")
    if not isinstance(results.get("environment"), str) or not results["environment"].strip():
        errors.append("environment is required")
    scope = results.get("scope")
    if scope not in {"full", "targeted"}:
        errors.append("scope must be full or targeted")
    base_release = results.get("base_release")
    if scope == "targeted":
        if not isinstance(base_release, str) or not re.fullmatch(r"v\d+\.\d+\.\d+", base_release):
            errors.append("targeted results require a valid base_release")
        elif base_release == release:
            errors.append("targeted results must use a different base_release")
    elif base_release is not None:
        errors.append("base_release is only valid for targeted results")

    eval_cases = definitions.get("evals")
    result_cases = results.get("cases")
    if not isinstance(eval_cases, list) or not isinstance(result_cases, list):
        errors.append("definitions.evals and results.cases must be arrays")
        return errors

    expected = {case.get("id"): case for case in eval_cases if isinstance(case, dict)}
    seen: set[int] = set()
    for position, case in enumerate(result_cases):
        if not isinstance(case, dict):
            errors.append(f"cases[{position}] must be an object")
            continue
        case_id = case.get("id")
        prefix = f"cases[{position}]"
        if not isinstance(case_id, int) or case_id not in expected:
            errors.append(f"{prefix}.id is not in evals.json")
            continue
        if case_id in seen:
            errors.append(f"duplicate result for eval id {case_id}")
            continue
        seen.add(case_id)
        definition = expected[case_id]
        if case.get("name") != definition.get("name"):
            errors.append(f"{prefix}.name does not match eval id {case_id}")

        assertions = case.get("assertions")
        expected_assertions = definition.get("assertions")
        if not isinstance(assertions, list) or not isinstance(expected_assertions, list):
            errors.append(f"{prefix}.assertions must be an array")
            continue
        if len(assertions) != len(expected_assertions):
            errors.append(
                f"{prefix} has {len(assertions)} grades; expected {len(expected_assertions)}"
            )
        indexes: list[int] = []
        grades: list[str] = []
        for assertion_position, assertion in enumerate(assertions):
            if not isinstance(assertion, dict):
                errors.append(f"{prefix}.assertions[{assertion_position}] must be an object")
                continue
            index = assertion.get("index")
            grade = assertion.get("grade")
            indexes.append(index) if isinstance(index, int) else None
            grades.append(grade) if isinstance(grade, str) else None
            if index != assertion_position:
                errors.append(
                    f"{prefix}.assertions[{assertion_position}].index must be {assertion_position}"
                )
            if grade not in GRADES:
                errors.append(f"{prefix}.assertions[{assertion_position}].grade is invalid")
            if not isinstance(assertion.get("reason"), str) or not assertion["reason"].strip():
                errors.append(f"{prefix}.assertions[{assertion_position}].reason is required")

        if len(grades) == len(assertions) and case.get("overall") != expected_overall(grades):
            errors.append(f"{prefix}.overall is inconsistent with its assertion grades")
        artifacts = case.get("artifacts")
        if not isinstance(artifacts, list):
            errors.append(f"{prefix}.artifacts must be an array")
        else:
            for artifact in artifacts:
                if not isinstance(artifact, str) or not artifact:
                    errors.append(f"{prefix}.artifacts contains an invalid filename")
                    continue
                path = PurePosixPath(artifact)
                if path.is_absolute() or ".." in path.parts:
                    errors.append(f"{prefix}.artifacts must not contain private or parent paths")
        if not isinstance(case.get("notes"), str):
            errors.append(f"{prefix}.notes must be a string")

    missing = sorted(set(expected) - seen) if scope == "full" else []
    extra_count = len(result_cases) - len(seen)
    if missing:
        errors.append(f"missing eval results for ids: {', '.join(map(str, missing))}")
    if extra_count > 0:
        errors.append(f"results contain {extra_count} invalid or duplicate case entries")
    if scope == "targeted" and not seen:
        errors.append("targeted results must contain at least one valid case")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("result", type=Path)
    args = parser.parse_args()
    try:
        errors = validate(load_object(EVALS), load_object(args.result))
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"Evaluation result validation failed:\n- {exc}")
        return 1
    if errors:
        print("Evaluation result validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Evaluation result validation passed: {args.result}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
