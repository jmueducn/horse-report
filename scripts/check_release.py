#!/usr/bin/env python3
"""Run dependency-free structural checks for the public horse-report package."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "horse-report"
SKILL = PLUGIN / "skills" / "horse-report"
MANIFEST = PLUGIN / ".codex-plugin" / "plugin.json"
MARKETPLACE = ROOT / ".agents" / "plugins" / "marketplace.json"
EVALS = ROOT / "evals" / "evals.json"


def load_json(path: Path, errors: list[str]) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"{path.relative_to(ROOT)}: {exc}")
        return {}
    if not isinstance(value, dict):
        errors.append(f"{path.relative_to(ROOT)} must contain a JSON object")
        return {}
    return value


def check_skill(errors: list[str]) -> None:
    path = SKILL / "SKILL.md"
    if not path.is_file():
        errors.append("missing skills/horse-report/SKILL.md")
        return

    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, flags=re.DOTALL)
    if not match:
        errors.append("SKILL.md has no valid YAML-style frontmatter block")
        return

    keys = []
    for line in match.group(1).splitlines():
        if line and not line.startswith((" ", "\t", "#")) and ":" in line:
            keys.append(line.split(":", 1)[0].strip())
    if keys != ["name", "description"]:
        errors.append(f"SKILL.md frontmatter keys must be name, description; found {keys}")
    if "name: horse-report" not in match.group(1):
        errors.append("SKILL.md name must be horse-report")

    required_references = re.findall(r"`(references/[^`]+\.md)`", text)
    for relative in sorted(set(required_references)):
        if not (SKILL / relative).is_file():
            errors.append(f"SKILL.md references missing file: {relative}")


def check_manifests(errors: list[str]) -> None:
    manifest = load_json(MANIFEST, errors)
    marketplace = load_json(MARKETPLACE, errors)
    evals = load_json(EVALS, errors)

    if manifest.get("name") != "horse-report":
        errors.append("plugin manifest name must be horse-report")
    if manifest.get("skills") != "./skills/":
        errors.append("plugin manifest skills path must be ./skills/")
    version = manifest.get("version")
    if not isinstance(version, str) or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        errors.append("plugin manifest version must be plain semantic versioning")
    if manifest.get("license") != "Apache-2.0":
        errors.append("plugin manifest license must match LICENSE")

    entries = marketplace.get("plugins")
    if not isinstance(entries, list) or len(entries) != 1:
        errors.append("marketplace must contain exactly one plugin entry")
    elif entries[0].get("name") != "horse-report":
        errors.append("marketplace plugin name must be horse-report")
    elif entries[0].get("source", {}).get("path") != "./plugins/horse-report":
        errors.append("marketplace source path must be ./plugins/horse-report")

    if evals.get("skill_name") != "horse-report":
        errors.append("eval suite skill_name must be horse-report")
    if evals.get("version") != version:
        errors.append("eval suite version must match plugin manifest version")
    cases = evals.get("evals")
    if not isinstance(cases, list) or len(cases) < 12:
        errors.append("eval suite must contain at least 12 cases")
        return

    ids = [case.get("id") for case in cases if isinstance(case, dict)]
    names = [case.get("name") for case in cases if isinstance(case, dict)]
    if len(ids) != len(set(ids)):
        errors.append("eval IDs must be unique")
    if len(names) != len(set(names)):
        errors.append("eval names must be unique")
    for index, case in enumerate(cases):
        if not isinstance(case, dict):
            errors.append(f"eval {index} must be an object")
            continue
        for field in ("name", "prompt", "expected_output"):
            if not isinstance(case.get(field), str) or not case[field].strip():
                errors.append(f"eval {index} has no {field}")
        assertions = case.get("assertions")
        if not isinstance(assertions, list) or not assertions:
            errors.append(f"eval {index} has no assertions")


def check_public_hygiene(errors: list[str]) -> None:
    forbidden = [
        re.compile(r"/Users/[^/\s]+/"),
        re.compile(r"/private/tmp/"),
        re.compile(r"BEGIN [A-Z ]*PRIVATE KEY"),
        re.compile(r"(?i)(api[_-]?key|password|secret)\s*[:=]\s*['\"][^'\"]+"),
    ]
    allowed_suffixes = {".md", ".json", ".yaml", ".yml", ".py", ".txt"}
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in allowed_suffixes:
            continue
        if path.resolve() == Path(__file__).resolve():
            continue
        if ".git" in path.parts or "dist" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for pattern in forbidden:
            if pattern.search(text):
                errors.append(
                    f"{path.relative_to(ROOT)} matches forbidden public-content pattern {pattern.pattern}"
                )


def main() -> int:
    errors: list[str] = []
    check_skill(errors)
    check_manifests(errors)
    check_public_hygiene(errors)
    if errors:
        print("Release checks failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Release checks passed: one plugin, one skill, 12 real-horse evaluations.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
