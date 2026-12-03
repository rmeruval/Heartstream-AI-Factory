#!/usr/bin/env python3
"""Resolve one /execute-test-steps-playwright application flag.

Reads playwright_execution.applications from .cursor/config.yaml.
One known flag prints JSON and exits 0. A missing flag, an unknown flag,
or more than one flag exits 2. The operator does not type the URL.

    python scripts/resolve_playwright_application.py --argument --CRM
    python scripts/resolve_playwright_application.py --FNO
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import yaml

ROOT = Path(__file__).resolve().parents[1]
import sys as _sys  # noqa: E402
_sys.path.insert(0, str(Path(__file__).resolve().parent))
from tool_paths import asset  # noqa: E402

DEFAULT_CONFIG = asset("config.yaml")
_RESERVED = {"--json", "--config", "--argument"}


class ResolveError(ValueError):
    """The flag does not resolve to one registry entry."""


def load_applications(config_path: Path) -> dict[str, dict[str, Any]]:
    data = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
    block = data.get("playwright_execution") or {}
    applications = block.get("applications") or {}
    if not isinstance(applications, dict) or not applications:
        raise ResolveError(f"playwright_execution.applications is missing in {config_path}")
    return applications


def _flag_key(flag: str) -> str:
    text = str(flag or "").strip()
    if text.startswith("--"):
        text = text[2:]
    return text.lower()


def registered_arguments(applications: dict[str, dict[str, Any]]) -> list[str]:
    names: list[str] = []
    for key, entry in applications.items():
        argument = str((entry or {}).get("argument") or f"--{key}").strip()
        names.append(argument or f"--{key}")
    return names


def _listed(applications: dict[str, dict[str, Any]]) -> str:
    return ", ".join(registered_arguments(applications))


def application_matches(application_isv: str, tokens: list[str]) -> bool:
    """True when any Application / ISV part equals a registry token.

    Parts split on the rulebook composite separator `` / ``.
    ``Finance and Operations / Excel`` matches the Finance and Operations token.
    """
    allowed = {str(token).strip() for token in tokens if str(token).strip()}
    if not allowed:
        return False
    parts = [part.strip() for part in str(application_isv or "").split(" / ")]
    return any(part in allowed for part in parts if part)


def _entry_payload(key: str, entry: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(entry, dict):
        raise ResolveError(f"{key} is not an application entry")
    url = str(entry.get("url") or "").strip()
    sitemap = str(entry.get("sitemap_skill") or "").strip()
    tokens = entry.get("application_isv_tokens")
    argument = str(entry.get("argument") or f"--{key}").strip()
    missing = []
    if not url:
        missing.append("url")
    if not sitemap:
        missing.append("sitemap_skill")
    if not isinstance(tokens, list) or not tokens:
        missing.append("application_isv_tokens")
    if missing:
        raise ResolveError(f"{key} is missing {', '.join(missing)}")
    host = (urlparse(url).hostname or "").lower().rstrip(".")
    if not host:
        raise ResolveError(f"{key} url has no host: {url}")
    return {
        "key": key,
        "argument": argument,
        "url": url,
        "host": host,
        "sitemap_skill": sitemap,
        "application_isv_tokens": [str(token) for token in tokens],
    }


def resolve(applications: dict[str, dict[str, Any]], flags: list[str]) -> dict[str, Any]:
    cleaned = [str(flag).strip() for flag in flags if str(flag).strip()]
    known = _listed(applications)
    if len(cleaned) != 1:
        received = ", ".join(cleaned) if cleaned else "(none)"
        raise ResolveError(
            f"One application flag is required. Received: {received}. Registered arguments: {known}"
        )
    wanted = _flag_key(cleaned[0])
    if not wanted:
        raise ResolveError(f"One application flag is required. Registered arguments: {known}")
    matches: list[tuple[str, dict[str, Any]]] = []
    for key, entry in applications.items():
        argument = str((entry or {}).get("argument") or f"--{key}")
        if wanted in {_flag_key(key), _flag_key(argument)}:
            matches.append((str(key), entry))
    if len(matches) != 1:
        raise ResolveError(f"Unknown application flag: {cleaned[0]}. Registered arguments: {known}")
    return _entry_payload(matches[0][0], matches[0][1])


def collect_flags(argv: list[str]) -> list[str]:
    """Pull application flags out of argv without treating --CRM as an option."""
    flags: list[str] = []
    index = 0
    while index < len(argv):
        item = argv[index]
        if item == "--argument" and index + 1 < len(argv):
            flags.append(argv[index + 1])
            index += 2
            continue
        if item == "--config" and index + 1 < len(argv):
            index += 2
            continue
        if item in _RESERVED:
            index += 1
            continue
        if item.startswith("--"):
            flags.append(item)
            index += 1
            continue
        index += 1
    return flags


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Resolve one Playwright application flag.")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--json", action="store_true", help="Print the resolved entry as JSON")
    args, unknown = parser.parse_known_args(argv)
    flags = collect_flags(list(argv if argv is not None else sys.argv[1:]))
    # parse_known_args consumes --argument's value as unknown when it looks like a flag.
    # collect_flags already read the original argv, so ignore `unknown`.
    del unknown
    try:
        applications = load_applications(args.config)
        payload = resolve(applications, flags)
    except (ResolveError, OSError, yaml.YAMLError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    json.dump(payload, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
