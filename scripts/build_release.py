#!/usr/bin/env python3
"""Build portable skill and plugin archives for a tagged release."""

from __future__ import annotations

import hashlib
import json
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "horse-report"
SKILL = PLUGIN / "skills" / "horse-report"
DIST = ROOT / "dist"


def add_tree(archive: zipfile.ZipFile, source: Path, prefix: str) -> None:
    for path in sorted(source.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts or path.name == ".DS_Store":
            continue
        archive.write(path, Path(prefix) / path.relative_to(source))


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    manifest = json.loads(
        (PLUGIN / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8")
    )
    version = manifest["version"]
    DIST.mkdir(parents=True, exist_ok=True)

    skill_archive = DIST / f"horse-report-skill-v{version}.zip"
    plugin_archive = DIST / f"horse-report-plugin-v{version}.zip"

    with zipfile.ZipFile(skill_archive, "w", zipfile.ZIP_DEFLATED) as archive:
        add_tree(archive, SKILL, "horse-report")
    with zipfile.ZipFile(plugin_archive, "w", zipfile.ZIP_DEFLATED) as archive:
        add_tree(archive, PLUGIN, "horse-report")

    checksums = DIST / "SHA256SUMS"
    checksums.write_text(
        "".join(
            f"{sha256(path)}  {path.name}\n"
            for path in (plugin_archive, skill_archive)
        ),
        encoding="utf-8",
    )
    print(skill_archive)
    print(plugin_archive)
    print(checksums)


if __name__ == "__main__":
    main()
