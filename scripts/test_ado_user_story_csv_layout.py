#!/usr/bin/env python3
"""Regression tests for ADO CSV/xlsx layout (run: python scripts/test_ado_user_story_csv_layout.py)."""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import yaml

from ado_user_story_csv_layout import (
    acceptance_criteria_cell,
    apply_fit_gap_assessment,
    apply_generation_defaults,
    apply_reviewer_guidance,
    fit_gap_findings,
    headers_from_rulebook,
    render_fit_gap_section,
    render_reviewer_guidance,
    render_reviewer_guidance_column,
    reviewer_guidance_column_findings,
    reviewer_guidance_findings,
    stories_sheet_name,
    validate_row_content,
    validate_structure,
    write_csv,
    write_xlsx,
)
from importlib.machinery import SourceFileLoader

_validate = SourceFileLoader(
    "validate_user_story_csv",
    str(ROOT / "scripts" / "validate-user-story-csv.py"),
).load_module()


def _rulebook() -> dict:
    return yaml.safe_load((ROOT / "docs/intake/user-story-csv-rulebook.yaml").read_text(encoding="utf-8"))


def _headers(rulebook: dict) -> list[str]:
    return headers_from_rulebook(rulebook)


_REVIEW_PACKAGE = {
    "review_priority": "High",
    "areas_requiring_attention": ["The cited capability that covers this need is not named."],
    "human_validation_required": ["Confirm which cited capability covers this need."],
    "approval_recommendation": "Review Required Before Approval",
}


def _review_required() -> str:
    return render_reviewer_guidance(_REVIEW_PACKAGE)


_GXP_YES = (
    "Yes because the product record is used for install base, cases, and fault records "
    "(this story, line 73)."
)
_GXP_YES_EFFECT = (
    "Yes because the cited record is a regulated quality status. "
    "Failure could affect data integrity."
)
_GXP_NO = "No because the quote record is used for sales pipeline and forecast (line 40)."
_GXP_NEED = (
    "Need Clarification because the cited text does not name whether this training status "
    "qualifies device service. The story records partner training completion on the partner record. "
    "Question: Does this training status qualify the partner to service a device or handle a complaint?"
)
_GXP_THIN_YES = "Yes because yes."
_GXP_THIN_NO = "No because no."
_GXP_THIN_NEED = "Need Clarification because waived. Question: which process?"


def _assessed(sentence: str) -> dict[str, str]:
    return {
        "Description": sentence,
        "Fit Gap Status": "Gap",
        "Feasibility": "Low",
    }


def _row(rulebook: dict, wit: str, **fields: str) -> dict[str, str]:
    headers = _headers(rulebook)
    base = {h: "" for h in headers}
    base["Work Item Type"] = wit
    if "Title" in fields:
        base["Title"] = fields.pop("Title")
    base.update(fields)
    apply_generation_defaults(rulebook, base)
    if "Title" not in headers:
        base.pop("Title", None)
    return base


def test_headers_match_excel_title_split() -> None:
    rulebook = _rulebook()
    headers = _headers(rulebook)
    assert headers == rulebook["csv"]["column_order"]
    assert headers == rulebook["columns"]["stories"]["order"]
    assert "Title" not in headers
    assert headers[:6] == ["State", "ID", "Work Item Type", "Title 1", "Title 2", "Title 3"]
    assert "Assigned To" in headers
    assert "User Story Type" in headers
    assert headers[headers.index("Acceptance Criteria") + 1] == "GxP Impact"
    assert headers[headers.index("GxP Impact") + 1] == "GxP Reasoning"
    assert headers[headers.index("Fit Gap Status") + 1] == "Fit Gap Reasoning"
    assert headers[headers.index("Fit Gap Reasoning") + 1] == "Feasibility"
    assert headers[headers.index("Feasibility") + 1] == "User Story Type"
    assert "Reviewer Guidance" not in headers
    assert "Task Type1" not in headers
    assert "Start Date" not in headers


def test_good_export_passes() -> None:
    rulebook = _rulebook()
    headers = _headers(rulebook)
    rows = [
        _row(
            rulebook,
            "Workshop",
            **{
                "Title 1": "WS-01 - Sample workshop",
                "Description": "Session scope",
                "Area Path": r"Day 2\Area",
            },
        ),
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Capture the record",
                **_assessed("As a user, I need to capture the record, so that downstream work can start."),
                "Acceptance Criteria": acceptance_criteria_cell("The record is saved", "A duplicate is rejected"),
                "GxP Impact": "Yes",
                "GxP Reasoning": _GXP_YES,
                "User Story Type": "Configuration",
            },
        ),
    ]
    with tempfile.TemporaryDirectory() as tmp:
        csv_path = Path(tmp) / "working.csv"
        write_csv(csv_path, headers, rows)
        file_headers, file_rows = _validate.read_csv_rows(csv_path)
        result = _validate.validate(rulebook, file_headers, file_rows)
        assert result["status"] == "PASS", result


