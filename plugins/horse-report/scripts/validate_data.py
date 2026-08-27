#!/usr/bin/env python3
"""Validate bundled Horse Report Phase 2 source registries and evidence records."""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse


ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
CLAIM_STATUSES = {
    "confirmed",
    "probable",
    "reported",
    "inferred",
    "unresolved",
    "excluded",
    "temporary",
}
COMPLETENESS = {"complete", "best_effort", "partial", "blocked"}
AUTHORITY_TIERS = {"registry", "official", "primary_industry", "secondary", "lead_only"}
ACCESS_METHODS = {"web", "interactive_browser", "authenticated_browser", "api", "manual"}
CLAIM_DOMAINS = {
    "identity",
    "pedigree",
    "race",
    "sale",
    "produce",
    "covering",
    "residence",
    "status",
    "connection",
    "market",
    "other",
}
SOURCE_TYPES = {
    "registry",
    "racing_authority",
    "sale_company",
    "farm_or_club",
    "official_connection",
    "trade_press",
    "database",
    "social",
    "other",
}
ACCESS_STATUSES = {"opened", "authenticated", "user_supplied", "unavailable"}
USABLE_ACCESS_STATUSES = {"opened", "authenticated", "user_supplied"}


def load_json(path: Path) -> object:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"{path}: {exc}") from exc


def is_date(value: object) -> bool:
    if not isinstance(value, str):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def is_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlparse(value)
    if parsed.scheme != "https" or not parsed.netloc:
        return False
    return parsed.hostname != "example.invalid"


def require_object(value: object, label: str, errors: list[str]) -> dict:
    if not isinstance(value, dict):
        errors.append(f"{label} must be an object")
        return {}
    return value


def unique_ids(items: object, label: str, errors: list[str]) -> set[str]:
    if not isinstance(items, list):
        errors.append(f"{label} must be an array")
        return set()
    if not items:
        errors.append(f"{label} must be a non-empty array")
    seen: set[str] = set()
    for index, item in enumerate(items):
        if not isinstance(item, dict):
            errors.append(f"{label}[{index}] must be an object")
            continue
        item_id = item.get("id")
        if not isinstance(item_id, str) or not ID_RE.fullmatch(item_id):
            errors.append(f"{label}[{index}].id is missing or invalid")
        elif item_id in seen:
            errors.append(f"{label} contains duplicate id {item_id!r}")
        else:
            seen.add(item_id)
    return seen


def validate_registry(value: object) -> tuple[list[str], set[str], dict[str, str]]:
    errors: list[str] = []
    root = require_object(value, "registry", errors)
    if root.get("schema_version") != "0.1.0":
        errors.append("registry.schema_version must be 0.1.0")
    if not is_date(root.get("updated_on")):
        errors.append("registry.updated_on must be YYYY-MM-DD")
    sources = root.get("sources")
    source_ids = unique_ids(sources, "sources", errors)
    tiers: dict[str, str] = {}
    if isinstance(sources, list):
        for index, source in enumerate(sources):
            if not isinstance(source, dict):
                continue
            prefix = f"sources[{index}]"
            source_id = source.get("id")
            if isinstance(source_id, str):
                tier = source.get("authority_tier")
                if isinstance(tier, str):
                    tiers[source_id] = tier
            if not source.get("name"):
                errors.append(f"{prefix}.name is required")
            if not is_url(source.get("base_url")):
                errors.append(f"{prefix}.base_url must be an HTTPS URL")
            if source.get("authority_tier") not in AUTHORITY_TIERS:
                errors.append(f"{prefix}.authority_tier is invalid")
            for field in ("jurisdictions", "roles", "access_methods", "languages"):
                if not isinstance(source.get(field), list) or not source[field]:
                    errors.append(f"{prefix}.{field} must be a non-empty array")
                elif any(not isinstance(item, str) or not item for item in source[field]):
                    errors.append(f"{prefix}.{field} must contain non-empty strings")
                elif len(source[field]) != len(set(source[field])):
                    errors.append(f"{prefix}.{field} must not contain duplicates")
            methods = source.get("access_methods")
            if isinstance(methods, list) and set(methods) - ACCESS_METHODS:
                errors.append(f"{prefix}.access_methods contains an invalid value")
    return errors, source_ids, tiers


