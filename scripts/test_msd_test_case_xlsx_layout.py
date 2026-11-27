#!/usr/bin/env python3
"""Regression tests for MSD E2E workbook layout (synthetic fixtures only).

Run: python scripts/test_msd_test_case_xlsx_layout.py

Does not read E2E test execution plan.xlsx or any bootstrap cell content.
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from msd_test_case_xlsx_layout import (  # noqa: E402
    check_authoring_contract,
    format_ac_title,
    join_business_sentences,
    load_rulebook,
    validate_workbook,
    write_workbook,
)
from importlib.machinery import SourceFileLoader

_cli = SourceFileLoader("msd_test_case_xlsx", str(ROOT / "scripts" / "msd_test_case_xlsx.py")).load_module()
_validate = SourceFileLoader(
    "validate_msd_test_case_xlsx",
    str(ROOT / "scripts" / "validate-msd-test-case-xlsx.py"),
).load_module()


RB_PATH = ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml"
SRC_RB_PATH = ROOT / "docs" / "intake" / "user-story-csv-rulebook.yaml"


def _cases(rulebook: dict) -> list[dict]:
    return [
        {
            "scenario_id": 1,
            "user_story_id": "83014",
            "business_process": "Capture the alpha record",
            "source_story_title": "Capture the alpha record",
            "test_case_id": "83014 AC1.1",
            "test_case_title": format_ac_title("83014", 1, 1, "Save the alpha record"),
            "test_type": rulebook["test_types"]["positive_default"],
            "path_type": "Happy",
            "ac_ids": ["AC1"],
            "happy_path_criteria": ["The record is saved."],
            "test_case_description": "The record is saved.",
            "priority": rulebook["priority"]["default"],
            "pretest_setup": "The user is signed in to the cited app. The cited record exists.",
            "area_path": r"Day 2\Finance",
            "steps": [
                {
                    "step_action": "On the left-hand list, under the cited area, click the alpha list.",
                    "step_expected": "The alpha list opens.",
                },
                {
                    "step_action": "Open the cited record and save the alpha value named in the story.",
                    "step_expected": "The record is saved.",
                },
            ],
        },
        {
            "scenario_id": 1,
            "user_story_id": "83014",
            "business_process": "Capture the alpha record",
            "source_story_title": "Capture the alpha record",
            "test_case_id": "83014 AC1.2",
            "test_case_title": format_ac_title("83014", 1, 2, "Reject a duplicate alpha record"),
            "test_type": rulebook["test_types"]["exception_default"],
            "path_type": "Negative",
            "ac_ids": ["AC1"],
            "test_case_description": "A duplicate is rejected.",
            "priority": rulebook["priority"]["default"],
            "pretest_setup": "The user is signed in to the cited app. An alpha record already exists.",
            "area_path": r"Day 2\Finance",
            "steps": [
                {
                    "step_action": "Save another alpha record with the same cited key.",
                    "step_expected": "The duplicate is rejected and the existing record stays unchanged.",
                },
            ],
        },
    ]


def test_good_workbook_passes() -> None:
    rulebook = load_rulebook(RB_PATH)
    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        write_workbook(xlsx, rulebook, _cases(rulebook), project="Fixture")
        findings, critical = validate_workbook(rulebook, xlsx)
        assert critical == 0, findings


def test_workbook_applies_rulebook_styling() -> None:
    from openpyxl import load_workbook

    rulebook = load_rulebook(RB_PATH)
    styling = rulebook.get("workbook", {}).get("styling") or {}
    colors = styling.get("colors") or {}
    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        write_workbook(xlsx, rulebook, _cases(rulebook), project="Fixture")
        wb = load_workbook(xlsx)
        sheet = wb[rulebook["workbook"]["sheets"]["ado_import"]["name"]]
        header_fill = sheet.cell(1, 1).fill.fgColor.rgb
        assert header_fill == f"FF{colors['table_header']}"
        assert sheet.cell(1, 1).font.name == styling["font_family"]
        assert wb.sheetnames == [
            "in",
            "Story Classification",
            "Requirement Gaps",
            "Scope Clarifications",
            "Coverage Matrix",
        ]
        findings, critical = validate_workbook(rulebook, xlsx)
        assert critical == 0, findings


def test_id_pattern_and_denorm() -> None:
    rulebook = load_rulebook(RB_PATH)
    assert join_business_sentences(
        [
            "A discount can be limited to a particular opportunity.",
            "A discount can be limited to a particular opportunity.",
            "Dates, discount value and approval details are saved",
        ]
    ) == (
        "A discount can be limited to a particular opportunity. "
        "Dates, discount value and approval details are saved."
    )
    assert format_ac_title("83014", 1, 1, "Save the alpha record") == "Verify Save the alpha record"
    assert format_ac_title("S12", 2, 1, "Close the period") == "Verify Close the period"
    assert format_ac_title("83014", 1, 1, "Verify the alpha record is saved") == "Verify the alpha record is saved"
    from openpyxl import load_workbook

    from msd_test_case_xlsx_layout import denormalize_import_rows

    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        cases = _cases(rulebook)
        write_workbook(xlsx, rulebook, cases, project="Fixture")
        wb = load_workbook(xlsx, data_only=True)
        ws = wb["in"]
        headers = [ws.cell(1, col).value for col in range(1, 12)]
        assert headers == rulebook["columns"]["ado_import"]["order"]
        rows = list(ws.iter_rows(min_row=2, max_col=11, values_only=True))
        assert len(rows) == 5
        assert rows[0][0] in (None, "")
        assert rows[0][1] == "Test Case"
        assert rows[0][2] == "Verify Save the alpha record"
        assert rows[0][8] == "Design"
        assert rows[0][7] in (None, "")
        assert "The record is saved." in str(rows[0][10])
        assert str(rows[1][3]) == "1"
        assert str(rows[2][3]) == "2"
        assert rows[1][1] in (None, "")
        assert rows[1][2] in (None, "")
        assert rows[3][2] == "Verify Reject a duplicate alpha record"
        assert len(denormalize_import_rows(rulebook, cases)) == 5


def test_session_phrase_in_step_fails() -> None:
    rulebook = load_rulebook(RB_PATH)
    cases = _cases(rulebook)
    cases[0]["steps"][0]["step_action"] = "Confirm the user is signed in, then open the alpha list."
    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        write_workbook(xlsx, rulebook, cases, project="Fixture")
        findings, critical = validate_workbook(rulebook, xlsx)
        assert critical > 0
        assert any("repeats session setup" in finding for finding in findings)


def test_stated_criterion_without_a_case_fails() -> None:
    rulebook = load_rulebook(RB_PATH)
    cases = _cases(rulebook)
    findings, critical = check_authoring_contract(
        cases,
        rulebook,
        {"acceptance_criteria": [{"ac_id": "AC1", "text": "The record is saved."}, {"ac_id": "AC2", "text": "The owner is notified."}]},
    )
    assert critical > 0
    assert any("AC2" in finding and "no test case" in finding for finding in findings)
    covered, covered_critical = check_authoring_contract(
        cases,
        rulebook,
        {"acceptance_criteria": [{"ac_id": "AC1", "text": "The record is saved."}]},
    )
    assert covered_critical == 0, covered


def test_one_functional_step_passes() -> None:
    rulebook = load_rulebook(RB_PATH)
    cases = _cases(rulebook)
    cases[0]["steps"] = cases[0]["steps"][:1]
    cases[0]["happy_path_criteria"] = ["The record is saved."]
    cases[0]["test_case_description"] = "The record is saved."
    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        write_workbook(xlsx, rulebook, cases, project="Fixture")
        findings, critical = validate_workbook(rulebook, xlsx)
        assert critical == 0, findings


def test_missing_cited_criterion_fails() -> None:
    from msd_test_case_xlsx_layout import check_acceptance_coverage

    rulebook = load_rulebook(RB_PATH)
    cases = _cases(rulebook)
    cases[0]["steps"] = cases[0]["steps"][:1]
    cases[0]["steps"][0]["step_action"] = "Save a duplicate record."
    cases[0]["test_case_description"] = "The record is saved."
    cases[0]["happy_path_criteria"] = [
        "The record is saved.",
        "A duplicate is rejected.",
    ]
    findings, critical = check_acceptance_coverage(cases, rulebook)
    assert critical > 0
    assert any("happy-path criterion has no step" in f and "duplicate is rejected" in f for f in findings)
    covered, covered_critical = check_acceptance_coverage(
        [{**cases[0], "happy_path_criteria": ["The record is saved."]}],
        rulebook,
    )
    assert covered_critical == 0, covered
    empty, empty_critical = check_acceptance_coverage([{**cases[0], "happy_path_criteria": []}], rulebook)
    assert empty_critical == 0, empty


def test_step_gap_fails() -> None:
    from openpyxl import load_workbook

    rulebook = load_rulebook(RB_PATH)
    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        write_workbook(xlsx, rulebook, _cases(rulebook), project="Fixture")
        wb = load_workbook(xlsx)
        ws = wb["in"]
        ws.cell(3, 4, "TS01")
        wb.save(xlsx)
        findings, critical = validate_workbook(rulebook, xlsx)
        assert critical > 0
        assert any("not an integer step" in finding for finding in findings)
    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        write_workbook(xlsx, rulebook, _cases(rulebook), project="Fixture")
        wb = load_workbook(xlsx)
        ws = wb["in"]
        ws.cell(4, 4, 3)
        wb.save(xlsx)
        findings, critical = validate_workbook(rulebook, xlsx)
        assert critical > 0
        assert any("no gaps" in finding for finding in findings)


def test_assigned_to_fails() -> None:
    from openpyxl import load_workbook

    rulebook = load_rulebook(RB_PATH)
    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        write_workbook(xlsx, rulebook, _cases(rulebook), project="Fixture")
        wb = load_workbook(xlsx)
        ws = wb["in"]
        ws.cell(2, 8, "someone@example.com")
        wb.save(xlsx)
        findings, critical = validate_workbook(rulebook, xlsx)
        assert critical > 0
        assert any("Assigned To must be blank" in finding for finding in findings)


def test_extract_stories_uses_source_rulebook_headers() -> None:
    from openpyxl import Workbook

    src_rb = load_rulebook(SRC_RB_PATH)
    msd_rb = load_rulebook(RB_PATH)
    cols = list(src_rb["csv"]["column_order"])
    type_col = msd_rb["input"]["row_filter"]["type_column"]
    title_by = ((src_rb.get("columns") or {}).get("stories") or {}).get("title_by_work_item_type") or {}
    feat_title_col = title_by.get("Feature") or "Title 2"
    story_title_col = title_by.get("User Story") or "Title 3"
    if feat_title_col not in cols:
        feat_title_col = msd_rb["input"]["field_bind"]["title"]
    if story_title_col not in cols:
        story_title_col = msd_rb["input"]["field_bind"]["title"]
    desc_col = msd_rb["input"]["field_bind"]["description"]
    ac_col = msd_rb["input"]["field_bind"]["acceptance_criteria"]
    wit_story = src_rb["work_item_types"]["transcript_output_default"]
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "stories.xlsx"
        wb = Workbook()
        ws = wb.active
        for i, h in enumerate(cols, start=1):
            ws.cell(1, i, h)
        # Feature then User Story
        feat = {h: "" for h in cols}
        feat[type_col] = "Feature"
        feat[feat_title_col] = "1. Process Alpha"
        story = {h: "" for h in cols}
        story[type_col] = wit_story
        story[story_title_col] = "Capture the alpha record"
        story[desc_col] = "As an account manager, I need to capture the alpha record, so that downstream work can start."
        story[ac_col] = "- The record is saved.\n- A duplicate is rejected."
        for r_i, data in enumerate((feat, story), start=2):
            for c_i, h in enumerate(cols, start=1):
                ws.cell(r_i, c_i, data[h])
        wb.save(src)
        payload = _cli.extract_stories(src, src_rb, msd_rb)
        assert payload["story_count"] == 1
        assert payload["stories"][0]["nearest_feature_title"] == "1. Process Alpha"
        assert payload["stories"][0]["grouping_key"] == payload["stories"][0]["source_locator"]
        assert payload["stories"][0]["grouping_key"].endswith("#row-3")
        assert payload["stories"][0]["business_process"] == "Capture the alpha record"
        assert payload["group_count"] == 1


def test_strip_numbering_prefix_is_generic() -> None:
    from msd_test_case_xlsx_layout import strip_numbering_prefix

    rulebook = load_rulebook(RB_PATH)
    assert strip_numbering_prefix(rulebook, "1. Process Alpha") == "Process Alpha"
    assert strip_numbering_prefix(rulebook, "PR-001 – Accrual & Deferral Management") == "Accrual & Deferral Management"
    assert strip_numbering_prefix(rulebook, "#3: Close the period") == "Close the period"
    assert strip_numbering_prefix(rulebook, "Payroll Integration-Deel-Finance") == "Payroll Integration-Deel-Finance"


def test_extract_stories_accepts_title_123_headers() -> None:
    from openpyxl import Workbook

    src_rb = load_rulebook(SRC_RB_PATH)
    msd_rb = load_rulebook(RB_PATH)
    headers = [
        "State",
        "ID",
        "Work Item Type",
        "Title 1",
        "Title 2",
        "Title 3",
        "Area Path",
        "Description",
        "Acceptance Criteria",
    ]
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "workshop.xlsx"
        wb = Workbook()
        ws = wb.active
        for i, h in enumerate(headers, start=1):
            ws.cell(1, i, h)
        ws.cell(2, 2, "90001")
        ws.cell(2, 3, "Feature")
        ws.cell(2, 5, "PR-001 – Process Alpha")
        ws.cell(3, 2, "10001")
        ws.cell(3, 3, "User Story")
        ws.cell(3, 6, "Capture the alpha record")
        ws.cell(3, 7, r"Day 2\Finance")
        ws.cell(3, 8, "As an accountant, I need to capture the alpha record, so that close can start.")
        ws.cell(3, 9, "1. The record is saved.\n2. A duplicate is rejected.")
        wb.save(src)
        payload = _cli.extract_stories(src, src_rb, msd_rb)
        assert payload["story_count"] == 1
        story = payload["stories"][0]
        assert story["title"] == "Capture the alpha record"
        assert story["nearest_feature_title"] == "PR-001 – Process Alpha"
        assert story["grouping_key"] == story["source_locator"]
        assert story["business_process"] == "Capture the alpha record"
        assert "The record is saved." in story["acceptance_criteria_bullets"]
        assert story["area_path_leaf"] == "Finance"
        assert "duplicate is rejected" in story["acceptance_criteria"]


def test_writer_cli_roundtrip() -> None:
    rulebook = load_rulebook(RB_PATH)
    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        rows_json = Path(tmp) / "rows.json"
        rows_json.write_text(
            json.dumps({"meta": {"project_label": "Fixture"}, "cases": _cases(rulebook)}),
            encoding="utf-8",
        )
        rc = _cli.cmd_write(
            type(
                "A",
                (),
                {
                    "rulebook": str(RB_PATH),
                    "json": str(rows_json),
                    "out": str(xlsx),
                    "project": None,
                    "working_csv": str(Path(tmp) / "working.csv"),
                },
            )()
        )
        assert rc == 0
        findings, critical = validate_workbook(rulebook, xlsx)
        assert critical == 0, findings


def test_role_switch_is_allowed() -> None:
    rulebook = load_rulebook(RB_PATH)
    cases = _cases(rulebook)
    cases[0]["pretest_setup"] = "Sign in as Sales Representative. The cited record exists."
    cases[0]["steps"][0]["step_action"] = "Sign in as Sales Manager and open the alpha list."
    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        write_workbook(xlsx, rulebook, cases, project="Fixture")
        findings, critical = validate_workbook(rulebook, xlsx)
        assert critical == 0, findings
    cases[0]["steps"][0]["step_action"] = "Sign in as Sales Representative and open the alpha list."
    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        write_workbook(xlsx, rulebook, cases, project="Fixture")
        findings, critical = validate_workbook(rulebook, xlsx)
        assert critical > 0
        assert any("repeats session setup" in finding for finding in findings)


def test_classification_and_gaps() -> None:
    from msd_story_classification import classify_story, gaps_for_story, stated_path_types

    security = classify_story(
        "Configuration",
        "As a sales manager, I need to transfer ownership, so that the team can work the record.",
    )
    assert security["story_class"] == "Security"
    integration = classify_story("Interface", "As a user, I need to send the handoff, so that the partner receives it.")
    assert integration["story_class"] == "Integration"
    custom = classify_story("Customization/OOB", "As a user, I need to calculate a score, so that leads are ranked.")
    assert custom["story_class"] == "Customization"
    oob = classify_story(
        "Customization/OOB",
        "As a user, I need the standard out-of-box save, so that the record is stored.",
    )
    assert oob["story_class"] == "OOB"
    unknown = classify_story("", "A note without a need sentence.")
    assert unknown["story_class"] == ""
    assert "Negative" in stated_path_types("The system prevents record save when mandatory fields are blank.")
    assert "Negative" not in stated_path_types("Mandatory fields are configured for the invoice.")
    gaps = gaps_for_story("83014", "Configuration", {"Happy"})
    assert {gap["path_type"] for gap in gaps} == {"Conditional", "Negative", "Edge"}
    assert all(gap["status"] == "BLOCKED" for gap in gaps)
    unidentified = gaps_for_story("83014", "", set())
    assert unidentified[0]["description"] == "Story type not identified."


def test_oob_unstated_negative_fails() -> None:
    rulebook = load_rulebook(RB_PATH)
    cases = _cases(rulebook)
    cases[1]["story_class"] = "OOB"
    findings, critical = check_authoring_contract(cases, rulebook, {"acceptance_criteria": [{"ac_id": "AC1", "text": "The record is saved."}]})
    assert critical > 0
    assert any("OOB Negative" in finding for finding in findings)
    cases[1]["branch_stated"] = True
    covered, covered_critical = check_authoring_contract(
        cases,
        rulebook,
        {"acceptance_criteria": [{"ac_id": "AC1", "text": "The record is saved."}]},
    )
    assert covered_critical == 0, covered


def test_title_rejects_story_id_and_template_phrase() -> None:
    rulebook = load_rulebook(RB_PATH)
    meta = {"acceptance_criteria": [{"ac_id": "AC1", "text": "The record is saved."}]}
    blocked = _cases(rulebook)
    blocked[0]["test_case_title"] = "Verify story 83014 meets its stated outcome"
    blocked[0]["steps"] = [
        {
            "step_action": "Open the accounts payable record for story 83014 criterion 1.",
            "step_expected": "Happy check 83014 criterion 1 is ready for the successful result.",
        }
    ]
    findings, critical = check_authoring_contract(blocked, rulebook, meta)
    assert critical > 0
    assert any("user story id" in finding for finding in findings)
    assert any("template phrase" in finding for finding in findings)
    assert any("criterion number" in finding for finding in findings)
    allowed = _cases(rulebook)
    allowed[0]["test_case_title"] = "Verify accounts payable policies are configured for the legal entity"
    allowed[0]["steps"] = [
        {
            "step_action": "Open accounts payable parameters and review vendor groups, posting profiles, and methods of payment.",
            "step_expected": "Vendor groups, posting profiles, and methods of payment are listed for the legal entity.",
        }
    ]
    allowed[1]["branch_stated"] = True
    passed, passed_critical = check_authoring_contract(allowed, rulebook, meta)
    assert passed_critical == 0, passed


def test_tester_value_in_step_fails() -> None:
    rulebook = load_rulebook(RB_PATH)
    meta = {"acceptance_criteria": [{"ac_id": "AC1", "text": "The record is saved."}]}
    pretest = (
        "Environment:\nSigned in.\n\n"
        "Feature enablement and dependencies:\nNot stated in the source.\n\n"
        "Test Data:\nOpportunity Topic = HS-TC-Open\n\n"
        "Security Roles:\nsales user"
    )
    blocked = _cases(rulebook)
    blocked[0]["ac_text"] = ["The record is saved."]
    blocked[0]["pretest_setup"] = pretest
    blocked[0]["steps"] = [
        {
            "step_action": "Open Opportunities and open HS-TC-Open.",
            "step_expected": "HS-TC-Open is on the form.",
        }
    ]
    blocked[1]["branch_stated"] = True
    findings, critical = check_authoring_contract(blocked, rulebook, meta)
    assert critical > 0
    assert any("tester value" in finding for finding in findings)
    assert any("Test Data" in finding for finding in findings)

    allowed = _cases(rulebook)
    allowed[0]["ac_text"] = ["The record is saved."]
    allowed[0]["pretest_setup"] = pretest
    allowed[0]["steps"] = [
        {
            "step_action": "Open Opportunities and search for the Opportunity Topic value in Test Data.",
            "step_expected": "All Opportunities lists the Opportunity Topic value from Test Data.",
        }
    ]
    allowed[1]["branch_stated"] = True
    passed, passed_critical = check_authoring_contract(allowed, rulebook, meta)
    assert passed_critical == 0, passed


def test_package_gap_sheet() -> None:
    from msd_story_classification import gaps_for_story
    from openpyxl import load_workbook

    rulebook = load_rulebook(RB_PATH)
    gaps = gaps_for_story("83014", "Configuration", {"Happy", "Negative"})
    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        write_workbook(xlsx, rulebook, _cases(rulebook), project="Fixture", package={"gaps": gaps})
        wb = load_workbook(xlsx, data_only=True)
        ws = wb["Requirement Gaps"]
        assert ws.cell(1, 1).value == "Gap ID"
        assert ws.cell(2, 6).value == "BLOCKED"
        assert wb["Scope Clarifications"].cell(2, 3).value
        assert "83014" in str(wb["Coverage Matrix"].cell(2, 4).value)


def main() -> int:
    tests = [
        test_good_workbook_passes,
        test_workbook_applies_rulebook_styling,
        test_id_pattern_and_denorm,
        test_session_phrase_in_step_fails,
        test_stated_criterion_without_a_case_fails,
        test_one_functional_step_passes,
        test_missing_cited_criterion_fails,
        test_step_gap_fails,
        test_assigned_to_fails,
        test_extract_stories_uses_source_rulebook_headers,
        test_strip_numbering_prefix_is_generic,
        test_extract_stories_accepts_title_123_headers,
        test_writer_cli_roundtrip,
        test_role_switch_is_allowed,
        test_classification_and_gaps,
        test_oob_unstated_negative_fails,
        test_title_rejects_story_id_and_template_phrase,
        test_tester_value_in_step_fails,
        test_package_gap_sheet,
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
    raise SystemExit(main())
