#!/usr/bin/env python3
"""Regression tests for the Playwright execution ADO upload.

Run: python scripts/test_push_test_execution_to_ado.py

No network. No token.
"""
from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from openpyxl import Workbook  # noqa: E402

from msd_test_case_xlsx_layout import headers, load_rulebook, sheet_cfg, sheet_name  # noqa: E402
from test_execution_approval import allows_upload, ensure_open, main as approval_main, record  # noqa: E402

_SPEC = importlib.util.spec_from_file_location(
    "push_test_execution_to_ado",
    ROOT / "scripts" / "push-test-execution-to-ado.py",
)
execution = importlib.util.module_from_spec(_SPEC)
assert _SPEC and _SPEC.loader
_SPEC.loader.exec_module(execution)

UploadError = execution.UploadError
action_results = execution.action_results
build_payload = execution.build_payload
build_work_item_updates = execution.build_work_item_updates
case_tag = execution.case_tag
cases_from_register = execution.cases_from_register
ids_by_case = execution.ids_by_case
merge_tags = execution.merge_tags
publish = execution.publish
publish_work_items = execution.publish_work_items

RB_PATH = ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml"


def _rows() -> list[dict[str, str]]:
    return [
        {
            "Test Case ID": "TC-1",
            "Test Case Title": "Open the queue",
            "Step #": "TS02",
            "Status": "Fail / Blocked",
            "Actual Result": "Accounts did not open.",
        },
        {
            "Test Case ID": "TC-1",
            "Test Case Title": "Open the queue",
            "Step #": "TS01",
            "Status": "Pass",
            "Actual Result": "Sales Hub opened.",
        },
        {
            "Test Case ID": "TC-2",
            "Test Case Title": "Not this run",
            "Step #": "TS01",
            "Status": "Not Run",
            "Actual Result": "",
        },
    ]


def test_ts_order_and_comments() -> None:
    cases = cases_from_register(_rows(), ["TC-1"])
    steps = cases[0]["steps"]
    assert [step["number"] for step in steps] == ["TS01", "TS02"]
    actions = action_results(steps)
    assert [item["outcome"] for item in actions] == ["Passed", "Failed"]
    assert actions[0]["comment"] == "Sales Hub opened."
    assert actions[1]["comment"] == "Accounts did not open."
    assert actions[0]["actionPath"] == "00000001"
    payload = build_payload(cases, {"TC-1": 1841}, [])
    assert payload[0]["testCase"]["id"] == "1841"
    assert payload[0]["testCaseId"] == 1841
    assert payload[0]["automatedTestName"] == "TC-1"
    assert payload[0]["outcome"] == "Failed"


def test_missing_or_ambiguous_id_blocks_before_post() -> None:
    cases = cases_from_register(_rows(), ["TC-1"])
    try:
        build_payload(cases, {}, [])
    except UploadError as exc:
        assert "TC-1" in str(exc)
    else:
        raise AssertionError("expected UploadError")
    resolved, ambiguous = ids_by_case(
        {"created": [{"test_case_id": "TC-1", "id": 1}, {"test_case_id": "TC-1", "id": 2}]}
    )
    assert ambiguous == ["TC-1"]
    assert "TC-1" not in resolved
    calls: list[str] = []

    def poster(method: str, url: str, body: object) -> dict:
        calls.append(method)
        return {"id": 9}

    try:
        build_payload(cases, resolved, ambiguous)
    except UploadError:
        pass
    publish("msnazar", "Heartstream_agile", "run", [{"ok": True}], poster)
    assert calls == ["POST", "POST", "PATCH"]


def test_approval_blocks_until_approve_or_waive() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        register = Path(tmp) / "open-dq.json"
        code = approval_main(["--register", str(register), "--case-id", "TC-1"])
        assert code == 2
        allowed, _message = allows_upload(register)
        assert not allowed
        record(register, "Reject")
        allowed, _message = allows_upload(register)
        assert not allowed
        record(register, "Approve")
        allowed, decision = allows_upload(register)
        assert allowed and decision == "approved"

        register2 = Path(tmp) / "waived.json"
        ensure_open(register2, ["TC-1"])
        record(register2, "waive")
        allowed, decision = allows_upload(register2)
        assert allowed and decision == "waived"


def test_tag_comes_from_case_status_not_each_step() -> None:
    cases = cases_from_register(_rows(), ["TC-1"])
    observations = {
        "TC-1": {
            "pass_fail_status": "Fail",
            "actual_result": "- PS01. Sales Hub opened.\n- PS02. Accounts did not open.",
        }
    }
    updates = build_work_item_updates(cases, {"TC-1": 1841}, [], observations)
    assert updates[0]["tag"] == "Fail"
    assert updates[0]["ado_id"] == 1841
    assert "PS02" in updates[0]["actual_result"]
    assert case_tag("Pass") == "Pass"
    assert case_tag("Fail") == "Fail"
    assert case_tag("Fail / Blocked") == "Fail"
    assert merge_tags("HeartStream; Passed; Failed", "Pass") == "HeartStream; Pass"
    assert merge_tags("", "Fail") == "Fail"
    all_pass = cases_from_register(
        [
            {
                "Test Case ID": "TC-1",
                "Test Case Title": "Open the queue",
                "Step #": "TS01",
                "Status": "Pass",
                "Actual Result": "Sales Hub opened.",
            }
        ],
        ["TC-1"],
    )
    forced = build_work_item_updates(
        all_pass,
        {"TC-1": 1841},
        [],
        {"TC-1": {"pass_fail_status": "Fail", "actual_result": "- PS01. Sales Hub opened."}},
    )
    assert forced[0]["tag"] == "Fail"


