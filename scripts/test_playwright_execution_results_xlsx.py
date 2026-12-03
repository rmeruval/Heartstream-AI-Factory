#!/usr/bin/env python3
"""Regression tests for the Playwright execution results workbook.

Run: python scripts/test_playwright_execution_results_xlsx.py

Synthetic fixtures only. Does not read a workshop workbook.
"""
from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from openpyxl import Workbook, load_workbook  # noqa: E402

from msd_test_case_xlsx_layout import load_rulebook, role, sheet_name  # noqa: E402
from playwright_execution_results_xlsx import (  # noqa: E402
    COLUMNS,
    SHEET_NAME,
    ResultsError,
    build_rows,
    cases_for_application,
    load_cases_from_workbook,
    main,
    write_results,
)

RB_PATH = ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml"


def _cases() -> list[dict]:
    return [
        {
            "test_case_id": "TC-1",
            "test_case_title": "Review the open queue",
            "steps": [
                {
                    "step_number": "BS01",
                    "detailed_test_step": "Business step one",
                    "expected_result": "Business expected",
                },
                {
                    "step_number": "TS01",
                    "detailed_test_step": "First playwright step",
                    "expected_result": "First expected",
                },
                {
                    "step_number": "TS02",
                    "detailed_test_step": "Second playwright step",
                    "expected_result": "Second expected",
                },
            ],
        },
        {
            "test_case_id": "TC-2",
            "test_case_title": "Only a business step",
            "steps": [
                {
                    "step_number": "BS01",
                    "detailed_test_step": "Business only",
                    "expected_result": "Business only expected",
                }
            ],
        },
        {
            "test_case_id": "TC-3",
            "test_case_title": "Not executed",
            "steps": [
                {
                    "step_number": "TS01",
                    "detailed_test_step": "Unrun playwright step",
                    "expected_result": "Unrun expected",
                }
            ],
        },
    ]


def _observation(**overrides: str) -> dict[str, str]:
    row = {
        "test_case_id": "TC-1",
        "actual_result": "Queue showed the cited row",
        "pass_fail_status": "Pass",
    }
    row.update(overrides)
    return row


def test_ps_steps_roll_into_one_row_and_bs_is_excluded() -> None:
    rows = build_rows(_cases(), [_observation()])
    assert len(rows) == 1
    row = rows[0]
    assert list(row) == COLUMNS
    assert row["Test Case ID"] == "TC-1"
    assert row["Test Description"] == "Review the open queue"
    assert row["Test Steps"] == (
        "TS01. First playwright step\nTS02. Second playwright step"
    )
    assert row["Expected Result"] == "TS01. First expected\nTS02. Second expected"
    assert "BS01" not in row["Test Steps"]
    assert "Business step" not in row["Test Steps"]
    assert "TC-2" not in row["Test Case ID"]
    assert "Unrun" not in row["Test Steps"]
    assert row["Actual Result"] == "Queue showed the cited row"
    assert row["Pass/Fail Status"] == "Pass"

    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "results.xlsx"
        pointers = "\n".join(
            f"- TS0{index}. Navigation pane is expanded." for index in range(1, 10)
        )
        summary = write_results(_cases(), [_observation(actual_result=pointers)], out)
        assert summary["rows"] == 1
        wb = load_workbook(out, data_only=True)
        try:
            assert wb.sheetnames == [SHEET_NAME]
            ws = wb[SHEET_NAME]
            assert [ws.cell(1, c).value for c in range(1, 7)] == COLUMNS
            assert ws.cell(2, 1).value == "TC-1"
            assert ws.cell(2, 3).value.startswith("TS01.")
            assert "BS01" not in str(ws.cell(2, 3).value)
            assert ws.cell(3, 1).value is None
            assert ws.cell(2, 5).value == pointers
            assert ws.row_dimensions[2].height > 120
        finally:
            wb.close()


def test_bad_status_fails_before_write() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "results.xlsx"
        try:
            write_results(_cases(), [_observation(pass_fail_status="Not Run")], out)
        except ResultsError as exc:
            assert "Not Run" in str(exc)
        else:
            raise AssertionError("expected ResultsError")
        assert not out.exists()


def test_observation_outside_ps_set_and_empty_actual_fail() -> None:
    try:
        build_rows(_cases(), [_observation(test_case_id="TC-2")])
    except ResultsError as exc:
        assert "not in the TS set" in str(exc)
    else:
        raise AssertionError("expected ResultsError for a BS-only case")

    try:
        build_rows(_cases(), [_observation(actual_result="")])
    except ResultsError as exc:
        assert "Actual Result is empty" in str(exc)
    else:
        raise AssertionError("expected ResultsError for an empty Actual Result")


def test_bs_label_inside_a_ps_step_is_refused() -> None:
    cases = _cases()
    cases[0]["steps"][1]["detailed_test_step"] = "Opened the queue\nBS01. leaked row"
    try:
        build_rows(cases, [_observation()])
    except ResultsError as exc:
        assert "BS or PS label" in str(exc)
    else:
        raise AssertionError("expected ResultsError for a BS label in Test Steps")