def test_user_story_without_fit_gap_fails() -> None:
    rulebook = _rulebook()
    rows = [
        _row(
            rulebook,
            "Workshop",
            **{"Title 1": "WS-01 - Test", "Description": "Scope", "Area Path": r"Day 2\Area"},
        ),
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Capture the record",
                "Description": "As a user, I need to capture the record, so that value is delivered.",
                "Acceptance Criteria": acceptance_criteria_cell("One", "Two"),
            },
        ),
    ]
    findings, critical = validate_row_content(rulebook, rows)
    assert critical > 0
    assert any("Fit Gap Status" in item for item in findings)


def test_fit_gap_status_must_be_a_classification() -> None:
    rulebook = _rulebook()
    assessed = _assessed("As a user, I need to capture the record, so that value is delivered.")
    assessed["Fit Gap Status"] = "Unknown"
    rows = [
        _row(
            rulebook,
            "Workshop",
            **{"Title 1": "WS-01 - Test", "Description": "Scope", "Area Path": r"Day 2\Area"},
        ),
        _row(rulebook, "User Story", **{"Title 3": "Capture the record", **assessed, "Acceptance Criteria": acceptance_criteria_cell("One")}),
    ]
    findings, critical = validate_row_content(rulebook, rows)
    assert critical > 0
    assert any("Fit Gap Status must be" in item for item in findings)
    assert fit_gap_findings(assessed["Description"], "Gap", "Low") == []


def test_structured_fit_gap_stays_off_description() -> None:
    item = {
        "Work Item Type": "User Story",
        "Description": "As a user, I need to capture the record, so that value is delivered.",
        "fit_gap_assessment": {
            "classification": "Partial Fit",
            "process_sequence_id": "10.05.010.000",
            "hierarchy": {
                "end_to_end": {"title": "Acquire to dispose"},
                "process_area": {"title": "Define asset strategy"},
                "process": {"title": "Classify assets"},
            },
            "reasoning": "The cited context shows a configuration choice that is not settled.",
            "feasibility": "Medium",
            "clarification_required": "Yes",
            "questions": ["Which configuration is in scope?"],
        },
    }
    apply_fit_gap_assessment(item)
    assert item["Fit Gap Status"] == "Gap"
    assert item["fit_gap_assessment"]["classification"] == "Gap"
    assert item["fit_gap_assessment"]["process_sequence_id"] == "10.05.010.000"
    assert item["Fit Gap Reasoning"] == "The cited context shows a configuration choice that is not settled."
    assert "Fit Gap Reasoning" not in item["Description"]
    assert item["Feasibility"] == "Medium"
    assert item["Description"] == "As a user, I need to capture the record, so that value is delivered."
    assert "Fit-Gap Assessment" not in item["Description"]
    assert "Reasoning:" not in item["Description"]
    assert fit_gap_findings(item["Description"], item["Fit Gap Status"], item["Feasibility"]) == []
    assert fit_gap_findings(item["Description"], "Partial Fit", "Medium") != []


def test_reviewer_guidance_matches_review_package_shape() -> None:
    text = render_reviewer_guidance(
        {
            "review_priority": "High",
            "areas_requiring_attention": ["Regional routing logic is not defined."],
            "human_validation_required": ["Confirm routing rules by region."],
            "approval_recommendation": "Review Required Before Approval",
        }
    )
    assert text == (
        "Reviewer Guidance\n"
        "-----------------\n\n"
        "Review Priority:\n"
        "High\n\n"
        "Areas Requiring Attention:\n"
        "- Regional routing logic is not defined.\n\n"
        "Human Validation Required:\n"
        "- Confirm routing rules by region.\n\n"
        "Approval Recommendation:\n"
        "Review Required Before Approval\n"
    )


