#!/usr/bin/env python3
"""Write Playwright execution results onto the MSD register.

Updates Status and Actual Result only, and only after a browser yes.
Call once per executed TS step, then once with --close-case for that
Test Case ID.

- A TS row receives Status and Actual Result.
- Status is Pass or Fail / Blocked (the register's allowed fail value).
- --close-case confirms every TS row of that case is Pass or Fail / Blocked.
  It does not write Status or Actual Result, and it does not touch
  Test Case Description.
- A TS row that was not reached stays Not Run.
- Other cases, Defect ID, Comments, and step text stay unchanged.

    python scripts/playwright_register_results.py --workbook <msd.xlsx> \\
        --test-case-id TC01-P01 --step TS01 --status Pass --actual-result "..."

    python scripts/playwright_register_results.py --workbook <msd.xlsx> \\
        --test-case-id TC01-P01 --close-case
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

from openpyxl import load_workbook
from openpyxl.worksheet.worksheet import Worksheet

from msd_test_case_xlsx_layout import cell_str, load_rulebook, parse_step_band, role, sheet_cfg, sheet_name

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RULEBOOK = ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml"
PASS = "Pass"
FAIL = "Fail / Blocked"
NOT_RUN = "Not Run"
WRITABLE_STATUS = frozenset({PASS, FAIL})


class RegisterResultsError(ValueError):
    """The register cannot take this execution update."""


def _columns(rulebook: dict[str, Any]) -> dict[str, str]:
    return {
        "case_id": role(rulebook, "register", "test_case_id"),
        "step": role(rulebook, "register", "step_number"),
        "detail": role(rulebook, "register", "detailed_test_step"),
        "actual": role(rulebook, "register", "actual_result"),
        "status": role(rulebook, "register", "status"),
        "defect": role(rulebook, "register", "defect_id"),
        "comments": role(rulebook, "register", "comments"),
    }


def _header_index(ws: Worksheet, header_row: int, names: dict[str, str]) -> dict[str, int]:
    found: dict[str, int] = {}
    for col in range(1, ws.max_column + 1):
        header = cell_str(ws.cell(header_row, col).value)
        if header:
            found[header] = col
    missing = [name for name in names.values() if name not in found]
    if missing:
        raise RegisterResultsError("register header missing: " + ", ".join(missing))
    return {key: found[name] for key, name in names.items()}


def _rows_for_case(ws: Worksheet, columns: dict[str, int], start: int, case_id: str) -> list[int]:
    rows: list[int] = []
    blank_run = 0
    for row in range(start, ws.max_row + 1):
        current = cell_str(ws.cell(row, columns["case_id"]).value)
        if not current:
            blank_run += 1
            if blank_run > 5 and rows:
                break
            continue
        blank_run = 0
        if current == case_id:
            rows.append(row)
    return rows


def _band(ws: Worksheet, row: int, step_col: int) -> str:
    parsed = parse_step_band(cell_str(ws.cell(row, step_col).value))
    if parsed is None:
        raise RegisterResultsError(f"row {row} has no TS step label")
    return parsed[0]


def apply_ts_result(
    workbook: Path,
    test_case_id: str,
    step_number: str,
    status: str,
    actual_result: str,
    *,
    rulebook_path: Path = DEFAULT_RULEBOOK,
) -> dict[str, str]:
    """Write one TS row and save. Returns the step label that was updated."""
    if status not in WRITABLE_STATUS:
        raise RegisterResultsError(f"Status must be {PASS} or {FAIL}. Got: {status or '(empty)'}")
    observed = actual_result.strip()
    if not observed:
        raise RegisterResultsError("Actual Result is empty")
    parsed = parse_step_band(step_number)
    if parsed is None or parsed[0] != "TS":
        raise RegisterResultsError(f"step must be a TS label. Got: {step_number or '(empty)'}")

    rulebook = load_rulebook(rulebook_path)
    names = _columns(rulebook)
    cfg = sheet_cfg(rulebook, "register")
    wb = load_workbook(workbook)
    try:
        sheet = sheet_name(rulebook, "register")
        if sheet not in wb.sheetnames:
            raise RegisterResultsError(f"missing sheet {sheet}")
        ws = wb[sheet]
        columns = _header_index(ws, int(cfg["table_header_row"]), names)
        target = None
        for row in _rows_for_case(ws, columns, int(cfg["data_start_row"]), test_case_id):
            label = cell_str(ws.cell(row, columns["step"]).value)
            if label == step_number.strip():
                if _band(ws, row, columns["step"]) != "TS":
                    raise RegisterResultsError(f"{step_number} is not a TS row")
                target = row
                break
        if target is None:
            raise RegisterResultsError(f"{test_case_id} {step_number} is not on the register")
        before = {
            "detail": cell_str(ws.cell(target, columns["detail"]).value),
            "defect": cell_str(ws.cell(target, columns["defect"]).value),
            "comments": cell_str(ws.cell(target, columns["comments"]).value),
        }
        ws.cell(target, columns["status"]).value = status
        ws.cell(target, columns["actual"]).value = observed
        after = {
            "detail": cell_str(ws.cell(target, columns["detail"]).value),
            "defect": cell_str(ws.cell(target, columns["defect"]).value),
            "comments": cell_str(ws.cell(target, columns["comments"]).value),
        }
        if after != before:
            raise RegisterResultsError("a column other than Status and Actual Result changed")
        wb.save(workbook)
    finally:
        wb.close()
    return {"test_case_id": test_case_id, "step": step_number.strip(), "status": status}


def close_case(
    workbook: Path,
    test_case_id: str,
    *,
    rulebook_path: Path = DEFAULT_RULEBOOK,
) -> dict[str, Any]:
    """Confirm every TS row is Pass or Fail / Blocked. Write nothing."""
    rulebook = load_rulebook(rulebook_path)
    names = _columns(rulebook)
    cfg = sheet_cfg(rulebook, "register")
    wb = load_workbook(workbook)
    try:
        sheet = sheet_name(rulebook, "register")
        if sheet not in wb.sheetnames:
            raise RegisterResultsError(f"missing sheet {sheet}")
        ws = wb[sheet]
        columns = _header_index(ws, int(cfg["table_header_row"]), names)
        rows = _rows_for_case(ws, columns, int(cfg["data_start_row"]), test_case_id)
        if not rows:
            raise RegisterResultsError(f"{test_case_id} is not on the register")
        ts_rows = [row for row in rows if _band(ws, row, columns["step"]) == "TS"]
        if not ts_rows:
            raise RegisterResultsError(f"{test_case_id} has no TS rows")
        ts_status = [cell_str(ws.cell(row, columns["status"]).value) or NOT_RUN for row in ts_rows]
        if any(status == FAIL for status in ts_status):
            case_status = FAIL
        elif ts_status and all(status == PASS for status in ts_status):
            case_status = PASS
        else:
            raise RegisterResultsError(
                f"{test_case_id} still has a TS row that is not {PASS} or {FAIL}"
            )
    finally:
        wb.close()
    return {"test_case_id": test_case_id, "status": case_status, "ts_rows": len(ts_rows)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write one Playwright result onto the MSD register.")
    parser.add_argument("--workbook", type=Path, required=True)
    parser.add_argument("--test-case-id", required=True)
    parser.add_argument("--step", default="")
    parser.add_argument("--status", default="")
    parser.add_argument("--actual-result", default="")
    parser.add_argument("--close-case", action="store_true")
    parser.add_argument("--rulebook", type=Path, default=DEFAULT_RULEBOOK)
    args = parser.parse_args(argv)
    if args.close_case == bool(args.step.strip()):
        print("Pass either --step or --close-case.", file=sys.stderr)
        return 2
    try:
        if args.close_case:
            close_case(args.workbook, args.test_case_id, rulebook_path=args.rulebook)
        else:
            apply_ts_result(
                args.workbook,
                args.test_case_id,
                args.step,
                args.status,
                args.actual_result,
                rulebook_path=args.rulebook,
            )
    except RegisterResultsError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
