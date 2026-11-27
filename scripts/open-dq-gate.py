#!/usr/bin/env python3
"""Open DQ gate.

Read an Open DQ register and decide whether blocking questions are still open.
This script does not write the register. Completion validators execute it
through scripts/open_dq_enforcement.py and consume this process exit code.

Usage
-----
    python scripts/open-dq-gate.py --register artifacts/intake/user_stories/<date>-open-dq.json
    python scripts/open-dq-gate.py --register <path> --json
    python scripts/open-dq-gate.py --register <path> --no-require-register

Exit codes
----------
    0  PASS     - every blocking item is answered or waived. Open non-blocking
                  items do not fail. A missing file passes only with
                  --no-require-register.
    2  BLOCKED  - the register is missing (default), or any blocking item is
                  still open, or a blocking item is marked answered/waived
                  without a non-empty answer and resolved_at.
    1  USAGE/ERR - the register cannot be read or does not match the required
                  shape in .cursor/templates/open-dq-register.schema.json.

A blocking row counts as resolved only when status is answered or waived,
answer is a non-empty string, and resolved_at is a non-empty string.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

REQUIRED_ROOT = ("schema_version", "command", "run_date", "register_path", "items")
REQUIRED_ITEM = (
    "id",
    "command",
    "condition",
    "blocking",
    "owner",
    "status",
    "question",
    "answer",
    "created_at",
    "resolved_at",
    "scope",
    "source_path",
    "source_locator",
    "raised_by",
)
STATUSES = frozenset({"open", "answered", "waived"})


class RegisterError(ValueError):
    """The register file is present and not a usable register."""


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def is_resolved(item: dict[str, Any]) -> bool:
    """True when an answered or waived row has the fields the spec requires."""
    if item.get("status") not in ("answered", "waived"):
        return False
    return _nonempty(item.get("answer")) and _nonempty(item.get("resolved_at"))


def _validate_root(payload: Any) -> list[dict[str, Any]]:
    if not isinstance(payload, dict):
        raise RegisterError("register root must be an object")
    missing = [key for key in REQUIRED_ROOT if key not in payload]
    if missing:
        raise RegisterError("register missing fields: " + ", ".join(missing))
    if payload.get("schema_version") != "1.0":
        raise RegisterError("schema_version must be 1.0")
    items = payload["items"]
    if not isinstance(items, list):
        raise RegisterError("items must be an array")
    checked: list[dict[str, Any]] = []
    for index, item in enumerate(items):
        if not isinstance(item, dict):
            raise RegisterError(f"items[{index}] must be an object")
        missing_item = [key for key in REQUIRED_ITEM if key not in item]
        if missing_item:
            raise RegisterError(
                f"items[{index}] missing fields: " + ", ".join(missing_item)
            )
        if not isinstance(item.get("blocking"), bool):
            raise RegisterError(f"items[{index}].blocking must be a boolean")
        if item.get("status") not in STATUSES:
            raise RegisterError(
                f"items[{index}].status must be open, answered, or waived"
            )
        if not _nonempty(item.get("question")):
            raise RegisterError(f"items[{index}].question must be a non-empty string")
        if not _nonempty(item.get("id")):
            raise RegisterError(f"items[{index}].id must be a non-empty string")
        checked.append(item)
    return checked


def evaluate_register(path: Path, *, require_register: bool) -> dict[str, Any]:
    """Return a gate result. Raises RegisterError for a malformed file."""
    if not path.is_file():
        if require_register:
            return {
                "open_dq_gate": "FAIL",
                "reason": "missing_register",
                "register": str(path),
                "open_blocking_ids": [],
                "questions": [f"Open DQ register is missing: {path}"],
                "open_non_blocking_ids": [],
            }
        return {
            "open_dq_gate": "PASS",
            "reason": "register_not_required",
            "register": str(path),
            "open_blocking_ids": [],
            "questions": [],
            "open_non_blocking_ids": [],
        }

    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise RegisterError(f"register is not valid JSON: {exc}") from exc

    items = _validate_root(payload)
    open_blocking: list[dict[str, Any]] = []
    open_non_blocking: list[str] = []
    for item in items:
        if item["blocking"]:
            if not is_resolved(item):
                open_blocking.append(item)
        elif item.get("status") == "open":
            open_non_blocking.append(str(item["id"]))

    questions = [str(item["question"]) for item in open_blocking]
    return {
        "open_dq_gate": "FAIL" if open_blocking else "PASS",
        "reason": "open_blocking" if open_blocking else "clear",
        "register": str(path),
        "open_blocking_ids": [str(item["id"]) for item in open_blocking],
        "questions": questions,
        "open_non_blocking_ids": open_non_blocking,
    }


def exit_code(result: dict[str, Any]) -> int:
    return 2 if result["open_dq_gate"] == "FAIL" else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--register", required=True, help="Path to the Open DQ register JSON.")
    presence = parser.add_mutually_exclusive_group()
    presence.add_argument(
        "--require-register",
        action="store_true",
        help="Exit 2 when the register file is missing. This is the default.",
    )
    presence.add_argument(
        "--no-require-register",
        action="store_true",
        help="Exit 0 when the register file is missing. For historical re-validation only.",
    )
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON only.")
    args = parser.parse_args(argv)

    try:
        result = evaluate_register(
            Path(args.register),
            require_register=not args.no_require_register,
        )
    except RegisterError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for question in result["questions"]:
            print(question)
        print(f"RESULT: {result['open_dq_gate']}")

    return exit_code(result)


if __name__ == "__main__":
    raise SystemExit(main())
