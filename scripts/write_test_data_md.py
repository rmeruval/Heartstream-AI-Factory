#!/usr/bin/env python3
"""Write feature prerequisite test data and per-case execution test data.

The classifier JSON is the only input. This script does not read a workbook
and does not invent fields.

  python scripts/write_test_data_md.py --json <payload.json> --feature-dir <dir>
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from sprint_output import StoryFolderError, case_output_dir, resolve_story_folder

FEATURE_FILE = "prerequisite-test-data.md"
CASE_FILE = "test-data.md"
AVAILABILITY = (
    "At execution, search for each key. Use the record when it is found. "
    "Create it from the fields below when it is not found. "
    "Create each record once for this feature."
)
REFERENCE = (
    "Defined in ../../prerequisite-test-data.md. This file does not create that record."
)
BLOCKED_LINE = "None. This case is blocked. No records are added to the feature file."
PREREQUISITE_ROLES = {"required", "asked"}
EXECUTION_ROLES = {"required", "asked", "execution"}


class TestDataError(Exception):
    def __init__(self, errors: list[str]) -> None:
        self.errors = errors
        super().__init__("; ".join(errors))


def _text(value: Any) -> str:
    return str(value or "").strip()


def field_line(field: dict[str, Any]) -> str:
    name = _text(field.get("name"))
    value = _text(field.get("value"))
    role = _text(field.get("role"))
    note = _text(field.get("note"))
    if role == "required":
        tag = "required" + (f", {note}" if note else "")
    elif role == "asked":
        tag = "asked by this case" + (f", {note}" if note else "")
    else:
        tag = note
    if tag:
        return f"- {name} = {value} ({tag})"
    return f"- {name} = {value}"


def validate_payload(payload: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    feature = _text(payload.get("feature"))
    if not feature:
        errors.append("feature is blank")
    prerequisites = payload.get("prerequisites")
    cases = payload.get("cases")
    if not isinstance(prerequisites, list):
        errors.append("prerequisites must be a list")
        prerequisites = []
    if not isinstance(cases, list):
        errors.append("cases must be a list")
        cases = []

    seen_share: dict[str, str] = {}
    by_id: dict[str, dict[str, Any]] = {}
    for rec in prerequisites:
        if not isinstance(rec, dict):
            errors.append("prerequisite row is not an object")
            continue
        rec_id = _text(rec.get("id"))
        share = _text(rec.get("share_key"))
        heading = _text(rec.get("heading"))
        if not rec_id or not share or not heading:
            errors.append("prerequisite is missing id, share_key, or heading")
            continue
        if share in seen_share:
            errors.append(
                f"two feature rows share {share} and could have been one record"
            )
        seen_share[share] = rec_id
        if rec_id in by_id:
            errors.append(f"duplicate prerequisite id {rec_id}")
        by_id[rec_id] = rec
        fields = rec.get("fields")
        if not isinstance(fields, list) or not fields:
            errors.append(f"{heading} has no fields")
            fields = []
        for field in fields:
            if not isinstance(field, dict):
                errors.append(f"{heading} has a field that is not an object")
                continue
            role = _text(field.get("role"))
            name = _text(field.get("name"))
            if role == "optional":
                errors.append(f"optional field {name or '(blank)'} is included")
            elif role == "execution":
                errors.append(f"modification field {name or '(blank)'} is in the feature file")
            elif role not in PREREQUISITE_ROLES:
                errors.append(f"prerequisite field {name or '(blank)'} has role {role or '(blank)'}")
            if not name or not _text(field.get("value")):
                errors.append(f"{heading} has a blank field name or value")
        used_by = rec.get("used_by")
        if not isinstance(used_by, list) or not used_by:
            errors.append(f"{heading} lists no Test Case ID")

    blocked_ids: set[str] = set()
    case_ids: set[str] = set()
    for case in cases:
        if not isinstance(case, dict):
            errors.append("case row is not an object")
            continue
        case_id = _text(case.get("test_case_id"))
        use = _text(case.get("use"))
        if not case_id:
            errors.append("a case has no Test Case ID")
            continue
        if case_id in case_ids:
            errors.append(f"duplicate case {case_id}")
        case_ids.add(case_id)
        try:
            resolve_story_folder(case_id, _text(case.get("user_story_id")))
        except StoryFolderError as exc:
            errors.append(str(exc))
        if use not in {"existing", "create", "blocked"}:
            errors.append(f"{case_id} has use {use or '(blank)'}")
        blocked = bool(case.get("blocked")) or use == "blocked"
        if blocked:
            blocked_ids.add(case_id)
            if case.get("record_opened") or case.get("execution_fields") or case.get("creates"):
                errors.append(f"{case_id} is blocked and still carries data")
            continue
        execution = case.get("execution_fields") or []
        if not isinstance(execution, list):
            errors.append(f"{case_id} execution_fields is not a list")
            execution = []
        exec_names: list[str] = []
        for field in execution:
            if not isinstance(field, dict):
                errors.append(f"{case_id} has an execution field that is not an object")
                continue
            role = _text(field.get("role"))
            name = _text(field.get("name"))
            if role == "optional":
                errors.append(f"optional field {name or '(blank)'} is included")
            elif role not in EXECUTION_ROLES:
                errors.append(f"{case_id} field {name or '(blank)'} has role {role or '(blank)'}")
            if not name or not _text(field.get("value")):
                errors.append(f"{case_id} has a blank execution field")
            exec_names.append(name)
        opened = case.get("record_opened")
        creates = case.get("creates")
        if use == "existing":
            if not isinstance(opened, dict):
                errors.append(f"{case_id} does not name the record it opens")
            else:
                pre_id = _text(opened.get("prerequisite_id"))
                rec = by_id.get(pre_id)
                if rec is None:
                    errors.append(f"{case_id} opens unknown prerequisite {pre_id or '(blank)'}")
                else:
                    if case_id not in rec.get("used_by", []):
                        errors.append(f"{case_id} is missing from {rec.get('heading')}")
                    pre_names = {_text(field.get("name")) for field in rec.get("fields") or []}
                    repeated = [name for name in exec_names if name in pre_names]
                    if repeated:
                        errors.append(
                            f"{case_id} repeats prerequisite field {', '.join(repeated)}"
                        )
        elif use == "create":
            if opened:
                errors.append(f"{case_id} creates the record and also opens a prerequisite copy")
            if not isinstance(creates, dict):
                errors.append(f"{case_id} does not name the record it creates")
            else:
                entity = _text(creates.get("entity"))
                key_value = _text(creates.get("key_value"))
                for rec in by_id.values():
                    if (
                        _text(rec.get("entity")) == entity
                        and _text(rec.get("key_value")) == key_value
                        and case_id in rec.get("used_by", [])
                    ):
                        errors.append(
                            f"{case_id} adds the record it creates to the feature file"
                        )
            if not execution:
                errors.append(f"{case_id} creates a record with no execution fields")

    for rec in by_id.values():
        for case_id in rec.get("used_by") or []:
            if case_id in blocked_ids:
                errors.append(f"blocked case {case_id} is listed on {rec.get('heading')}")
            elif case_id not in case_ids:
                errors.append(f"{rec.get('heading')} lists unknown case {case_id}")
    return errors


def render_feature(payload: dict[str, Any]) -> str:
    lines = [
        "# Prerequisite test data",
        "",
        f"Feature: {_text(payload.get('feature'))}",
        "",
        AVAILABILITY,
        "",
    ]
    for rec in payload.get("prerequisites") or []:
        lines.append(f"## {_text(rec.get('heading'))}")
        used = ", ".join(_text(item) for item in rec.get("used_by") or [])
        lines.append(f"Used by: {used}")
        for field in rec.get("fields") or []:
            lines.append(field_line(field))
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_case(case: dict[str, Any]) -> str:
    use = _text(case.get("use"))
    lines = [
        f"# {_text(case.get('title')) or _text(case.get('test_case_id'))}",
        "",
        f"Test Case ID: {_text(case.get('test_case_id'))}",
        f"Application: {_text(case.get('application'))}",
        f"Use: {use}",
        "",
        "## Record opened",
    ]
    opened = case.get("record_opened")
    if isinstance(opened, dict) and use == "existing":
        lines.append(
            f"{_text(opened.get('entity'))} {_text(opened.get('field'))} = {_text(opened.get('value'))}"
        )
        lines.append(REFERENCE)
    else:
        lines.append("None.")
    lines.extend(["", "## Used during execution"])
    if use == "blocked" or case.get("blocked"):
        lines.append(BLOCKED_LINE)
    else:
        fields = case.get("execution_fields") or []
        if not fields:
            lines.append("None.")
        else:
            for field in fields:
                lines.append(field_line(field))
    return "\n".join(lines).rstrip() + "\n"


def case_file(feature_dir: Path, case: dict[str, Any]) -> Path:
    case_id = _text(case.get("test_case_id"))
    try:
        folder = case_output_dir(
            feature_dir,
            case_id,
            _text(case.get("title")),
            _text(case.get("user_story_id")),
        )
    except StoryFolderError as exc:
        raise TestDataError([str(exc)]) from exc
    return folder / CASE_FILE


def execution_lines(markdown: str) -> list[str]:
    marker = "## Used during execution"
    if marker not in markdown:
        return []
    body = markdown.split(marker, 1)[1]
    return [line for line in body.splitlines() if line.startswith("- ")]


def validate_written(payload: dict[str, Any], feature_dir: Path) -> list[str]:
    errors = validate_payload(payload)
    feature_path = feature_dir / FEATURE_FILE
    if not feature_path.is_file():
        errors.append(f"missing {FEATURE_FILE}")
        feature_text = ""
    else:
        feature_text = feature_path.read_text(encoding="utf-8")
        expected = render_feature(payload)
        if feature_text != expected:
            errors.append(f"{FEATURE_FILE} does not match the JSON")
    by_id = {_text(rec.get("id")): rec for rec in payload.get("prerequisites") or []}
    for case in payload.get("cases") or []:
        case_id = _text(case.get("test_case_id"))
        try:
            path = case_file(feature_dir, case)
        except TestDataError as exc:
            errors.extend(exc.errors)
            continue
        if not path.is_file():
            errors.append(f"missing {case_id}/{CASE_FILE}")
            continue
        text = path.read_text(encoding="utf-8")
        if text != render_case(case):
            errors.append(f"{case_id}/{CASE_FILE} does not match the JSON")
        opened = case.get("record_opened") if _text(case.get("use")) == "existing" else None
        if isinstance(opened, dict):
            rec = by_id.get(_text(opened.get("prerequisite_id")))
            if rec:
                pre_lines = {field_line(field) for field in rec.get("fields") or []}
                repeated = [line for line in execution_lines(text) if line in pre_lines]
                if repeated:
                    errors.append(
                        f"{case_id} repeats a prerequisite create field in the case file"
                    )
    return errors


def write_all(payload: dict[str, Any], feature_dir: Path) -> list[str]:
    errors = validate_payload(payload)
    if errors:
        raise TestDataError(errors)
    feature_dir.mkdir(parents=True, exist_ok=True)
    written: list[str] = []
    feature_path = feature_dir / FEATURE_FILE
    feature_path.write_text(render_feature(payload), encoding="utf-8")
    written.append(str(feature_path))
    for case in payload.get("cases") or []:
        path = case_file(feature_dir, case)
        folder = path.parent
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / CASE_FILE
        path.write_text(render_case(case), encoding="utf-8")
        written.append(str(path))
    return written


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write test-data markdown from classifier JSON")
    parser.add_argument("--json", type=Path, required=True)
    parser.add_argument("--feature-dir", type=Path, required=True)
    args = parser.parse_args(argv)
    payload = json.loads(args.json.read_text(encoding="utf-8"))
    try:
        written = write_all(payload, args.feature_dir)
    except TestDataError as exc:
        for error in exc.errors:
            print(error, file=sys.stderr)
        return 2
    for path in written:
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