def test_publish_work_items_sets_tag_and_comment_not_a_test_run() -> None:
    calls: list[tuple[str, str, object, object]] = []

    def poster(method: str, url: str, body: object, content_type: str | None = None) -> dict:
        calls.append((method, url, body, content_type))
        if method == "GET":
            return {"fields": {"System.Tags": "HeartStream; Passed"}}
        if method == "POST":
            return {"id": 44}
        return {}

    posted = publish_work_items(
        "msnazar",
        "Heartstream_agile",
        [
            {
                "test_case_id": "TC-1",
                "ado_id": 1841,
                "tag": "Fail",
                "actual_result": "- PS01. Navigation pane is expanded.",
            }
        ],
        poster,
    )
    assert all("/_apis/test/runs" not in url for _, url, _, _ in calls)
    assert [item[0] for item in calls] == ["GET", "PATCH", "POST"]
    assert calls[1][3] == "application/json-patch+json"
    assert calls[1][2] == [
        {"op": "replace", "path": "/fields/System.Tags", "value": "HeartStream; Fail"}
    ]
    assert "/comments" in calls[2][1]
    assert "Navigation pane is expanded." in calls[2][2]["text"]
    assert posted == [
        {"test_case_id": "TC-1", "ado_id": 1841, "tag": "Fail", "comment_id": 44}
    ]


def test_integer_steps_tag_from_observation_without_status() -> None:
    rows = [
        {
            "Test Case ID": "TC-116767-001",
            "Test Case Title": "116767-AC1 — Verify: multiple contacts can be added",
            "Test Case Description": "Test Case ID: TC-116767-001 | Execution Status: Not Executed",
            "Step #": "2",
            "Detailed Test Step": "Search for the opportunity.",
        },
        {
            "Test Case ID": "TC-116767-001",
            "Test Case Title": "116767-AC1 — Verify: multiple contacts can be added",
            "Test Case Description": "Test Case ID: TC-116767-001 | Execution Status: Not Executed",
            "Step #": "1",
            "Detailed Test Step": "Select Opportunities.",
        },
        {
            "Test Case ID": "TC-116767-004",
            "Test Case Title": "116767-AC4 — Verify: regional variations or exceptions",
            "Test Case Description": "Execution Status: Blocked - Pending Clarification",
            "Step #": "1",
            "Detailed Test Step": "Review contact roles for another region.",
        },
    ]
    cases = cases_from_register(rows, ["TC-116767-001"])
    assert [step["number"] for step in cases[0]["steps"]] == ["1", "2"]
    assert all(step["status"] == "Not Run" for step in cases[0]["steps"])
    try:
        cases_from_register(rows, ["TC-116767-004"])
    except UploadError as exc:
        assert "TC-116767-004" in str(exc)
    else:
        raise AssertionError("blocked case must stay out of the upload set")
    updates = build_work_item_updates(
        cases,
        {"TC-116767-001": 501},
        [],
        {
            "TC-116767-001": {
                "pass_fail_status": "Pass",
                "actual_result": "- 1. The Opportunities page is displayed.\n- 2. The opportunity is listed.",
            }
        },
    )
    assert updates == [
        {
            "test_case_id": "TC-116767-001",
            "ado_id": 501,
            "tag": "Pass",
            "actual_result": "- 1. The Opportunities page is displayed.\n- 2. The opportunity is listed.",
        }
    ]


def test_register_round_trip_keeps_other_case() -> None:
    rulebook = load_rulebook(RB_PATH)
    cols = headers(rulebook, "register")
    cfg = sheet_cfg(rulebook, "register")
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "cases.xlsx"
        wb = Workbook()
        ws = wb.active
        ws.title = sheet_name(rulebook, "register")
        for col, name in enumerate(cols, start=1):
            ws.cell(int(cfg["table_header_row"]), col, name)
        start = int(cfg["data_start_row"])
        ws.cell(start, cols.index("Test Case ID") + 1, "TC-1")
        ws.cell(start, cols.index("Step #") + 1, "TS01")
        ws.cell(start, cols.index("Status") + 1, "Pass")
        ws.cell(start, cols.index("Actual Result") + 1, "Opened.")
        wb.save(path)
        wb.close()
        loaded = execution._CASES.load_register_rows(path)
        cases = cases_from_register(loaded, ["TC-1"])
        assert cases[0]["steps"][0]["actual_result"] == "Opened."
        assert json.dumps(build_payload(cases, {"TC-1": 10}, []))


def main_tests() -> int:
    tests = [
        test_ts_order_and_comments,
        test_missing_or_ambiguous_id_blocks_before_post,
        test_approval_blocks_until_approve_or_waive,
        test_tag_comes_from_case_status_not_each_step,
        test_publish_work_items_sets_tag_and_comment_not_a_test_run,
        test_integer_steps_tag_from_observation_without_status,
        test_register_round_trip_keeps_other_case,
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