def test_workbook_read_does_not_rewrite_source() -> None:
    rulebook = load_rulebook(RB_PATH)
    register = sheet_name(rulebook, "register")
    headers = [
        role(rulebook, "register", "test_case_id"),
        role(rulebook, "register", "test_case_title"),
        role(rulebook, "register", "step_number"),
        role(rulebook, "register", "detailed_test_step"),
        role(rulebook, "register", "expected_result"),
    ]
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "source.xlsx"
        out = Path(tmp) / "results.xlsx"
        obs = Path(tmp) / "observations.json"
        wb = Workbook()
        ws = wb.active
        ws.title = register
        ws.append(["title"])
        ws.append(headers)
        ws.append(["TC-1", "Review the open queue", "BS01", "Business step one", "Business expected"])
        ws.append(["TC-1", "Review the open queue", "TS02", "Second playwright step", "Second expected"])
        ws.append(["TC-1", "Review the open queue", "TS01", "First playwright step", "First expected"])
        wb.save(source)
        wb.close()
        before = source.read_bytes()
        obs.write_text(json.dumps([_observation()]), encoding="utf-8")
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            rc = main(
                [
                    "--workbook",
                    str(source),
                    "--observations",
                    str(obs),
                    "--out",
                    str(out),
                    "--rulebook",
                    str(RB_PATH),
                ]
            )
        assert rc == 0, "writer CLI failed"
        assert json.loads(stdout.getvalue())["rows"] == 1
        assert source.read_bytes() == before
        cases = load_cases_from_workbook(source, rulebook)
        assert cases[0]["steps"][0]["step_number"] == "BS01"
        written = load_workbook(out, data_only=True)
        try:
            sheet = written[SHEET_NAME]
            assert sheet.cell(2, 3).value == (
                "TS01. First playwright step\nTS02. Second playwright step"
            )
            assert "BS01" not in str(sheet.cell(2, 3).value)
        finally:
            written.close()
        assert source.read_bytes() == before


def _ado_workbook(path: Path) -> None:
    headers = [
        "ID",
        "Work Item Type",
        "Title",
        "Test Step",
        "Step Action",
        "Step Expected",
        "Area Path",
        "Assigned To",
        "State",
        "Test Category",
        "Priority Category (P1/P2/P3)",
        "PreTest Setup / Test Data / Security Role",
        "Description",
    ]
    wb = Workbook()
    ws = wb.active
    ws.title = "Test Cases"
    ws.append(headers)

    def header(title: str, pretest: str, description: str) -> None:
        ws.append(["", "Test Case", title, "", "", "", "", "", "Design", "", "", pretest, description])

    def step(number: str, action: str, expected: str) -> None:
        ws.append(["", "", "", number, action, expected, "", "", "", "", "", "", ""])

    sales = "1) Pretest Setup: Application: Sales. The tester is a sales user."
    finance = "1) Pretest Setup: Application: Finance and Operations. The tester is a finance user."
    header(
        "116767-AC1 — Verify: multiple contacts can be added",
        sales,
        "User Story: 116767 — Capture contact roles | Test Case ID: TC-116767-001 | Execution Status: Not Executed",
    )
    step("2", "Search for the opportunity.", "The opportunity is listed.")
    step("1", "From the left navigation menu, select Opportunities.", "The Opportunities page is displayed.")
    header(
        "116767-AC4 — Verify: regional variations or exceptions",
        sales,
        "User Story: 116767 — Capture contact roles | Test Case ID: TC-116767-004 | "
        "Execution Status: Blocked - Pending Clarification",
    )
    step("1", "Review contact roles for another region.", "To be confirmed.")
    header(
        "FA-1 — Verify: a fixed asset opens",
        finance,
        "User Story: 100 — Open a fixed asset | Test Case ID: TC-100-001 | Execution Status: Not Executed",
    )
    step("1", "Open Fixed assets.", "The Fixed assets list is displayed.")
    wb.save(path)
    wb.close()


def test_test_cases_sheet_selects_integer_steps_and_omits_blocked() -> None:
    rulebook = load_rulebook(RB_PATH)
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "cases.xlsx"
        _ado_workbook(source)
        before = source.read_bytes()
        cases = load_cases_from_workbook(source, rulebook)
        assert source.read_bytes() == before
        ids = [case["test_case_id"] for case in cases]
        assert ids == ["TC-116767-001", "TC-100-001"]
        assert "TC-116767-004" not in ids
        sales = cases[0]
        assert [step["step_number"] for step in sales["steps"]] == ["1", "2"]
        assert sales["application"] == "Sales"
        assert sales["steps"][0]["detailed_test_step"].startswith("From the left navigation menu")
        selected = cases_for_application(cases, ["CRM", "Sales", "Sales Hub", "Customer Service Hub"])
        assert [case["test_case_id"] for case in selected] == ["TC-116767-001"]
        rows = build_rows(
            selected,
            [
                {
                    "test_case_id": "TC-116767-001",
                    "actual_result": "- 1. The Opportunities page is displayed.\n- 2. The opportunity is listed.",
                    "pass_fail_status": "Pass",
                }
            ],
        )
        assert len(rows) == 1
        assert rows[0]["Test Steps"].startswith("1. From the left navigation menu")
        assert "2. Search for the opportunity." in rows[0]["Test Steps"]
        assert "TS01" not in rows[0]["Test Steps"]
        assert "Blocked" not in rows[0]["Test Description"]


def test_same_path_as_source_is_refused() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "source.xlsx"
        obs = Path(tmp) / "observations.json"
        wb = Workbook()
        wb.save(source)
        wb.close()
        obs.write_text("[]", encoding="utf-8")
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            rc = main(
                [
                    "--workbook",
                    str(source),
                    "--observations",
                    str(obs),
                    "--out",
                    str(source),
                    "--rulebook",
                    str(RB_PATH),
                ]
            )
        assert rc == 1
        assert "source workbook" in err.getvalue()


def main_tests() -> int:
    tests = [
        test_ps_steps_roll_into_one_row_and_bs_is_excluded,
        test_bad_status_fails_before_write,
        test_observation_outside_ps_set_and_empty_actual_fail,
        test_bs_label_inside_a_ps_step_is_refused,
        test_workbook_read_does_not_rewrite_source,
        test_test_cases_sheet_selects_integer_steps_and_omits_blocked,
        test_same_path_as_source_is_refused,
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