def validate_record(
    value: object,
    source_ids: set[str] | None = None,
    source_tiers: dict[str, str] | None = None,
) -> list[str]:
    errors: list[str] = []
    root = require_object(value, "record", errors)
    if root.get("schema_version") != "0.1.0":
        errors.append("record.schema_version must be 0.1.0")

    subject = require_object(root.get("subject"), "subject", errors)
    if not isinstance(subject.get("name"), str) or not subject["name"].strip():
        errors.append("subject.name is required")

    research = require_object(root.get("research"), "research", errors)
    for field in ("as_of_date", "retrieved_on"):
        if not is_date(research.get(field)):
            errors.append(f"research.{field} must be YYYY-MM-DD")
    if not isinstance(research.get("scope"), str) or not research["scope"].strip():
        errors.append("research.scope is required")
    if research.get("completeness") not in COMPLETENESS:
        errors.append("research.completeness is invalid")

    evidence = root.get("evidence")
    evidence_ids = unique_ids(evidence, "evidence", errors)
    evidence_sources: dict[str, str] = {}
    evidence_access: dict[str, str] = {}
    if isinstance(evidence, list):
        for index, item in enumerate(evidence):
            if not isinstance(item, dict):
                continue
            prefix = f"evidence[{index}]"
            item_id = item.get("id")
            source_id = item.get("source_id")
            if isinstance(item_id, str) and isinstance(source_id, str):
                evidence_sources[item_id] = source_id
                access_status = item.get("access_status")
                if isinstance(access_status, str):
                    evidence_access[item_id] = access_status
            if not isinstance(source_id, str) or not ID_RE.fullmatch(source_id):
                errors.append(f"{prefix}.source_id is missing or invalid")
            elif source_ids is not None and source_id not in source_ids:
                errors.append(f"{prefix}.source_id {source_id!r} is not in the source registry")
            if not is_url(item.get("url")):
                errors.append(f"{prefix}.url must be a real HTTPS URL")
            if not is_date(item.get("retrieved_on")):
                errors.append(f"{prefix}.retrieved_on must be YYYY-MM-DD")
            if item.get("published_on") is not None and not is_date(item.get("published_on")):
                errors.append(f"{prefix}.published_on must be YYYY-MM-DD")
            if item.get("source_type") not in SOURCE_TYPES:
                errors.append(f"{prefix}.source_type is invalid")
            if item.get("access_status") not in ACCESS_STATUSES:
                errors.append(f"{prefix}.access_status is invalid")

    claims = root.get("claims")
    claim_ids = unique_ids(claims, "claims", errors)
    if isinstance(claims, list):
        for index, claim in enumerate(claims):
            if not isinstance(claim, dict):
                continue
            prefix = f"claims[{index}]"
            if not isinstance(claim.get("field"), str) or not claim["field"].strip():
                errors.append(f"{prefix}.field is required")
            if claim.get("domain") not in CLAIM_DOMAINS:
                errors.append(f"{prefix}.domain is invalid")
            if "value" not in claim:
                errors.append(f"{prefix}.value is required")
            if claim.get("status") not in CLAIM_STATUSES:
                errors.append(f"{prefix}.status is invalid")
            if claim.get("effective_date") is not None and not is_date(claim.get("effective_date")):
                errors.append(f"{prefix}.effective_date must be YYYY-MM-DD")
            refs = claim.get("evidence_ids")
            if not isinstance(refs, list) or not refs:
                errors.append(f"{prefix}.evidence_ids must be a non-empty array")
                continue
            if any(not isinstance(ref, str) or not ID_RE.fullmatch(ref) for ref in refs):
                errors.append(f"{prefix}.evidence_ids must contain valid IDs")
                continue
            if len(refs) != len(set(refs)):
                errors.append(f"{prefix}.evidence_ids must not contain duplicates")
            missing = sorted(set(refs) - evidence_ids)
            if missing:
                errors.append(f"{prefix} references missing evidence: {', '.join(missing)}")
            if claim.get("status") == "confirmed" and source_tiers is not None:
                tiers = {
                    source_tiers.get(evidence_sources.get(ref, ""))
                    for ref in refs
                    if ref in evidence_sources
                    and evidence_access.get(ref) in USABLE_ACCESS_STATUSES
                }
                if not tiers.intersection({"registry", "official", "primary_industry"}):
                    errors.append(
                        f"{prefix} is confirmed but has no opened registry, official, or primary-industry evidence"
                    )

    conflicts = root.get("conflicts", [])
    if not isinstance(conflicts, list):
        errors.append("conflicts must be an array")
    else:
        for index, conflict in enumerate(conflicts):
            if not isinstance(conflict, dict):
                errors.append(f"conflicts[{index}] must be an object")
                continue
            refs = conflict.get("claim_ids")
            if not isinstance(refs, list) or not refs:
                errors.append(f"conflicts[{index}].claim_ids must be a non-empty array")
            elif any(not isinstance(ref, str) or not ID_RE.fullmatch(ref) for ref in refs):
                errors.append(f"conflicts[{index}].claim_ids must contain valid IDs")
            else:
                if len(refs) != len(set(refs)):
                    errors.append(f"conflicts[{index}].claim_ids must not contain duplicates")
                missing = sorted(set(refs) - claim_ids)
                if missing:
                    errors.append(f"conflicts[{index}] references missing claims: {', '.join(missing)}")
            if not isinstance(conflict.get("note"), str) or not conflict["note"].strip():
                errors.append(f"conflicts[{index}].note is required")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="Source registry or horse-record JSON file")
    parser.add_argument("--sources", type=Path, help="Source registry used to validate evidence source IDs")
    args = parser.parse_args()

    try:
        value = load_json(args.path)
        source_ids: set[str] | None = None
        source_tiers: dict[str, str] | None = None
        if args.sources:
            registry = load_json(args.sources)
            registry_errors, source_ids, source_tiers = validate_registry(registry)
            if registry_errors:
                raise ValueError("source registry is invalid:\n- " + "\n- ".join(registry_errors))

        if isinstance(value, dict) and "sources" in value:
            errors, _, _ = validate_registry(value)
            kind = "source registry"
        else:
            errors = validate_record(value, source_ids, source_tiers)
            kind = "horse evidence record"
    except ValueError as exc:
        print(f"Validation failed:\n- {exc}")
        return 1

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Validation passed: {kind} {args.path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
