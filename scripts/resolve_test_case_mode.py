#!/usr/bin/env python3
"""Resolve the /generate-test-cases-from-user-stories run mode.

`--DualWrite` and `--dualwrite` identify a Dual-write run. No flag keeps the
existing CRM/FNO citation path. Dual-write is not inferred from story text or
an extra column. Dual-write is not a Playwright application.

    python scripts/resolve_test_case_mode.py --DualWrite
    python scripts/resolve_test_case_mode.py --dualwrite
    python scripts/resolve_test_case_mode.py
"""
from __future__ import annotations

import argparse
import json
import sys

_RESERVED = {"--json"}
_DUALWRITE_FLAGS = {"dualwrite"}


class ResolveError(ValueError):
    """The flags do not resolve to one test-case mode."""


def _flag_key(flag: str) -> str:
    text = str(flag or "").strip()
    if text.startswith("--"):
        text = text[2:]
    return text.lower()


def collect_flags(argv: list[str]) -> list[str]:
    """Pull mode flags out of argv without treating --DualWrite as an option."""
    flags: list[str] = []
    index = 0
    while index < len(argv):
        item = argv[index]
        if item in _RESERVED:
            index += 1
            continue
        if item.startswith("--"):
            flags.append(item)
            index += 1
            continue
        index += 1
    return flags


def resolve(flags: list[str]) -> dict[str, str]:
    cleaned = [str(flag).strip() for flag in flags if str(flag).strip()]
    if not cleaned:
        return {"mode": "cited"}
    if len(cleaned) != 1:
        received = ", ".join(cleaned)
        raise ResolveError(
            f"At most one mode flag is allowed. Received: {received}. "
            "Registered arguments: --DualWrite, --dualwrite"
        )
    wanted = _flag_key(cleaned[0])
    if wanted not in _DUALWRITE_FLAGS:
        raise ResolveError(
            f"Unknown mode flag: {cleaned[0]}. Registered arguments: --DualWrite, --dualwrite"
        )
    return {"mode": "DualWrite", "application": "DualWrite", "branch": "dualwrite"}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Resolve the test-case generation mode.")
    parser.add_argument("--json", action="store_true", help="Print the resolved mode as JSON")
    args, unknown = parser.parse_known_args(argv)
    del args
    flags = collect_flags(list(argv if argv is not None else sys.argv[1:]))
    # parse_known_args leaves --DualWrite in unknown. collect_flags already read argv.
    del unknown
    try:
        payload = resolve(flags)
    except ResolveError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    json.dump(payload, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