def test_reviewer_guidance_follows_clarification() -> None:
    item = {
        "Work Item Type": "User Story",
        "Description": "As a user, I need to capture the record, so that value is delivered.",
        "fit_gap_assessment": {
            "classification": "Partial Fit",
            "reasoning": "Standard assignment functionality appears available, however regional routing rules remain undefined.",
            "feasibility": "Medium",
            "clarification_required": "Yes",
            "questions": ["Should routing vary by country?"],
        },
    }
    apply_fit_gap_assessment(item)
    apply_reviewer_guidance(item)
    assert item["Fit Gap Status"] == "Gap"
    assert item["fit_gap_assessment"]["classification"] == "Gap"
    assert "Reviewer Guidance" not in item["Description"]
    assert item["Reviewer Guidance"] == ""
    assert reviewer_guidance_column_findings(item["Reviewer Guidance"], item["Description"]) == []
    assert item["Description"] == "As a user, I need to capture the record, so that value is delivered."
    assert fit_gap_findings(item["Description"], "Partial Fit", "Medium") != []
    assert reviewer_guidance_findings(item["Description"]) == []
    legacy = item["Description"] + "\n\n" + render_reviewer_guidance(
        {
            "review_priority": "High",
            "areas_requiring_attention": ["Should routing vary by country?"],
            "human_validation_required": ["Confirm before approval: Should routing vary by country?"],
            "approval_recommendation": "Review Required Before Approval",
        }
    )
    assert reviewer_guidance_findings(legacy) != []


def test_consolidated_reviewer_guidance_dedupes() -> None:
    from ado_user_story_csv_layout import (
        consolidate_reviewer_guidance,
        render_consolidated_reviewer_guidance_summary,
    )

    assessments = [
        {
            "classification": "Gap",
            "feasibility": "Medium",
            "clarification_required": "Yes",
            "questions": ["Should routing vary by country?"],
        },
        {
            "classification": "Gap",
            "feasibility": "Low",
            "clarification_required": "Yes",
            "questions": ["Should routing vary by country?"],
        },
    ]
    package = consolidate_reviewer_guidance(assessments)
    assert package["review_priority"] == "High"
    assert len(package["topics"]) == 1
    assert package["topics"][0]["decision"].count("Should routing vary by country") == 1
    text = render_consolidated_reviewer_guidance_summary(package)
    assert text.startswith("Reviewer Guidance Summary")
    assert "Overall Review Priority:" in text
    assert "Key Areas Requiring Attention:" in text
    assert "Why it matters:" in text
    assert "Impact if not validated:" in text
    assert "Human Validation Required:" in text
    assert "Review Recommendations:" in text
    assert "Review Required Before Approval" in text
    assert text.count("Should routing vary by country") == 1


def test_feasibility_is_independent_of_classification() -> None:
    gap_medium = render_fit_gap_section(
        {
            "classification": "Gap",
            "reasoning": "Support is not confirmed. The business outcome is specific enough to implement once the rule is confirmed.",
            "feasibility": "Medium",
            "clarification_required": "Yes",
            "questions": ["Which rule should be used?"],
        }
    )
    fit_low = render_fit_gap_section(
        {
            "classification": "Fit",
            "reasoning": "A cited standard capability covers the need. The rollout dependency is still unsettled.",
            "feasibility": "Low",
            "clarification_required": "Yes",
            "questions": ["Which rollout dependency blocks implementation?"],
        }
    )
    assert "Potential Classification: Gap" in gap_medium
    assert "Feasibility: Medium" in gap_medium
    sentence = "As a user, I need to capture the record, so that value is delivered."
    assert fit_gap_findings(sentence, "Gap", "Medium") == []
    assert fit_gap_findings(sentence + "\n\n" + gap_medium, "Gap", "Medium") != []
    assert "Potential Classification: Fit" in fit_low
    assert "Feasibility: Low" in fit_low
    assert fit_gap_findings(sentence, "Fit", "Low") == []
    assert fit_gap_findings(sentence + "\n\n" + fit_low, "Fit", "Low") != []


def test_user_story_area_path_allowed() -> None:
    rulebook = _rulebook()
    rows = [
        _row(
            rulebook,
            "Workshop",
            **{"Title 1": "WS-01 - Test", "Description": "Scope", "Area Path": r"Day 2\Area"},
        ),
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Capture the record",
                "Description": "As a user, I need to capture the record, so that value is delivered.",
                "Area Path": r"Day 2\Area",
                "Acceptance Criteria": acceptance_criteria_cell("One", "Two"),
            },
        ),
    ]
    findings, critical = validate_structure(rulebook, rows)
    assert not any("Area Path must be empty" in f for f in findings), findings
    assert critical == 0, findings


