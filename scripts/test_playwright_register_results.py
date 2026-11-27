#!/usr/bin/env python3
"""Regression tests for MSD register execution updates.

Run: python scripts/test_playwright_register_results.py

Synthetic fixtures only. Does not read a workshop workbook.
"""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from openpyxl import Workbook, load_workbook  # noqa: E402

from msd_test_case_xlsx_layout import headers, load_rulebook, sheet_cfg, sheet_name  # noqa: E402
from playwright_register_results import (  # noqa: E402
    FAIL,
    PASS,
    RegisterResultsError,
    apply_ts_result,
    close_case,
)

RB_PATH = ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml"


def _workbook(folder: Path) -> Path:
    rulebook = load_rulebook(RB_PATH)
    cfg = sheet_cfg(rulebook, "register")
    cols = headers(rulebook, "register")
    path = folder / "cases.xlsx"
    wb = Workbook()
    ws = wb.active
    ws.title = sheet_name(rulebook, "register")
    header_row = int(cfg["table_header_row"])
    start = int(cfg["data_start_row"])
    for col, name in enumerate(cols, start=1):
        ws.cell(header_row, col, name)

    def put(row: int, values: dict[str, str]) -> None:
        for col, name in enumerate(cols, start=1):
            ws.cell(row, col, values.get(name, ""))

    put(
        start,
        {
            "Scenario ID": "01",
            "User Story ID": "83014",
            "Test Case ID": "TC-1",
            "Test Case Title": "Open the queue",
            "Test Case Description": "Open the queue for the cited account.",
            "Step #": "TS01",
            "Detailed Test Step": "Open Sales Hub",
            "Expected Result": "Sales Hub opens",
            "Status": "Not Run",
            "Defect ID": "keep-defect",
            "Comments": "ps-comment",
        },
    )
    put(
        start + 1,
        {
            "Test Case ID": "TC-1",
            "User Story ID": "83014",
            "Test Case Description": "Open the queue for the cited account.",
            "Step #": "TS02",
            "Detailed Test Step": "Open Accounts",
            "Expected Result": "Accounts opens",
            "Status": "Not Run",
        },
    )
    put(
        start + 2,
        {
            "Test Case ID": "TC-2",
            "Step #": "TS01",
            "Detailed Test Step": "Other application",
            "Expected Result": "Other expected",
            "Status": "Not Run",
            "Actual Result": "",
        },
    )
    wb.save(path)
    wb.close()
    return path


def _cell(path: Path, row: int, header: str) -> str:
    rulebook = load_rulebook(RB_PATH)
    cols = headers(rulebook, "register")
    wb = load_workbook(path, data_only=True)
    try:
        ws = wb[sheet_name(rulebook, "register")]
        col = cols.index(header) + 1
        value = ws.cell(row, col).value
        return "" if value is None else str(value)
    finally:
        wb.close()


def test_ps_result_writes_status_and_actual_only() -> None:
    rulebook = load_rulebook(RB_PATH)
    start = int(sheet_cfg(rulebook, "register")["data_start_row"])
    with tempfile.TemporaryDirectory() as tmp:
        path = _workbook(Path(tmp))
        apply_ts_result(path, "TC-1", "TS01", PASS, "Sales Hub opened.", rulebook_path=RB_PATH)
        assert _cell(path, start, "Status") == PASS
        assert _cell(path, start, "Actual Result") == "Sales Hub opened."
        assert _cell(path, start, "Detailed Test Step") == "Open Sales Hub"
        assert _cell(path, start, "Comments") == "ps-comment"
        assert _cell(path, start, "Defect ID") == "keep-defect"
        assert _cell(path, start, "Test Case Description") == "Open the queue for the cited account."
        assert _cell(path, start + 1, "Status") == "Not Run"
        assert _cell(path, start + 2, "Status") == "Not Run"


def test_bare_fail_bs_step_and_empty_actual_are_refused() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        path = _workbook(Path(tmp))
        snapshot = path.read_bytes()
        for call in (
            lambda: apply_ts_result(path, "TC-1", "TS01", "Fail", "missed", rulebook_path=RB_PATH),
            lambda: apply_ts_result(path, "TC-1", "PS01", PASS, "nope", rulebook_path=RB_PATH),
            lambda: apply_ts_result(path, "TC-1", "TS01", PASS, "  ", rulebook_path=RB_PATH),
        ):
            try:
                call()
            except RegisterResultsError:
                pass
            else:
                raise AssertionError("expected RegisterResultsError")
            assert path.read_bytes() == snapshot


def test_close_case_sets_bs_status_and_leaves_actual_blank() -> None:
    rulebook = load_rulebook(RB_PATH)
    start = int(sheet_cfg(rulebook, "register")["data_start_row"])
    with tempfile.TemporaryDirectory() as tmp:
        path = _workbook(Path(tmp))
        apply_ts_result(path, "TC-1", "TS01", PASS, "Sales Hub opened.", rulebook_path=RB_PATH)
        try:
            close_case(path, "TC-1", rulebook_path=RB_PATH)
        except RegisterResultsError:
            pass
        else:
            raise AssertionError("unfinished TS02 must not close the case")
        assert _cell(path, start + 1, "Status") == "Not Run"
        assert _cell(path, start, "Test Case Description") == "Open the queue for the cited account."

        apply_ts_result(path, "TC-1", "TS02", FAIL, "Accounts did not open.", rulebook_path=RB_PATH)
        summary = close_case(path, "TC-1", rulebook_path=RB_PATH)
        assert summary["status"] == FAIL
        assert _cell(path, start, "Status") == PASS
        assert _cell(path, start, "Actual Result") == "Sales Hub opened."
        assert _cell(path, start + 1, "Status") == FAIL
        assert _cell(path, start + 2, "Status") == "Not Run"

    with tempfile.TemporaryDirectory() as tmp:
        path = _workbook(Path(tmp))
        apply_ts_result(path, "TC-1", "TS01", PASS, "Sales Hub opened.", rulebook_path=RB_PATH)
        apply_ts_result(path, "TC-1", "TS02", PASS, "Accounts opened.", rulebook_path=RB_PATH)
        summary = close_case(path, "TC-1", rulebook_path=RB_PATH)
        assert summary["status"] == PASS
        assert summary["ts_rows"] == 2
        assert _cell(path, start, "Test Case Description") == "Open the queue for the cited account."


def main_tests() -> int:
    tests = [
        test_ps_result_writes_status_and_actual_only,
        test_bare_fail_bs_step_and_empty_actual_are_refused,
        test_close_case_sets_bs_status_and_leaves_actual_blank,
    ]
    failed = 0
    for fn in tests:
        try:
            fn()
            print(f"PASS {fn.__name__}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"FAIL {fn.__name__}: {exc}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main_tests())
