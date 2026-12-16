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
    ensure_pretest_headings,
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
                {
                    "step_action": "Close the record and reopen it from the list.",
                    "step_expected": "The saved alpha value is still on the record.",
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
        assert wb.sheetnames == ["Test Cases"]
        findings, critical = validate_workbook(rulebook, xlsx)
        assert critical == 0, findings


def test_pending_status_variants_are_highlighted_without_exact_marker() -> None:
    from msd_test_case_xlsx_layout import case_is_pending, description_is_pending

    assert description_is_pending("Execution Status: Pending Confirmation | x")
    assert description_is_pending("Execution Status: Blocked - Pending Clarification")
    assert not description_is_pending("Execution Status: Not Executed")
    assert case_is_pending({"execution_status": "Pending Confirmation"})
    assert case_is_pending({"blocked": True, "description": "Test Case ID: x | Execution Status: Not Executed"})
    assert not case_is_pending({"description": "Execution Status: Not Executed"})


def test_mojibake_titles_are_repaired_and_csv_has_bom() -> None:
    from msd_test_case_xlsx_layout import repair_mojibake, write_register_csv

    bad = "116767-AC1 \u00e2\u20ac\u201d Verify: a user can add"
    assert repair_mojibake(bad) == "116767-AC1 \u2014 Verify: a user can add"
    assert repair_mojibake("plain \u2014 text") == "plain \u2014 text"
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "w.csv"
        write_register_csv(out, ["Title"], [{"Title": "a \u2014 b"}])
        assert out.read_bytes().startswith(b"\xef\xbb\xbf")


def test_blocked_clarification_rows_are_highlighted() -> None:
    from openpyxl import load_workbook

    rulebook = load_rulebook(RB_PATH)
    colors = (rulebook.get("workbook") or {}).get("styling", {}).get("colors") or {}
    expected = f"FF{colors['clarification_row']}"
    cases = _cases(rulebook)
    blocked = dict(cases[1])
    blocked["blocked"] = True
    cases = [cases[0], blocked]
    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        write_workbook(xlsx, rulebook, cases, project="Fixture")
        wb = load_workbook(xlsx)
        sheet = wb["Test Cases"]
        highlight = False
        saw_blocked = False
        saw_plain = False
        for row in range(2, sheet.max_row + 1):
            title = sheet.cell(row, 3).value
            description = str(sheet.cell(row, 13).value or "")
            if title or description:
                highlight = "Execution Status: Blocked - Pending Clarification" in description
            for col in range(1, sheet.max_column + 1):
                fill = sheet.cell(row, col).fill
                painted = (
                    fill.patternType == "solid"
                    and fill.fgColor is not None
                    and str(fill.fgColor.rgb) == expected
                )
                assert painted is highlight, (row, col, painted, highlight)
            saw_blocked = saw_blocked or highlight
            saw_plain = saw_plain or not highlight
        assert saw_blocked and saw_plain
        assert sheet.cell(1, 1).fill.fgColor.rgb == f"FF{colors['table_header']}"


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
    assert format_ac_title("83014", 1, 1, "Save the alpha record") == "83014-AC1 — Verify: Save the alpha record"
    assert format_ac_title("S12", 2, 1, "Close the period") == "S12-AC2 — Verify: Close the period"
    assert format_ac_title("83014", 1, 1, "Verify the alpha record is saved") == "83014-AC1 — Verify: the alpha record is saved"
    assert format_ac_title("83014", 1, 1, "Link an active account", prefix="AC1/AC2").endswith("AC1/AC2 — Verify: Link an active account")
    from openpyxl import load_workbook

    from msd_test_case_xlsx_layout import denormalize_import_rows

    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        cases = _cases(rulebook)
        write_workbook(xlsx, rulebook, cases, project="Fixture")
        wb = load_workbook(xlsx, data_only=True)
        ws = wb["Test Cases"]
        headers = [ws.cell(1, col).value for col in range(1, 14)]
        assert headers == rulebook["columns"]["ado_import"]["order"]
        rows = list(ws.iter_rows(min_row=2, max_col=13, values_only=True))
        assert len(rows) == 6
        assert rows[0][0] in (None, "")
        assert rows[0][1] == "Test Case"
        assert rows[0][2] == "83014-AC1 — Verify: Save the alpha record"
        assert rows[0][8] == "Design"
        assert rows[0][7] in (None, "")
        assert rows[0][9] == "Core (AC-Mandated)"
        assert rows[0][10] == "P1 (High)"
        assert "1) Pretest Setup:" in str(rows[0][11])
        assert "2) Test Data:" in str(rows[0][11])
        assert "3) Security Role:" in str(rows[0][11])
        assert "The record is saved." in str(rows[0][12])
        assert "Test Case ID: TC-83014-001" in str(rows[0][12])
        assert str(rows[1][3]) == "1"
        assert str(rows[3][3]) == "3"
        assert rows[1][1] in (None, "")
        assert rows[1][2] in (None, "")
        assert rows[4][2] == "83014-AC1 — Verify: Reject a duplicate alpha record"
        assert len(denormalize_import_rows(rulebook, cases)) == 6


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
        ws = wb["Test Cases"]
        ws.cell(3, 4, "TS01")
        wb.save(xlsx)
        findings, critical = validate_workbook(rulebook, xlsx)
        assert critical > 0
        assert any("not an integer step" in finding for finding in findings)
    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        write_workbook(xlsx, rulebook, _cases(rulebook), project="Fixture")
        wb = load_workbook(xlsx)
        ws = wb["Test Cases"]
        ws.cell(5, 4, 4)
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
        ws = wb["Test Cases"]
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
    assert gaps == []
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
    assert any("AC title pattern" in finding for finding in findings)
    assert any("template phrase" in finding for finding in findings)
    assert any("criterion number" in finding for finding in findings)
    allowed = _cases(rulebook)
    allowed[0]["test_case_title"] = format_ac_title(
        "83014", 1, 1, "accounts payable policies are configured for the legal entity"
    )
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


def test_category_label_and_multi_sentence_fail() -> None:
    rulebook = load_rulebook(RB_PATH)
    meta = {"acceptance_criteria": [{"ac_id": "AC1", "text": "The record is saved."}]}
    labeled = (
        "Environment:\nSigned in.\n\n"
        "Feature enablement and dependencies:\nNot stated in the source.\n\n"
        "Test Data:\nTopic = Workshop opportunity topic\n\n"
        "Security Roles:\nNot stated in the source."
    )
    blocked = _cases(rulebook)
    blocked[0]["ac_text"] = ["The record is saved."]
    blocked[0]["pretest_setup"] = labeled
    blocked[0]["steps"] = [
        {
            "step_action": "Open the Opportunities view.",
            "step_expected": "All Opportunities is open.",
        },
        {
            "step_action": "Enter the Topic value in Test Data.",
            "step_expected": "Topic shows the value from Test Data.",
        },
    ]
    blocked[1]["branch_stated"] = True
    findings, critical = check_authoring_contract(blocked, rulebook, meta)
    assert critical > 0
    assert any("category label" in finding for finding in findings)

    packed = _cases(rulebook)
    packed[0]["ac_text"] = ["The record is saved."]
    packed[0]["pretest_setup"] = labeled.replace(
        "Topic = Workshop opportunity topic",
        "Topic = AED Expansion (tester data, not a story fact)",
    )
    packed[0]["steps"] = [
        {
            "step_action": "Click New. Enter the Topic value in Test Data.",
            "step_expected": "The form accepts the Topic value from Test Data.",
        }
    ]
    packed[1]["branch_stated"] = True
    packed_findings, packed_critical = check_authoring_contract(packed, rulebook, meta)
    assert packed_critical > 0
    assert any("more than one sentence" in finding for finding in packed_findings)

    allowed = _cases(rulebook)
    allowed[0]["ac_text"] = ["The record is saved."]
    allowed[0]["pretest_setup"] = packed[0]["pretest_setup"]
    allowed[0]["steps"] = [
        {
            "step_action": "Open the Opportunities view.",
            "step_expected": "All Opportunities is open.",
        },
        {
            "step_action": "Enter the Topic value in Test Data.",
            "step_expected": "Topic shows the value from Test Data.",
        },
    ]
    allowed[1]["branch_stated"] = True
    passed, passed_critical = check_authoring_contract(allowed, rulebook, meta)
    assert passed_critical == 0, passed

    grouped = _cases(rulebook)
    grouped[0]["ac_text"] = ["The record is saved."]
    grouped[0]["pretest_setup"] = packed[0]["pretest_setup"]
    grouped[0]["steps"] = [
        {
            "step_action": "Open the Opportunities view.",
            "step_expected": "All Opportunities is open.",
        },
        {
            "step_action": "Enter Topic, Currency, Company, and Owner using the values in Test Data.",
            "step_expected": "The entered values should be accepted.",
        },
    ]
    grouped[1]["branch_stated"] = True
    grouped_findings, grouped_critical = check_authoring_contract(grouped, rulebook, meta)
    assert grouped_critical > 0
    assert any("more than one field" in finding for finding in grouped_findings)

    split_fields = _cases(rulebook)
    split_fields[0]["ac_text"] = ["The record is saved."]
    split_fields[0]["pretest_setup"] = packed[0]["pretest_setup"]
    split_fields[0]["steps"] = [
        {
            "step_action": "Open the Opportunities view.",
            "step_expected": "All Opportunities is open.",
        },
        {
            "step_action": "Enter Topic using the values in Test Data.",
            "step_expected": "Topic shows the value from Test Data.",
        },
        {
            "step_action": "Enter Currency using the values in Test Data.",
            "step_expected": "Currency shows the value from Test Data.",
        },
    ]
    split_fields[1]["branch_stated"] = True
    split_findings, split_critical = check_authoring_contract(split_fields, rulebook, meta)
    assert split_critical == 0, split_findings

    mixed = _cases(rulebook)
    mixed[0]["ac_text"] = ["The record is saved."]
    mixed[0]["pretest_setup"] = packed[0]["pretest_setup"]
    mixed[0]["steps"] = [
        {
            "step_action": "Select New and enter Topic, Currency, Company, and Owner using the values in Test Data.",
            "step_expected": "The entered values should be accepted.",
        }
    ]
    mixed[1]["branch_stated"] = True
    mixed_findings, mixed_critical = check_authoring_contract(mixed, rulebook, meta)
    assert mixed_critical > 0
    assert any("mixes navigation with entry" in finding for finding in mixed_findings)


def test_pretest_approach_lists_fields_and_keeps_stated_records() -> None:
    rulebook = load_rulebook(RB_PATH)
    listed = ensure_pretest_headings(
        {
            "pretest_setup": "Sales test user account is available and can sign in to Dynamics 365 Sales.",
            "test_data": "Topic = HS-TC-1204-OPEN (tester data, not a story fact)",
            "security_roles": "Sales (exact Dynamics 365 security role name Not Confirmed — see Query Log Q-83027-01).",
        },
        rulebook,
    )
    assert listed.startswith("1) Pretest Setup:")
    assert "2) Test Data: Unique Topic." in listed
    assert "3) Security Role:" in listed
    assert "tester data, not a story fact" not in listed
    assert "HS-TC-1204-OPEN" not in listed

    synthetic = ensure_pretest_headings(
        {
            "pretest_setup": (
                "1) Pretest Setup: Sales test user account is available and can sign in.\n"
                '2) Test Data: Test Account: "QA Test Account – Active" (synthetic, Status = Active).\n'
                "First Name = QA (tester data, not a story fact)\n"
                "3) Security Role: Sales (Not Confirmed — Q-83027-01)."
            )
        },
        rulebook,
    )
    assert "QA Test Account" in synthetic
    assert "Unique First Name." in synthetic
    assert "tester data, not a story fact" not in synthetic

    sized = ensure_pretest_headings(
        {
            "pretest_setup": (
                "1) Pretest Setup: Standard access to the Contact form is available; no additional configuration required.\n"
                "2) Test Data: First Name / Last Name: 50-character values (confirmed max length). "
                "Email: valid-format value at 100 characters (confirmed max length).\n"
                "3) Security Role: Sales (Not Confirmed — Q-83027-01)."
            )
        },
        rulebook,
    )
    assert "50-character values (confirmed max length)" in sized
    assert "100 characters (confirmed max length)" in sized


def test_public_workbook_is_only_the_test_cases_sheet() -> None:
    from openpyxl import load_workbook

    rulebook = load_rulebook(RB_PATH)
    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        write_workbook(
            xlsx,
            rulebook,
            _cases(rulebook),
            project="Fixture",
            package={"gaps": [{"gap_id": "GAP-83014-01", "status": "BLOCKED", "question": "Which region?"}]},
        )
        wb = load_workbook(xlsx, data_only=True)
        assert wb.sheetnames == ["Test Cases"]


def test_positive_save_without_reopen_fails() -> None:
    rulebook = load_rulebook(RB_PATH)
    cases = _cases(rulebook)
    cases[0]["steps"] = cases[0]["steps"][:2]
    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        write_workbook(xlsx, rulebook, cases, project="Fixture")
        findings, critical = validate_workbook(rulebook, xlsx)
        assert critical > 0
        assert any("reopen" in finding for finding in findings)


def test_story_83027_branch_plan() -> None:
    from msd_case_branches import plan_branches

    criteria = [
        "Authorized sales, inside sales and customer-master users can create a direct customer contact in Dynamics 365 with the agreed minimum details (first name, last name, account, email or phone, country/region)",
        "Contacts can be linked to an active account or created independently without an associated account (e.g., B2C customers).",
        "Contacts can be created from the contact form, quick create on an account or lead qualification.",
        "Business roles, active status and communication preferences can be maintained after creation. Changes to governed fields are recorded in the audit history.",
        "This applies globally and would be followed consistently across all regions. Please highlight any regional variations or exceptions that should be considered",
    ]
    fields = [
        {"display_name": "First Name", "logical_name": "firstname", "mandatory": "No", "additional": "Max length: 50"},
        {"display_name": "Email", "logical_name": "emailaddress1", "mandatory": "No", "additional": "Max length: 100"},
        {"display_name": "Contact Type", "logical_name": "", "mandatory": "Yes", "additional": "Choice"},
        {"display_name": "Owner", "logical_name": "ownerid", "mandatory": "Yes", "additional": "Owner"},
        {"display_name": "Functional Role", "logical_name": "", "mandatory": "No", "additional": "Choice"},
    ]
    planned = plan_branches(criteria, story_id="83027", dictionary_fields=fields, unsupported=["duplicate detection"])
    tags = {row["source_tag"].split("/")[0] if False else row["source_tag"] for row in planned}
    assert "AC1/AC2" in tags
    assert "DD" in tags
    assert "N/A" in tags
    assert any(row["source_tag"].startswith("AC") for row in planned)
    inactive = next(row for row in planned if "inactive account" in row["label"])
    regional = next(row for row in planned if row["label"].startswith("regional"))
    assert inactive["blocked"] is True and inactive["query_id"].startswith("Q-83027-")
    assert regional["blocked"] is True and regional["category"] == "Core (AC-Mandated)"
    assert next(row for row in planned if row["label"] == "Owner")["priority_category"] == "P3 (Low)"
    assert next(row for row in planned if row["label"] == "Contact Type")["blocked"] is True
    assert next(row for row in planned if "customer-master" in row["label"])["blocked"] is True
    assert next(row for row in planned if row["label"].startswith("sales user"))["blocked"] is False
    assert any(row["partial"] is True and "lead qualification" in row["label"] for row in planned)
    assert len(planned) >= 18


def main() -> int:
    tests = [
        test_good_workbook_passes,
        test_workbook_applies_rulebook_styling,
        test_blocked_clarification_rows_are_highlighted,
        test_pending_status_variants_are_highlighted_without_exact_marker,
        test_mojibake_titles_are_repaired_and_csv_has_bom,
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
        test_category_label_and_multi_sentence_fail,
        test_pretest_approach_lists_fields_and_keeps_stated_records,
        test_public_workbook_is_only_the_test_cases_sheet,
        test_positive_save_without_reopen_fails,
        test_story_83027_branch_plan,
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
