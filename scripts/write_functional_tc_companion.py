#!/usr/bin/env python3
"""Write the consultant companion workbook from MSD case JSON.

The public ADO sheet stays Test Cases with TC-{story}-{nnn}. This workbook
carries the Finance prompt columns and TC[Module][Process]_[Sequence] ids.
Coverage counts are mechanical from the case JSON. Sample prompt cases are
never copied.

    python scripts/write_functional_tc_companion.py --cases rows.json --out companion.xlsx
    python scripts/write_functional_tc_companion.py --cases rows.json --validate companion.xlsx
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

from openpyxl import Workbook, load_workbook

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from resolve_d365_application_profile import load_registry  # noqa: E402

CASE_COLUMNS = [
    "User Story ID",
    "Title",
    "AC ID",
    "Test Case ID",
    "Test Case Title",
    "D365 Module",
    "Business Process",
    "Test Type",
    "Priority",
    "Preconditions",
    "Test Data",
    "Step No",
    "Step Action",
    "Step Expected",
    "Navigation Path",
    "User Role",
    "Expected Transaction Status",
    "Requirement Coverage",
]
TRACE_COLUMNS = [
    "Acceptance Criteria ID",
    "Acceptance Criteria Description",
    "Positive Test Cases",
    "Negative Test Cases",
    "Boundary Test Cases",
    "Validation Test Cases",
    "Failure Test Cases",
    "Coverage Status",
]
SUMMARY_ROWS = [
    "Total Acceptance Criteria",
    "Total Test Cases",
    "Positive Test Cases",
    "Negative Test Cases",
    "Boundary Test Cases",
    "Validation Test Cases",
    "Failure Test Cases",
    "Acceptance Criteria Covered",
    "Acceptance Criteria Partially Covered",
    "Acceptance Criteria Blocked",
    "Workflow Scenarios Covered",
    "Impact Validation Scenarios Covered",
]
CLARIFICATION_COLUMNS = ["Gap ID", "User Story ID", "Question", "Status"]
SHEETS = ("Cases", "AC Traceability", "Coverage Summary", "Clarification Register")
_NON_ALNUM = re.compile(r"[^A-Za-z0-9]+")
_CONSULTANT_ID = re.compile(r"^TC[A-Za-z0-9]+_[0-9]{3}$")
_GENERIC_EXPECTED = (
    "to be confirmed",
    "tbd",
    "tbc",
    "expected result pending",
    "system should work correctly",
    "validation should be successful",
    "system should display an error",
    "appropriate error message should appear",
    "transaction should be processed successfully",
    "as expected",
    "user should be able to proceed",
    "verify the result",
    "check the status",
)
_GENERIC_ACTION = (
    "open the form",
    "enter the details",
    "validate the data",
    "perform the transaction",
    "check the workflow",
    "verify the output",
    "complete the process",
    "open the relevant form",
    "navigate to the transaction screen",
)


def _cell(value: Any) -> str:
    return str(value or "").strip()


def _cases_of(payload: Any) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    if isinstance(payload, list):
        return [case for case in payload if isinstance(case, dict)], {}
    if isinstance(payload, dict):
        cases = payload.get("cases") if isinstance(payload.get("cases"), list) else []
        meta = payload.get("meta") if isinstance(payload.get("meta"), dict) else {}
        return [case for case in cases if isinstance(case, dict)], meta
    raise SystemExit("cases JSON must be an object or an array")


def _blocked(case: dict[str, Any]) -> bool:
    if case.get("blocked") is True:
        return True
    blob = " ".join(
        _cell(case.get(key))
        for key in ("execution_status", "description", "test_case_description", "status")
    )
    return "blocked" in blob.lower() or "pending clarification" in blob.lower()


def _alnum(text: str) -> str:
    return _NON_ALNUM.sub("", text or "")


def _module_code(module: str, registry: dict[str, Any] | None) -> str:
    if registry:
        for row in (registry.get("applications") or {}).values():
            codes = row.get("module_codes") or {}
            if module in codes:
                return str(codes[module])
            for name, code in codes.items():
                if name.lower() == module.lower():
                    return str(code)
    compact = _alnum(module)[:6].upper()
    return compact or "MOD"


def consultant_id(case: dict[str, Any], sequence: int, registry: dict[str, Any] | None = None) -> str:
    existing = _cell(case.get("consultant_test_case_id"))
    if existing and _CONSULTANT_ID.match(existing):
        return existing
    module = _cell(case.get("d365_module") or case.get("module"))
    process = _cell(case.get("business_process") or case.get("source_story_title") or "Process")
    code = _module_code(module, registry)
    process_token = _alnum(process)[:24] or "Process"
    return f"TC{code}{process_token}_{sequence:03d}"


def _test_type(case: dict[str, Any]) -> str:
    raw = _cell(case.get("companion_test_type") or case.get("test_type") or case.get("path_type"))
    lowered = raw.lower()
    if "valid" in lowered:
        return "Validation"
    if "bound" in lowered or "limit" in lowered or raw == "Edge":
        return "Boundary"
    if "fail" in lowered or "exception" in lowered:
        return "Failure"
    if lowered.startswith("negative") or raw in {"Negative", "Negative / Control"}:
        return "Negative"
    if raw in {"Positive", "Happy"} or not raw:
        return "Positive"
    return raw


def _ac_ids(case: dict[str, Any]) -> list[str]:
    ids = [_cell(item) for item in (case.get("ac_ids") or []) if _cell(item)]
    if ids:
        return ids
    blob = " ".join(
        _cell(case.get(key))
        for key in ("description", "test_case_description", "requirement_coverage", "coverage_focus")
    )
    return re.findall(r"\bAC\d+\b", blob)


def _priority(case: dict[str, Any]) -> str:
    raw = _cell(case.get("priority") or "High")
    if raw in {"Critical", "High"}:
        return "High"
    if raw == "Medium":
        return "Medium"
    if raw == "Low":
        return "Low"
    return "High"


def case_rows(cases: list[dict[str, Any]], registry: dict[str, Any] | None = None) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    counters: dict[str, int] = {}
    for case in cases:
        module = _cell(case.get("d365_module") or case.get("module"))
        process = _cell(case.get("business_process") or case.get("source_story_title"))
        key = f"{module}|{process}"
        counters[key] = counters.get(key, 0) + 1
        cid = consultant_id(case, counters[key], registry)
        steps = [step for step in (case.get("steps") or []) if isinstance(step, dict)]
        if not steps:
            steps = [{"step_action": "", "step_expected": ""}]
        ac = "/".join(_ac_ids(case))
        for index, step in enumerate(steps, start=1):
            rows.append(
                {
                    "User Story ID": _cell(case.get("user_story_id")),
                    "Title": _cell(case.get("source_story_title") or case.get("story_title")),
                    "AC ID": ac,
                    "Test Case ID": cid,
                    "Test Case Title": _cell(case.get("test_case_title") or case.get("title")),
                    "D365 Module": module,
                    "Business Process": process,
                    "Test Type": _test_type(case),
                    "Priority": _priority(case),
                    "Preconditions": _cell(case.get("preconditions") or case.get("pretest_setup")),
                    "Test Data": _cell(case.get("test_data") or case.get("pretest_setup")),
                    "Step No": str(index),
                    "Step Action": _cell(step.get("step_action") or step.get("detailed_test_step")),
                    "Step Expected": _cell(step.get("step_expected") or step.get("expected_result")),
                    "Navigation Path": _cell(case.get("navigation_path")),
                    "User Role": _cell(case.get("user_role") or case.get("step_owner")),
                    "Expected Transaction Status": _cell(case.get("expected_transaction_status")),
                    "Requirement Coverage": _cell(case.get("requirement_coverage") or ac),
                    "_ado_id": _cell(case.get("test_case_id")),
                    "_blocked": "1" if _blocked(case) else "0",
                }
            )
    return rows


def traceability_rows(cases: list[dict[str, Any]], meta: dict[str, Any], registry: dict[str, Any] | None) -> list[list[str]]:
    criteria = meta.get("acceptance_criteria") if isinstance(meta.get("acceptance_criteria"), list) else []
    by_ac: dict[str, dict[str, Any]] = {}
    for item in criteria:
        if isinstance(item, dict) and item.get("ac_id"):
            by_ac[str(item["ac_id"])] = {"text": _cell(item.get("text")), "cases": []}
    assigned: dict[str, list[tuple[str, str, bool]]] = {key: [] for key in by_ac}
    counters: dict[str, int] = {}
    for case in cases:
        module = _cell(case.get("d365_module") or case.get("module"))
        process = _cell(case.get("business_process") or case.get("source_story_title"))
        key = f"{module}|{process}"
        counters[key] = counters.get(key, 0) + 1
        cid = consultant_id(case, counters[key], registry)
        kind = _test_type(case)
        blocked = _blocked(case)
        for ac in _ac_ids(case) or ["AC?"]:
            assigned.setdefault(ac, [])
            assigned[ac].append((cid, kind, blocked))
            by_ac.setdefault(ac, {"text": "", "cases": []})
    rows: list[list[str]] = []
    for ac, items in assigned.items():
        positives = [cid for cid, kind, _blocked_flag in items if kind == "Positive"]
        negatives = [cid for cid, kind, _blocked_flag in items if kind == "Negative"]
        boundaries = [cid for cid, kind, _blocked_flag in items if kind == "Boundary"]
        validations = [cid for cid, kind, _blocked_flag in items if kind == "Validation"]
        failures = [cid for cid, kind, _blocked_flag in items if kind == "Failure"]
        blocked = any(flag for _cid, _kind, flag in items)
        if not items:
            status = "Blocked by Missing Information"
        elif blocked or not positives:
            status = "Partially Covered" if positives or items else "Blocked by Missing Information"
            if blocked:
                status = "Blocked by Missing Information" if not positives else "Partially Covered"
        else:
            status = "Covered"
        if blocked and positives:
            status = "Partially Covered"
        if blocked and not positives:
            status = "Blocked by Missing Information"
        rows.append(
            [
                ac,
                _cell((by_ac.get(ac) or {}).get("text")),
                ", ".join(positives),
                ", ".join(negatives),
                ", ".join(boundaries + validations),
                ", ".join(validations),
                ", ".join(failures),
                status,
            ]
        )
    return rows


def coverage_summary(cases: list[dict[str, Any]], trace_rows: list[list[str]]) -> list[tuple[str, int]]:
    types = Counter(_test_type(case) for case in cases)
    statuses = Counter(row[7] for row in trace_rows)
    workflow = sum(
        1
        for case in cases
        if "workflow" in _cell(f"{case.get('test_case_title') or ''} {case.get('path_type') or ''}").lower()
        or case.get("workflow") is True
    )
    impact = sum(
        1
        for case in cases
        if case.get("impact_validation") is True
        or any(token in _cell(case.get("test_case_title")).lower() for token in ("post", "voucher", "on-hand", "sync", "status"))
    )
    values = {
        "Total Acceptance Criteria": len(trace_rows),
        "Total Test Cases": len(cases),
        "Positive Test Cases": types.get("Positive", 0),
        "Negative Test Cases": types.get("Negative", 0),
        "Boundary Test Cases": types.get("Boundary", 0),
        "Validation Test Cases": types.get("Validation", 0),
        "Failure Test Cases": types.get("Failure", 0),
        "Acceptance Criteria Covered": statuses.get("Covered", 0),
        "Acceptance Criteria Partially Covered": statuses.get("Partially Covered", 0),
        "Acceptance Criteria Blocked": statuses.get("Blocked by Missing Information", 0),
        "Workflow Scenarios Covered": workflow,
        "Impact Validation Scenarios Covered": impact,
    }
    return [(name, int(values[name])) for name in SUMMARY_ROWS]


def clarification_rows(payload: dict[str, Any], meta: dict[str, Any]) -> list[list[str]]:
    gaps = []
    if isinstance(payload, dict):
        gaps = payload.get("gaps") if isinstance(payload.get("gaps"), list) else []
    if not gaps:
        gaps = meta.get("gaps") if isinstance(meta.get("gaps"), list) else []
    rows: list[list[str]] = []
    for gap in gaps:
        if not isinstance(gap, dict):
            continue
        rows.append(
            [
                _cell(gap.get("gap_id") or gap.get("id")),
                _cell(gap.get("user_story_id") or gap.get("story_id")),
                _cell(gap.get("question") or gap.get("description")),
                _cell(gap.get("status") or "open"),
            ]
        )
    return rows


def write_companion(
    cases_path: Path,
    out_path: Path,
    *,
    registry_path: Path | None = None,
) -> dict[str, Any]:
    payload = json.loads(cases_path.read_text(encoding="utf-8"))
    cases, meta = _cases_of(payload)
    registry = load_registry(registry_path) if registry_path or (ROOT / "docs" / "intake" / "d365-application-registry.yaml").is_file() else {}
    rows = case_rows(cases, registry)
    trace = traceability_rows(cases, meta, registry)
    summary = coverage_summary(cases, trace)
    clarifications = clarification_rows(payload if isinstance(payload, dict) else {}, meta)

    book = Workbook()
    cases_sheet = book.active
    cases_sheet.title = "Cases"
    cases_sheet.append(CASE_COLUMNS)
    for row in rows:
        cases_sheet.append([row[column] for column in CASE_COLUMNS])

    trace_sheet = book.create_sheet("AC Traceability")
    trace_sheet.append(
        [
            "Acceptance Criteria ID",
            "Acceptance Criteria Description",
            "Positive Test Cases",
            "Negative Test Cases",
            "Boundary Test Cases",
            "Coverage Status",
        ]
    )
    for row in trace:
        extra_negative = ", ".join(part for part in (row[3], row[5], row[6]) if part)
        extra_boundary = row[4]
        trace_sheet.append([row[0], row[1], row[2], extra_negative, extra_boundary, row[7]])

    summary_sheet = book.create_sheet("Coverage Summary")
    summary_sheet.append(["Metric", "Count"])
    for name, count in summary:
        summary_sheet.append([name, count])

    clar_sheet = book.create_sheet("Clarification Register")
    clar_sheet.append(CLARIFICATION_COLUMNS)
    for row in clarifications:
        clar_sheet.append(row)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    book.save(out_path)
    return {
        "out": str(out_path),
        "cases": len(cases),
        "step_rows": len(rows),
        "acceptance_criteria": len(trace),
    }


def validate_companion(path: Path, cases: list[dict[str, Any]] | None = None) -> list[str]:
    findings: list[str] = []
    if not path.is_file():
        return [f"companion workbook not found: {path}"]
    book = load_workbook(path, data_only=True)
    for name in SHEETS:
        if name not in book.sheetnames:
            findings.append(f"companion workbook missing sheet {name}")
    if "Cases" not in book.sheetnames:
        return findings
    sheet = book["Cases"]
    headers = [_cell(cell.value) for cell in next(sheet.iter_rows(min_row=1, max_row=1))]
    if headers[: len(CASE_COLUMNS)] != CASE_COLUMNS:
        findings.append("companion Cases headers do not match the Finance prompt columns")
    seen_ids: set[str] = set()
    current_id = ""
    current_steps = 0
    required_blank = 0
    for row in sheet.iter_rows(min_row=2, values_only=True):
        values = {CASE_COLUMNS[index]: _cell(row[index] if index < len(row) else "") for index in range(len(CASE_COLUMNS))}
        cid = values["Test Case ID"]
        if not cid:
            findings.append("companion case row is missing Test Case ID")
            continue
        if not _CONSULTANT_ID.match(cid):
            findings.append(f"companion Test Case ID {cid} does not match TC[Module][Process]_[Sequence]")
        if cid != current_id:
            if current_id and current_steps == 0:
                findings.append(f"{current_id} has no numbered steps")
            current_id = cid
            current_steps = 0
            seen_ids.add(cid)
            for field in ("Test Case Title", "Preconditions"):
                if not values[field]:
                    findings.append(f"{cid} is missing {field}")
                    required_blank += 1
        current_steps += 1
        if values["Step No"] != str(current_steps):
            findings.append(f"{cid} step numbers are not 1..n")
        if not values["Step Action"] or not values["Step Expected"]:
            findings.append(f"{cid} step {values['Step No']} is missing action or expected result")
        expected = values["Step Expected"].lower()
        action = values["Step Action"].lower()
        blocked_note = "blocked" in values["Preconditions"].lower()
        if not blocked_note:
            for phrase in _GENERIC_EXPECTED:
                if phrase in expected:
                    findings.append(f"{cid} uses generic expected result {phrase!r}")
                    break
            for phrase in _GENERIC_ACTION:
                if action == phrase or action.rstrip(".") == phrase:
                    findings.append(f"{cid} uses generic step action {phrase!r}")
                    break
    if current_id and current_steps == 0:
        findings.append(f"{current_id} has no numbered steps")
    if cases is not None and len(seen_ids) != len(cases):
        findings.append(
            f"companion case count {len(seen_ids)} does not match authored cases {len(cases)}"
        )
    if "Coverage Summary" in book.sheetnames and cases is not None:
        summary = {
            _cell(row[0]): row[1]
            for row in book["Coverage Summary"].iter_rows(min_row=2, values_only=True)
            if row and row[0]
        }
        total = summary.get("Total Test Cases")
        if total is not None and int(total) != len(cases):
            findings.append("Coverage Summary Total Test Cases is not the mechanical case count")
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write or validate the functional test-case companion workbook.")
    parser.add_argument("--cases", required=True)
    parser.add_argument("--out")
    parser.add_argument("--validate")
    parser.add_argument("--registry")
    args = parser.parse_args(argv)
    cases_path = Path(args.cases)
    payload = json.loads(cases_path.read_text(encoding="utf-8"))
    cases, _meta = _cases_of(payload)
    if args.out:
        result = write_companion(
            cases_path,
            Path(args.out),
            registry_path=Path(args.registry) if args.registry else None,
        )
        print(json.dumps(result))
    target = Path(args.validate or args.out or "")
    if args.validate or args.out:
        findings = validate_companion(target, cases)
        if findings:
            print("\n".join(findings), file=sys.stderr)
            return 1
        print(json.dumps({"companion": "PASS", "path": str(target)}))
        return 0
    raise SystemExit("supply --out or --validate")


if __name__ == "__main__":
    raise SystemExit(main())