def test_legacy_title_projects_to_title_3() -> None:
    rulebook = _rulebook()
    headers = _headers(rulebook)
    row = {h: "" for h in headers}
    row["Work Item Type"] = "User Story"
    row["Title"] = "Capture the record"
    apply_generation_defaults(rulebook, row)
    assert row["Title 3"] == "Capture the record"
    assert row.get("Title 1", "") == ""
    assert row.get("Title 2", "") == ""


def test_single_line_ac_fails() -> None:
    rulebook = _rulebook()
    bad = [
        _row(
            rulebook,
            "Workshop",
            **{"Title 1": "WS-01 - Test Workshop", "Description": "Scope", "Area Path": r"Day 2\Area"},
        ),
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Bad AC",
                "Description": "As a user, I need to test AC layout, so that ADO import works.",
                "Acceptance Criteria": "- One - Two on one line",
            },
        ),
    ]
    findings, critical = validate_structure(rulebook, bad)
    assert critical > 0
    assert any("one '- ' bullet per line" in f for f in findings) or any(
        "multiple on one line" in f for f in findings
    )


def test_duplicate_acceptance_criteria_fails() -> None:
    rulebook = _rulebook()
    bad = [
        _row(
            rulebook,
            "Workshop",
            **{"Title 1": "WS-01 - Test Workshop", "Description": "Scope", "Area Path": r"Day 2\Area"},
        ),
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Capture the record",
                "Description": "As a user, I need to capture the record, so that value is delivered.",
                "Acceptance Criteria": acceptance_criteria_cell("The record is saved", "The record is saved"),
            },
        ),
    ]
    findings, critical = validate_structure(rulebook, bad)
    assert critical > 0
    assert any("repeats the same outcome" in f for f in findings)


def test_traceable_test_case_passes() -> None:
    rulebook = _rulebook()
    rows = [
        _row(rulebook, "Epic", **{"ID": "67476", "Title 1": "16. Catalog epic", "Description": "Catalog epic"}),
        _row(rulebook, "Feature", **{"ID": "67535", "Title 2": "Catalog feature", "Description": "Catalog feature"}),
        _row(
            rulebook,
            "Test Case",
            **{
                "Title 3": "Order waits for approval",
                "Description": (
                    "Transcript: artifacts/intake/session.txt#00:12:00\n"
                    "Epic: 67476 | 16. Catalog epic\n"
                    "Feature: 67535 | Catalog feature\n"
                    "Steps:\n"
                    "1. Submit a sales order that the transcript says must be approved"
                ),
                "Acceptance Criteria": acceptance_criteria_cell("The order remains pending approval"),
            },
        ),
    ]
    findings, critical = validate_structure(rulebook, rows)
    assert critical == 0, findings
    result = _validate.validate(rulebook, _headers(rulebook), rows)
    assert result["status"] == "PASS", result


def test_public_xlsx_uses_rulebook_styling() -> None:
    from openpyxl import load_workbook

    rulebook = _rulebook()
    headers = _headers(rulebook)
    rows = [
        _row(
            rulebook,
            "Workshop",
            **{"Title 1": "WS-01 - Sample", "Description": "Scope", "Area Path": r"Day 2\Area"},
        ),
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Capture the record",
                "Description": "As a user, I need to capture the record, so that work can start.",
                "Acceptance Criteria": acceptance_criteria_cell("Saved"),
            },
        ),
    ]
    with tempfile.TemporaryDirectory() as tmp:
        xlsx = Path(tmp) / "out.xlsx"
        write_xlsx(xlsx, headers, rows, rulebook=rulebook, project_label="")
        wb = load_workbook(xlsx)
        assert wb.active.title == stories_sheet_name(rulebook, "")
        ws = wb.active
        assert [ws.cell(1, c).value for c in range(1, len(headers) + 1)] == headers
        assert ws.cell(2, 3).value == "Workshop"
        title1_col = headers.index("Title 1") + 1
        assert ws.cell(2, title1_col).value == "WS-01 - Sample"
        title3_col = headers.index("Title 3") + 1
        assert ws.cell(3, title3_col).value == "Capture the record"
        assigned_col = headers.index("Assigned To") + 1
        from openpyxl.utils import get_column_letter

        assert ws.column_dimensions[get_column_letter(assigned_col)].hidden is True
        fill = ws.cell(2, 3).fill
        rgb = getattr(fill.fgColor, "rgb", None)
        assert rgb in {"FFFFFF00", "FFFF00"} or str(rgb).endswith("FFFF00")


