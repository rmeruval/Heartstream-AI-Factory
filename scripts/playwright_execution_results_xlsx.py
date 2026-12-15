#!/usr/bin/env python3
"""Write the /execute-test-steps-playwright results workbook.

Copies Test Case ID, Test Case Title, and step text from the public Test Cases
sheet (read-only) or from playwright-case-reader case JSON. A legacy register
sheet is still read when the workbook is not that layout. Merges Actual Result
and Pass/Fail Status from an observations file. Does not save the source
workbook and does not write a results markdown file.

One sheet, one row per executed Test Case ID:

    Test Case ID | Test Description | Test Steps | Expected Result
    | Actual Result | Pass/Fail Status

On the Test Cases sheet, Test Steps and Expected Result are the integer
Test Step rows, in 1, 2, 3 order, each line prefixed with that number.
A legacy register still uses its TS rows. A case whose Description contains
Execution Status: Blocked - Pending Clarification is omitted.

Usage
-----
    python scripts/playwright_execution_results_xlsx.py \
        --workbook <msd-e2e.xlsx> \
        --observations <observations.json> \
        --out <results.xlsx>

    python scripts/playwright_execution_results_xlsx.py \
        --cases <playwright-source-cases.json> \
        --observations <observations.json> \
        --out <results.xlsx>

Observations JSON is a list, or {"observations": [...]}, and each object has
only test_case_id, actual_result, and pass_fail_status.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

try:
    from openpyxl import Workbook, load_workbook
    from openpyxl.styles import Alignment, Font
    from openpyxl.utils import get_column_letter
except ImportError:  # pragma: no cover
    Workbook = None  # type: ignore
    load_workbook = None  # type: ignore
    Alignment = None  # type: ignore
    Font = None  # type: ignore
    get_column_letter = None  # type: ignore

from msd_test_case_xlsx_layout import (  # noqa: E402
    BLOCKED_EXECUTION_STATUS,
    cell_str,
    load_rulebook,
    parse_step_band,
    role,
    sheet_name,
)
from resolve_playwright_application import application_matches  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RULEBOOK = ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml"

SHEET_NAME = "Execution Results"
COLUMNS = [
    "Test Case ID",
    "Test Description",
    "Test Steps",
    "Expected Result",
    "Actual Result",
    "Pass/Fail Status",
]
ALLOWED_STATUS = frozenset({"Pass", "Fail"})
OBSERVATION_KEYS = frozenset({"test_case_id", "actual_result", "pass_fail_status"})
_OTHER_BAND = re.compile(r"^(BS|PS)\d{2}\.")

_ID_KEYS = ("test_case_id", "Test Case ID")
_TITLE_KEYS = ("test_case_title", "Test Case Title")
_STEP_KEYS = ("step_number", "Step #")
_DETAIL_KEYS = ("detailed_test_step", "Detailed Test Step", "step_action", "Step Action")
_EXPECTED_KEYS = ("expected_result", "Expected Result", "step_expected", "Step Expected")
_APP_RE = re.compile(r"Application:\s*([^.\n|]+)")
_SIGNED_IN_RE = re.compile(r"signed in to\s+([^.]+)", re.IGNORECASE)
# Longer names first so "Sales Hub" is not read as "Sales".
_SIGNED_IN_APPLICATIONS = (
    "Finance and Operations",
    "Customer Service Hub",
    "Sales Hub",
    "Dynamics 365",
    "Sales",
    "CRM",
)
_INTEGER_STEP = re.compile(r"^[1-9]\d*$")
BLOCKED_MARKER = f"Execution Status: {BLOCKED_EXECUTION_STATUS}"

_WIDTHS = {
    "Test Case ID": 18,
    "Test Description": 36,
    "Test Steps": 64,
    "Expected Result": 48,
    "Actual Result": 48,
    "Pass/Fail Status": 18,
}


class ResultsError(ValueError):
    """The results workbook cannot be written from these inputs."""


def _require_openpyxl() -> None:
    if Workbook is None or load_workbook is None:
        raise SystemExit("FAIL: openpyxl required (pip install openpyxl)")


def _pick(obj: dict[str, Any], keys: tuple[str, ...]) -> str:
    for key in keys:
        if key in obj and obj[key] is not None:
            return cell_str(obj[key])
    return ""


def _as_case(obj: dict[str, Any]) -> dict[str, Any]:
    steps_raw = obj.get("steps") or []
    if not isinstance(steps_raw, list):
        raise ResultsError("case steps must be a list")
    steps: list[dict[str, str]] = []
    for step in steps_raw:
        if not isinstance(step, dict):
            raise ResultsError("each step must be an object")
        steps.append(
            {
                "step_number": _pick(step, _STEP_KEYS),
                "detailed_test_step": _pick(step, _DETAIL_KEYS),
                "expected_result": _pick(step, _EXPECTED_KEYS),
            }
        )
    return {
        "test_case_id": _pick(obj, _ID_KEYS),
        "test_case_title": _pick(obj, _TITLE_KEYS),
        "steps": steps,
    }


def application_from_pretest(text: str) -> str:
    """The application named in a PreTest Setup cell.

    `Application:` wins. When that label is absent, `signed in to Sales` is Sales
    and `signed in to Finance and Operations` is Finance and Operations.
    """
    match = _APP_RE.search(text or "")
    if match:
        return match.group(1).strip()
    signed = _SIGNED_IN_RE.search(text or "")
    if not signed:
        return ""
    clause = signed.group(1).strip()
    for name in _SIGNED_IN_APPLICATIONS:
        if clause == name or clause.startswith(name + " "):
            return name
    return clause


def is_blocked_description(text: str) -> bool:
    return BLOCKED_MARKER in (text or "")


def _is_integer_step(value: str) -> bool:
    return bool(_INTEGER_STEP.fullmatch(str(value or "").strip()))


def _ado_parser():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "push_test_cases_to_ado",
        ROOT / "scripts" / "push-test-cases-to-ado.py",
    )
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


def cases_from_ado_rows(rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    """Integer Test Step rows from the public Test Cases sheet. Blocked shells are omitted."""
    order: list[str] = []
    grouped: dict[str, dict[str, Any]] = {}
    for row in rows:
        description = row.get("Test Case Description") or ""
        if is_blocked_description(description):
            continue
        cid = (row.get("Test Case ID") or "").strip()
        if not cid:
            continue
        if cid not in grouped:
            pretest = row.get("Preconditions") or ""
            grouped[cid] = {
                "test_case_id": cid,
                "test_case_title": row.get("Test Case Title") or "",
                "test_case_description": description,
                "application": (row.get("Application / ISV") or "").strip() or application_from_pretest(pretest),
                "business_process": row.get("Business Process") or "",
                "steps": [],
            }
            order.append(cid)
        number = str(row.get("Step #") or "").strip()
        if number.endswith(".0") and number[:-2].isdigit():
            number = str(int(float(number)))
        if not _is_integer_step(number):
            continue
        grouped[cid]["steps"].append(
            {
                "step_number": number,
                "detailed_test_step": row.get("Detailed Test Step") or "",
                "expected_result": row.get("Expected Result") or "",
            }
        )
    cases: list[dict[str, Any]] = []
    for cid in order:
        case = grouped[cid]
        case["steps"].sort(key=lambda step: int(step["step_number"]))
        if case["steps"]:
            cases.append(case)
    return cases


def cases_for_application(cases: list[dict[str, Any]], tokens: list[str]) -> list[dict[str, Any]]:
    """Keep cases whose PreTest Application matches the resolved registry tokens."""
    selected: list[dict[str, Any]] = []
    for case in cases:
        if is_blocked_description(str(case.get("test_case_description") or "")):
            continue
        application = str(case.get("application") or "")
        if application_matches(application, tokens):
            selected.append(case)
    return selected


def load_cases_from_json(path: Path) -> list[dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict) and isinstance(data.get("cases"), list):
        raw_cases = data["cases"]
    elif isinstance(data, list):
        raw_cases = data
    else:
        raise ResultsError("case JSON must be a list or {cases: [...]}")
    cases: list[dict[str, Any]] = []
    for item in raw_cases:
        if not isinstance(item, dict):
            raise ResultsError("each case must be an object")
        cases.append(_as_case(item))
    return cases


def load_cases_from_workbook(path: Path, rulebook: dict[str, Any]) -> list[dict[str, Any]]:
    """Read the public Test Cases sheet, or the legacy register. The workbook is not saved."""
    _require_openpyxl()
    id_header = role(rulebook, "register", "test_case_id")
    title_header = role(rulebook, "register", "test_case_title")
    step_header = role(rulebook, "register", "step_number")
    detail_header = role(rulebook, "register", "detailed_test_step")
    expected_header = role(rulebook, "register", "expected_result")
    needed = [id_header, title_header, step_header, detail_header, expected_header]
    register_name = sheet_name(rulebook, "register")

    wb = load_workbook(path, read_only=True, data_only=True)
    try:
        if "Test Cases" in wb.sheetnames:
            ado_rows = _ado_parser()._rows_from_ado_grid(list(wb["Test Cases"].iter_rows(values_only=True)))
            if ado_rows is not None:
                return cases_from_ado_rows(ado_rows)
        if register_name not in wb.sheetnames:
            raise ResultsError(f"register sheet {register_name!r} is missing")
        ws = wb[register_name]
        grid = [[cell_str(c) for c in row] for row in ws.iter_rows(values_only=True)]
    finally:
        wb.close()

    header_idx = None
    for i, row in enumerate(grid):
        present = set(row)
        if all(name in present for name in needed):
            header_idx = i
            break
    if header_idx is None:
        raise ResultsError("register header row not found")

    header = grid[header_idx]
    index = {name: header.index(name) for name in needed}

    order: list[str] = []
    grouped: dict[str, dict[str, Any]] = {}

    def cell(row: list[str], name: str) -> str:
        pos = index[name]
        return row[pos] if pos < len(row) else ""

    for row in grid[header_idx + 1 :]:
        cid = cell(row, id_header)
        if not cid:
            continue
        if cid not in grouped:
            grouped[cid] = {
                "test_case_id": cid,
                "test_case_title": cell(row, title_header),
                "steps": [],
            }
            order.append(cid)
        step_no = cell(row, step_header)
        detail = cell(row, detail_header)
        expected = cell(row, expected_header)
        if not step_no and not detail and not expected:
            continue
        grouped[cid]["steps"].append(
            {
                "step_number": step_no,
                "detailed_test_step": detail,
                "expected_result": expected,
            }
        )
    return [grouped[cid] for cid in order]


def load_observations(path: Path) -> list[dict[str, str]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict) and isinstance(data.get("observations"), list):
        raw_items = data["observations"]
    elif isinstance(data, list):
        raw_items = data
    else:
        raise ResultsError("observations JSON must be a list or {observations: [...]}")
    items: list[dict[str, str]] = []
    for item in raw_items:
        if not isinstance(item, dict):
            raise ResultsError("each observation must be an object")
        extra = set(item) - OBSERVATION_KEYS
        missing = OBSERVATION_KEYS - set(item)
        if extra or missing:
            raise ResultsError(
                "each observation must have only test_case_id, actual_result, and pass_fail_status"
            )
        items.append(
            {
                "test_case_id": cell_str(item["test_case_id"]),
                "actual_result": cell_str(item["actual_result"]),
                "pass_fail_status": cell_str(item["pass_fail_status"]),
            }
        )
    return items


def _ts_steps(case: dict[str, Any]) -> list[dict[str, str]]:
    selected: list[tuple[int, int, dict[str, str]]] = []
    for position, step in enumerate(case.get("steps") or []):
        parsed = parse_step_band(step.get("step_number", ""))
        if parsed is None or parsed[0] != "TS":
            continue
        selected.append((parsed[1], position, step))
    selected.sort(key=lambda item: (item[0], item[1]))
    return [step for _, _, step in selected]


def _integer_steps(case: dict[str, Any]) -> list[dict[str, str]]:
    selected: list[tuple[int, int, dict[str, str]]] = []
    for position, step in enumerate(case.get("steps") or []):
        number = str(step.get("step_number") or "").strip()
        if not _is_integer_step(number):
            continue
        selected.append((int(number), position, step))
    selected.sort(key=lambda item: (item[0], item[1]))
    return [step for _, _, step in selected]


def _executable_steps(case: dict[str, Any]) -> list[dict[str, str]]:
    """Integer Test Step rows on the public sheet. A legacy case still uses its TS rows."""
    if is_blocked_description(str(case.get("test_case_description") or "")) or case.get("blocked") is True:
        return []
    numbered = _integer_steps(case)
    if numbered:
        return numbered
    return _ts_steps(case)


def executed_steps(
    cases: list[dict[str, Any]], observations: list[dict[str, str]]
) -> dict[str, list[dict[str, str]]]:
    """Integer steps, in sheet order, for each case that was run."""
    by_id: dict[str, list[dict[str, str]]] = {}
    for case in cases:
        cid = cell_str(case.get("test_case_id"))
        steps = _executable_steps(case)
        if cid and steps:
            by_id[cid] = steps
    selected: dict[str, list[dict[str, str]]] = {}
    for obs in observations:
        cid = obs["test_case_id"]
        if cid not in by_id:
            raise ResultsError(f"observation {cid} is not in the TS set")
        selected[cid] = by_id[cid]
    return selected


def _prefixed(step: dict[str, str], field: str) -> str:
    return f"{step['step_number']}. {step[field]}".rstrip()


def build_rows(cases: list[dict[str, Any]], observations: list[dict[str, str]]) -> list[dict[str, str]]:
    ps_order: list[str] = []
    by_id: dict[str, tuple[dict[str, Any], list[dict[str, str]]]] = {}
    seen_ids: set[str] = set()
    for case in cases:
        cid = cell_str(case.get("test_case_id"))
        if not cid:
            continue
        if cid in seen_ids:
            raise ResultsError(f"duplicate Test Case ID {cid}")
        seen_ids.add(cid)
        steps = _executable_steps(case)
        if not steps:
            continue
        by_id[cid] = (case, steps)
        ps_order.append(cid)

    seen: dict[str, dict[str, str]] = {}
    for obs in observations:
        cid = obs["test_case_id"]
        if not cid:
            raise ResultsError("observation test_case_id is empty")
        if cid in seen:
            raise ResultsError(f"duplicate observation for {cid}")
        if cid not in by_id:
            raise ResultsError(f"observation {cid} is not in the TS set")
        status = obs["pass_fail_status"]
        if status not in ALLOWED_STATUS:
            raise ResultsError(f"{cid}: Pass/Fail Status {status!r} is not Pass or Fail")
        if not obs["actual_result"]:
            raise ResultsError(f"{cid}: Actual Result is empty")
        seen[cid] = obs

    rows: list[dict[str, str]] = []
    for cid in ps_order:
        if cid not in seen:
            continue
        case, steps = by_id[cid]
        for step in steps:
            number = str(step.get("step_number") or "").strip()
            parsed = parse_step_band(number)
            if parsed is not None and parsed[0] != "TS":
                raise ResultsError(f"{cid}: step label is not a Test Step")
            if parsed is None and not _is_integer_step(number):
                raise ResultsError(f"{cid}: step label is not a Test Step")
        test_steps = "\n".join(_prefixed(step, "detailed_test_step") for step in steps)
        expected = "\n".join(_prefixed(step, "expected_result") for step in steps)
        if any(_OTHER_BAND.match(line.strip()) for line in test_steps.splitlines()):
            raise ResultsError(f"{cid}: BS or PS label in Test Steps")
        obs = seen[cid]
        rows.append(
            {
                "Test Case ID": cid,
                "Test Description": cell_str(case.get("test_case_title")),
                "Test Steps": test_steps,
                "Expected Result": expected,
                "Actual Result": obs["actual_result"],
                "Pass/Fail Status": obs["pass_fail_status"],
            }
        )
    return rows


def write_results_xlsx(rows: list[dict[str, str]], path: Path) -> None:
    _require_openpyxl()
    for row in rows:
        if list(row) != COLUMNS:
            raise ResultsError("result row keys must be the six results columns")
    wb = Workbook()
    ws = wb.active
    ws.title = SHEET_NAME
    header_font = Font(name="Calibri", bold=True, size=11)
    body_font = Font(name="Calibri", size=11)
    header_align = Alignment(wrap_text=True, vertical="center")
    wrap = Alignment(wrap_text=True, vertical="top")
    for col, name in enumerate(COLUMNS, start=1):
        cell = ws.cell(1, col, name)
        cell.font = header_font
        cell.alignment = header_align
        ws.column_dimensions[get_column_letter(col)].width = _WIDTHS[name]
    ws.row_dimensions[1].height = 22
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(COLUMNS))}{max(1, len(rows) + 1)}"
    for r, row in enumerate(rows, start=2):
        values = [row[name] for name in COLUMNS]
        for c, value in enumerate(values, start=1):
            cell = ws.cell(r, c, value)
            cell.font = body_font
            cell.alignment = wrap
        line_count = max(value.count("\n") + 1 for value in values)
        ws.row_dimensions[r].height = min(15 * line_count + 6, 409)
    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)
    wb.close()


def write_results(
    cases: list[dict[str, Any]],
    observations: list[dict[str, str]],
    out_path: Path,
) -> dict[str, Any]:
    rows = build_rows(cases, observations)
    write_results_xlsx(rows, out_path)
    return {
        "xlsx": str(out_path),
        "rows": len(rows),
        "test_case_ids": [row["Test Case ID"] for row in rows],
    }


def _parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--workbook", type=Path, help="Source MSD E2E workbook (read-only)")
    source.add_argument("--cases", type=Path, help="playwright-case-reader case JSON")
    parser.add_argument("--observations", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--rulebook", type=Path, default=DEFAULT_RULEBOOK)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    try:
        if args.workbook is not None:
            if args.workbook.resolve() == args.out.resolve():
                raise ResultsError("results path must not be the source workbook")
            rulebook = load_rulebook(args.rulebook)
            cases = load_cases_from_workbook(args.workbook, rulebook)
        else:
            cases = load_cases_from_json(args.cases)
        observations = load_observations(args.observations)
        summary = write_results(cases, observations, args.out)
    except ResultsError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
