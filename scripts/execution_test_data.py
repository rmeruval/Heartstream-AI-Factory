#!/usr/bin/env python3
"""List prerequisite records and per-case execution fields for Playwright.

Reads the public Test Cases sheet and the feature folder written by
/create-test-data. A case with Use: existing opens the record named under
Record opened. A case with Use: create keeps its values on that case file.
A blocked shell is omitted and does not add a prerequisite row.

`signed in to Sales` matches `--CRM` when the pretest cell has no
`Application:` label.

Does not open a browser and does not create application records.

    python scripts/execution_test_data.py --workbook <xlsx> --feature-dir <dir> --application --CRM
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from msd_test_case_xlsx_layout import load_rulebook  # noqa: E402
from playwright_execution_results_xlsx import (  # noqa: E402
    BLOCKED_MARKER,
    DEFAULT_RULEBOOK,
    _ado_parser,
    cases_for_application,
    is_blocked_description,
    load_cases_from_workbook,
)
from resolve_playwright_application import (  # noqa: E402
    ResolveError,
    application_matches,
    load_applications,
    resolve,
)
from tool_paths import asset  # noqa: E402
from write_test_data_md import FEATURE_FILE  # noqa: E402

CASE_FILE = "test-data.md"
_FIELD_RE = re.compile(r"^-\s*(.+?)\s*=\s*(.+?)(?:\s+\((.*)\))?\s*$")
_OPENED_RE = re.compile(r"^(\S+)\s+(.+?)\s*=\s*(.+?)\s*$")
_HEADING_RE = re.compile(r"^##\s+(\S+)\s+(.+)$")


class ExecutionDataError(ValueError):
    """The workbook and feature folder cannot be read together."""


def _section(markdown: str, heading: str) -> str:
    marker = f"## {heading}"
    if marker not in markdown:
        return ""
    body = markdown.split(marker, 1)[1]
    next_heading = body.find("\n## ")
    if next_heading >= 0:
        body = body[:next_heading]
    return body


def _fields(body: str) -> list[dict[str, str]]:
    fields: list[dict[str, str]] = []
    for line in body.splitlines():
        match = _FIELD_RE.match(line.strip())
        if not match:
            continue
        fields.append(
            {
                "name": match.group(1).strip(),
                "value": match.group(2).strip(),
                "note": (match.group(3) or "").strip(),
            }
        )
    return fields


def parse_case_markdown(markdown: str) -> dict[str, Any]:
    """Use, the record the case opens, and the values typed during its steps."""
    use = ""
    for line in markdown.splitlines():
        if line.startswith("Use:"):
            use = line.split(":", 1)[1].strip()
            break
    opened = None
    opened_body = _section(markdown, "Record opened").strip()
    first = opened_body.splitlines()[0].strip() if opened_body else ""
    match = _OPENED_RE.match(first)
    if match and first.lower() != "none.":
        opened = {
            "entity": match.group(1).strip(),
            "field": match.group(2).strip(),
            "value": match.group(3).strip(),
        }
    return {
        "use": use,
        "record_opened": opened,
        "execution_fields": _fields(_section(markdown, "Used during execution")),
    }


def parse_feature_markdown(markdown: str) -> list[dict[str, Any]]:
    """One row per feature-file heading."""
    rows: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None
    for line in markdown.splitlines():
        heading = _HEADING_RE.match(line.strip())
        if heading:
            if current is not None:
                rows.append(current)
            current = {
                "heading": f"{heading.group(1)} {heading.group(2)}",
                "entity": heading.group(1),
                "key_value": heading.group(2).strip(),
                "key_field": "",
                "used_by": [],
                "fields": [],
            }
            continue
        if current is None:
            continue
        if line.startswith("Used by:"):
            current["used_by"] = [
                item.strip() for item in line.split(":", 1)[1].split(",") if item.strip()
            ]
            continue
        match = _FIELD_RE.match(line.strip())
        if match:
            field = {
                "name": match.group(1).strip(),
                "value": match.group(2).strip(),
                "note": (match.group(3) or "").strip(),
            }
            current["fields"].append(field)
            if field["value"] == current["key_value"] and not current["key_field"]:
                current["key_field"] = field["name"]
    if current is not None:
        rows.append(current)
    return rows


def _case_markdown(feature_dir: Path, case_id: str) -> str:
    matches = sorted(feature_dir.glob(f"*/{case_id}/{CASE_FILE}"))
    if not matches:
        matches = sorted(feature_dir.glob(f"**/{case_id}/{CASE_FILE}"))
    if not matches:
        raise ExecutionDataError(f"missing {CASE_FILE} for {case_id}")
    return matches[0].read_text(encoding="utf-8")


def _blocked_ids(workbook: Path) -> set[str]:
    from openpyxl import load_workbook

    wb = load_workbook(workbook, read_only=True, data_only=True)
    try:
        if "Test Cases" not in wb.sheetnames:
            return set()
        rows = _ado_parser()._rows_from_ado_grid(list(wb["Test Cases"].iter_rows(values_only=True))) or []
    finally:
        wb.close()
    blocked: set[str] = set()
    for row in rows:
        if is_blocked_description(row.get("Test Case Description") or ""):
            case_id = (row.get("Test Case ID") or "").strip()
            if case_id:
                blocked.add(case_id)
    return blocked


def collect(workbook: Path, feature_dir: Path, application: str, rulebook: Path) -> dict[str, Any]:
    """Selected cases, the prerequisite rows they open, and each case's execution fields."""
    resolved = resolve(load_applications(asset("config.yaml")), [application])
    tokens = list(resolved.get("application_isv_tokens") or [])
    loaded = load_rulebook(rulebook)
    cases = cases_for_application(load_cases_from_workbook(workbook, loaded), tokens)
    blocked = _blocked_ids(workbook)
    feature_path = feature_dir / FEATURE_FILE
    selected: list[dict[str, Any]] = []
    opens_existing = False
    for case in cases:
        case_id = str(case.get("test_case_id") or "")
        if case_id in blocked or BLOCKED_MARKER in str(case.get("test_case_description") or ""):
            continue
        if not application_matches(str(case.get("application") or ""), tokens):
            continue
        parsed = parse_case_markdown(_case_markdown(feature_dir, case_id))
        if parsed["use"] == "blocked":
            blocked.add(case_id)
            continue
        if parsed["use"] == "existing":
            opens_existing = True
        selected.append(
            {
                "test_case_id": case_id,
                "application": case.get("application") or "",
                "use": parsed["use"],
                "record_opened": parsed["record_opened"],
                "execution_fields": parsed["execution_fields"],
            }
        )
    if opens_existing and not feature_path.is_file():
        raise ExecutionDataError(
            f"missing {FEATURE_FILE}. Run /create-test-data. Do not invent fields."
        )
    feature_rows = (
        parse_feature_markdown(feature_path.read_text(encoding="utf-8"))
        if feature_path.is_file()
        else []
    )
    by_value = {str(row.get("key_value") or ""): row for row in feature_rows}
    opened: dict[str, dict[str, Any]] = {}
    for case in selected:
        opened_record = case.get("record_opened")
        if case.get("use") != "existing" or not isinstance(opened_record, dict):
            continue
        key = str(opened_record.get("value") or "")
        row = by_value.get(key)
        if row is None:
            raise ExecutionDataError(
                f"{case['test_case_id']} opens {key}, which is not in {FEATURE_FILE}"
            )
        bucket = opened.setdefault(
            key,
            {
                "heading": row["heading"],
                "entity": row["entity"],
                "key_field": row["key_field"] or opened_record.get("field") or "",
                "key_value": key,
                "fields": row["fields"],
                "opened_by": [],
            },
        )
        bucket["opened_by"].append(case["test_case_id"])
    return {
        "application": resolved.get("key") or application,
        "feature_file": str(feature_path),
        "feature_file_present": feature_path.is_file(),
        "selected_cases": selected,
        "prerequisites": list(opened.values()),
        "omitted_blocked": sorted(blocked),
    }


def _argv(argv: list[str] | None) -> list[str]:
    """Keep a flag such as --CRM as the value of --application."""
    raw = list(sys.argv[1:] if argv is None else argv)
    normalized: list[str] = []
    index = 0
    while index < len(raw):
        item = raw[index]
        if item == "--application" and index + 1 < len(raw):
            normalized.append(f"--application={raw[index + 1]}")
            index += 2
            continue
        normalized.append(item)
        index += 1
    return normalized


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path, required=True)
    parser.add_argument("--feature-dir", type=Path, required=True)
    parser.add_argument("--application", required=True)
    parser.add_argument("--rulebook", type=Path, default=DEFAULT_RULEBOOK)
    args = parser.parse_args(_argv(argv))
    try:
        payload = collect(args.workbook, args.feature_dir, args.application, args.rulebook)
    except (ExecutionDataError, ResolveError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