def test_gxp_impact_yes_passes() -> None:
    rulebook = _rulebook()
    rows = [
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Capture the record",
                **_assessed("As a user, I need to capture the record, so that downstream work can start."),
                "Acceptance Criteria": acceptance_criteria_cell("The record is saved"),
                "GxP Impact": "Yes",
                "GxP Reasoning": _GXP_YES,
                "User Story Type": "Workflow",
            },
        ),
    ]
    findings, critical = validate_row_content(rulebook, rows)
    assert critical == 0, findings
    assert findings == []

    effect = [
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Capture the record",
                **_assessed("As a user, I need to capture the record, so that downstream work can start."),
                "Acceptance Criteria": acceptance_criteria_cell("The record is saved"),
                "GxP Impact": "Yes",
                "GxP Reasoning": _GXP_YES_EFFECT,
                "User Story Type": "Workflow",
            },
        ),
    ]
    findings, critical = validate_row_content(rulebook, effect)
    assert critical == 0, findings
    assert findings == []


def test_gxp_impact_blank_or_illegal_fails() -> None:
    rulebook = _rulebook()
    assessed = _assessed("As a user, I need to capture the record, so that downstream work can start.")
    blank = [
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Capture the record",
                **assessed,
                "Acceptance Criteria": acceptance_criteria_cell("The record is saved"),
            },
        ),
    ]
    findings, critical = validate_row_content(rulebook, blank)
    assert critical > 0
    assert any("GxP Impact must be Yes, No, or Need Clarification" in item for item in findings)

    thin_yes = [
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Capture the record",
                **assessed,
                "Acceptance Criteria": acceptance_criteria_cell("The record is saved"),
                "GxP Impact": "Yes",
                "GxP Reasoning": _GXP_THIN_YES,
                "User Story Type": "Workflow",
            },
        ),
    ]
    findings, critical = validate_row_content(rulebook, thin_yes)
    assert critical > 0
    assert any("GxP Reasoning must explain why" in item for item in findings)

    thin_no = [
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Capture the record",
                **assessed,
                "Acceptance Criteria": acceptance_criteria_cell("The record is saved"),
                "GxP Impact": "No",
                "GxP Reasoning": _GXP_THIN_NO,
                "User Story Type": "Workflow",
            },
        ),
    ]
    findings, critical = validate_row_content(rulebook, thin_no)
    assert critical > 0
    assert any("GxP Reasoning must explain why" in item for item in findings)

    maybe = [
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Capture the record",
                **assessed,
                "Acceptance Criteria": acceptance_criteria_cell("The record is saved"),
                "GxP Impact": "Maybe",
            },
        ),
    ]
    findings, critical = validate_row_content(rulebook, maybe)
    assert critical > 0
    assert any("GxP Impact must be Yes, No, or Need Clarification" in item for item in findings)


def test_gxp_impact_need_clarification_passes() -> None:
    rulebook = _rulebook()
    rows = [
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Capture the record",
                **_assessed("As a user, I need to capture the record, so that downstream work can start."),
                "Acceptance Criteria": acceptance_criteria_cell("The record is saved"),
                "GxP Impact": "Need Clarification",
                "GxP Reasoning": _GXP_NEED,
                "User Story Type": "Workflow",
            },
        ),
    ]
    findings, critical = validate_row_content(rulebook, rows)
    assert critical == 0, findings
    assert findings == []

    thin = [
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Capture the record",
                **_assessed("As a user, I need to capture the record, so that downstream work can start."),
                "Acceptance Criteria": acceptance_criteria_cell("The record is saved"),
                "GxP Impact": "Need Clarification",
                "GxP Reasoning": _GXP_THIN_NEED,
                "User Story Type": "Workflow",
            },
        ),
    ]
    findings, critical = validate_row_content(rulebook, thin)
    assert critical > 0
    assert any("GxP Reasoning must explain why" in item for item in findings)


def test_gxp_impact_on_feature_fails() -> None:
    rulebook = _rulebook()
    rows = [
        _row(rulebook, "Feature", **{"Title 2": "Catalog feature", "GxP Impact": "Yes"}),
    ]
    findings, critical = validate_row_content(rulebook, rows)
    assert critical > 0
    assert any("GxP Impact must be empty" in item for item in findings)

    reasoned = [
        _row(
            rulebook,
            "Feature",
            **{"Title 2": "Catalog feature", "GxP Reasoning": _GXP_YES},
        ),
    ]
    findings, critical = validate_row_content(rulebook, reasoned)
    assert critical > 0
    assert any("GxP Reasoning must be empty" in item for item in findings)


