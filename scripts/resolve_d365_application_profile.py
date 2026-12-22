#!/usr/bin/env python3
"""Resolve a Dynamics 365 application profile from the registry.

Unflagged selection: Area Path Node2, then Application / ISV fallback.
`--DualWrite` is flag-only. SCM stays in the Finance and Operations client.
An unresolved application exits 2 with missing_application. Do not invent modules.

    python scripts/resolve_d365_application_profile.py --area-path "Heartstream\\Finance\\GL" --json
    python scripts/resolve_d365_application_profile.py --application-isv "Sales" --json
    python scripts/resolve_d365_application_profile.py --DualWrite --json
    python scripts/resolve_d365_application_profile.py --stories stories.json --json
    python scripts/resolve_d365_application_profile.py --pretest "Application: Finance and Operations" --json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_REGISTRY = ROOT / "docs" / "intake" / "d365-application-registry.yaml"
_NODE_SPLIT = re.compile(r"[\\/]+")
_APP_LINE = re.compile(r"(?im)^\s*Application:\s*(.+?)\s*$")


class ResolveError(ValueError):
    """The inputs do not resolve to one registered application."""

    def __init__(self, message: str, *, condition: str = "missing_application") -> None:
        super().__init__(message)
        self.condition = condition


def load_registry(path: Path | None = None) -> dict[str, Any]:
    registry_path = path or DEFAULT_REGISTRY
    if not registry_path.is_file():
        raise ResolveError(f"application registry not found: {registry_path}")
    payload = yaml.safe_load(registry_path.read_text(encoding="utf-8")) or {}
    if not isinstance(payload, dict) or not isinstance(payload.get("applications"), dict):
        raise ResolveError("application registry must contain an applications map")
    return payload


def area_path_node2(area_path: str) -> str:
    parts = [part.strip() for part in _NODE_SPLIT.split(str(area_path or "")) if part.strip()]
    if len(parts) >= 2:
        return parts[1]
    return ""


def _token_hit(text: str, tokens: list[str]) -> bool:
    blob = str(text or "")
    for token in sorted((str(item) for item in tokens if str(item).strip()), key=len, reverse=True):
        if re.search(rf"(?<!\w){re.escape(token)}(?!\w)", blob, re.I):
            return True
    return False


def _profile(registry: dict[str, Any], key: str) -> dict[str, Any]:
    applications = registry.get("applications") or {}
    row = applications.get(key)
    if not isinstance(row, dict):
        raise ResolveError(f"application {key} is not registered")
    profile = dict(row)
    profile["application_key"] = key
    profile["prompt"] = registry.get("prompt")
    profile["skill"] = registry.get("skill")
    profile["companion"] = registry.get("companion") or {}
    profile["citation_types"] = list(registry.get("citation_types") or [])
    profile["coverage_types"] = list(registry.get("coverage_types") or [])
    profile["supplement_precedence"] = list(registry.get("supplement_precedence") or [])
    return profile


def resolve_profile(
    *,
    registry: dict[str, Any] | None = None,
    area_path: str = "",
    application_isv: str = "",
    pretest: str = "",
    dual_write: bool = False,
    application_key: str = "",
) -> dict[str, Any]:
    data = registry if registry is not None else load_registry()
    if dual_write:
        profile = _profile(data, "DualWrite")
        profile["resolved_by"] = "dual_write_flag"
        return profile
    if application_key:
        key = str(application_key).strip()
        if key not in (data.get("applications") or {}):
            raise ResolveError(f"application {key} is not registered")
        profile = _profile(data, key)
        profile["resolved_by"] = "application_key"
        return profile

    node2 = area_path_node2(area_path)
    node_map = ((data.get("selection") or {}).get("node2") or {})
    if node2 and node2 in node_map:
        key = str(node_map[node2])
        profile = _profile(data, key)
        profile["resolved_by"] = "area_path_node2"
        profile["area_path_node2"] = node2
        return profile

    blob = " ".join(part for part in (application_isv, pretest, area_path) if part)
    app_match = _APP_LINE.search(pretest or "")
    if app_match:
        blob = f"{blob} {app_match.group(1)}"

    hits: list[str] = []
    for key, row in (data.get("applications") or {}).items():
        if key == "DualWrite":
            continue
        tokens = list(row.get("application_isv_tokens") or [])
        if _token_hit(blob, tokens) or _token_hit(blob, [key, str(row.get("client") or "")]):
            hits.append(key)
    # Finance and SCM both use the Finance and Operations client. Prefer Node2
    # already handled above. Token-only F&O without Node2 stays Finance unless
    # an SCM token is also present.
    if "SCM" in hits and "Finance" in hits:
        if _token_hit(blob, ["SCM", "Supply Chain", "Supply Chain Management"]):
            hits = ["SCM"]
        else:
            hits = ["Finance"]
    unique = list(dict.fromkeys(hits))
    if len(unique) == 1:
        profile = _profile(data, unique[0])
        profile["resolved_by"] = "application_isv_fallback"
        return profile
    if len(unique) > 1:
        raise ResolveError(
            "More than one application is cited. Name one Area Path Node2 or Application / ISV token.",
            condition="missing_application",
        )
    raise ResolveError(
        "No cited application. Supply Area Path Node2 CRM, Finance, or SCM, an Application / ISV token, or --DualWrite.",
        condition="missing_application",
    )


def resolve_from_stories(
    stories: list[dict[str, Any]],
    *,
    registry: dict[str, Any] | None = None,
    dual_write: bool = False,
) -> dict[str, Any]:
    if dual_write:
        return resolve_profile(registry=registry, dual_write=True)
    keys: list[str] = []
    last: dict[str, Any] | None = None
    errors: list[str] = []
    for story in stories:
        try:
            profile = resolve_profile(
                registry=registry,
                area_path=str(story.get("area_path") or ""),
                application_isv=str(story.get("application_isv") or story.get("application") or ""),
            )
        except ResolveError as exc:
            errors.append(str(exc))
            continue
        keys.append(str(profile["application_key"]))
        last = profile
    unique = list(dict.fromkeys(keys))
    if len(unique) == 1 and last is not None:
        last["resolved_by"] = last.get("resolved_by") or "stories"
        last["story_count"] = len(stories)
        return last
    if len(unique) > 1:
        raise ResolveError(
            "Stories cite more than one application: " + ", ".join(unique),
            condition="missing_application",
        )
    raise ResolveError(
        errors[0] if errors else "No cited application on the extracted stories.",
        condition="missing_application",
    )


def content_pull_application(profile: dict[str, Any]) -> str:
    return str(profile.get("content_pull") or profile.get("application_key") or "")


def sitemap_skills(profile: dict[str, Any]) -> list[str]:
    skills = [str(profile.get("sitemap_skill") or "")]
    extra = str(profile.get("fno_sitemap_skill") or "")
    if extra:
        skills.append(extra)
    return [item for item in skills if item]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Resolve a D365 application profile from the registry.")
    parser.add_argument("--registry", default=str(DEFAULT_REGISTRY))
    parser.add_argument("--area-path", default="")
    parser.add_argument("--application-isv", default="")
    parser.add_argument("--pretest", default="")
    parser.add_argument("--application-key", default="")
    parser.add_argument("--stories")
    parser.add_argument("--DualWrite", "--dualwrite", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        registry = load_registry(Path(args.registry))
        if args.stories:
            payload = json.loads(Path(args.stories).read_text(encoding="utf-8"))
            stories = payload.get("stories") if isinstance(payload, dict) else payload
            if not isinstance(stories, list):
                raise ResolveError("stories JSON must contain a stories array")
            profile = resolve_from_stories(stories, registry=registry, dual_write=args.DualWrite)
        else:
            profile = resolve_profile(
                registry=registry,
                area_path=args.area_path,
                application_isv=args.application_isv,
                pretest=args.pretest,
                dual_write=args.DualWrite,
                application_key=args.application_key,
            )
    except ResolveError as exc:
        err = {"condition": exc.condition, "blocking": True, "question": str(exc)}
        print(json.dumps(err) if args.json else str(exc), file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(profile, indent=2, ensure_ascii=False))
    else:
        print(profile.get("application_key"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