def test_gxp_impact_line_in_description_fails() -> None:
    rulebook = _rulebook()
    assessed = _assessed("As a user, I need to capture the record, so that downstream work can start.")
    assessed["Description"] = assessed["Description"] + "\nGxP Impact: Need Clarification"
    rows = [
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Capture the record",
                **assessed,
                "Acceptance Criteria": acceptance_criteria_cell("The record is saved"),
                "GxP Impact": "Yes",
                "GxP Reasoning": _GXP_YES,
                "User Story Type": "Configuration",
            },
        ),
    ]
    findings, critical = validate_row_content(rulebook, rows)
    assert critical > 0
    assert any("GxP Impact column" in item for item in findings)


def test_user_story_type_passes() -> None:
    rulebook = _rulebook()
    rows = [
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Load the legacy records",
                **_assessed("As a user, I need to load the legacy records, so that the new system can use them."),
                "Acceptance Criteria": acceptance_criteria_cell("The legacy records are loaded"),
                "GxP Impact": "No",
                "GxP Reasoning": _GXP_NO,
                "User Story Type": "Conversion",
            },
        ),
    ]
    findings, critical = validate_row_content(rulebook, rows)
    assert critical == 0, findings
    assert findings == []


def test_user_story_type_blank_or_illegal_fails() -> None:
    rulebook = _rulebook()
    assessed = _assessed("As a user, I need to capture the record, so that downstream work can start.")
    blank = [
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Capture the record",
                **assessed,
                "Acceptance Criteria": acceptance_criteria_cell("The record is saved"),
                "GxP Impact": "Yes",
            },
        ),
    ]
    findings, critical = validate_row_content(rulebook, blank)
    assert critical > 0
    assert any("User Story Type must be Workflow" in item for item in findings)

    extension = [
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Capture the record",
                **assessed,
                "Acceptance Criteria": acceptance_criteria_cell("The record is saved"),
                "GxP Impact": "Yes",
                "User Story Type": "Extension",
            },
        ),
    ]
    findings, critical = validate_row_content(rulebook, extension)
    assert critical > 0
    assert any("User Story Type must be Workflow" in item for item in findings)


def test_user_story_type_on_feature_fails() -> None:
    rulebook = _rulebook()
    rows = [
        _row(rulebook, "Feature", **{"Title 2": "Catalog feature", "User Story Type": "Report"}),
    ]
    findings, critical = validate_row_content(rulebook, rows)
    assert critical > 0
    assert any("User Story Type must be empty" in item for item in findings)


def test_user_story_type_line_in_description_fails() -> None:
    rulebook = _rulebook()
    assessed = _assessed("As a user, I need to capture the record, so that downstream work can start.")
    assessed["Description"] = assessed["Description"] + "\nUser Story Type: Report"
    rows = [
        _row(
            rulebook,
            "User Story",
            **{
                "Title 3": "Capture the record",
                **assessed,
                "Acceptance Criteria": acceptance_criteria_cell("The record is saved"),
                "GxP Impact": "Yes",
                "User Story Type": "Report",
            },
        ),
    ]
    findings, critical = validate_row_content(rulebook, rows)
    assert critical > 0
    assert any("User Story Type column" in item for item in findings)


def main() -> int:
    test_headers_match_excel_title_split()
    test_good_export_passes()
    test_user_story_without_fit_gap_fails()
    test_fit_gap_status_must_be_a_classification()
    test_structured_fit_gap_stays_off_description()
    test_reviewer_guidance_matches_review_package_shape()
    test_reviewer_guidance_follows_clarification()
    test_consolidated_reviewer_guidance_dedupes()
    test_feasibility_is_independent_of_classification()
    test_user_story_area_path_allowed()
    test_legacy_title_projects_to_title_3()
    test_single_line_ac_fails()
    test_duplicate_acceptance_criteria_fails()
    test_traceable_test_case_passes()
    test_public_xlsx_uses_rulebook_styling()
    test_gxp_impact_yes_passes()
    test_gxp_impact_blank_or_illegal_fails()
    test_gxp_impact_need_clarification_passes()
    test_gxp_impact_on_feature_fails()
    test_gxp_impact_line_in_description_fails()
    test_user_story_type_passes()
    test_user_story_type_blank_or_illegal_fails()
    test_user_story_type_on_feature_fails()
    test_user_story_type_line_in_description_fails()
    print("ado_user_story_csv_layout tests OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
