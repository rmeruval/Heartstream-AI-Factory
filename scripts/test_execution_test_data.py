#!/usr/bin/env python3
"""Regression tests for the Playwright prerequisite and case test-data reader.

Run: python scripts/test_execution_test_data.py
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from openpyxl import Workbook  # noqa: E402

from execution_test_data import collect, main  # noqa: E402
from playwright_execution_results_xlsx import application_from_pretest  # noqa: E402

HEADERS = [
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


def _write_workbook(path: Path) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Test Cases"
    ws.append(HEADERS)
    pretest = "The tester is signed in to Sales. A lead exists."
    cases = [
        (
            "TC-110467-001",
            "Assign the shared lead",
            "Test Case ID: TC-110467-001",
            "Select the assignee using Test Data.",
        ),
        (
            "TC-110464-001",
            "Create a lead",
            "Test Case ID: TC-110464-001",
            "Enter Topic using Test Data.",
        ),
        (
            "TC-110465-001",
            "Blocked source list",
            "Test Case ID: TC-110465-001 | Execution Status: Blocked - Pending Clarification",
            "Choose a source.",
        ),
    ]
    for case_id, title, description, action in cases:
        ws.append(
            [
                "",
                "Test Case",
                title,
                "",
                "",
                "",
                "",
                "",
                "Design",
                "",
                "",
                pretest,
                description,
            ]
        )
        ws.append(["", "", "", "1", action, "The value is stored.", "", "", "", "", "", "", ""])
    wb.save(path)
    wb.close()


def _write_files(feature: Path) -> None:
    feature.mkdir(parents=True)
    (feature / "prerequisite-test-data.md").write_text(
        "\n".join(
            [
                "# Prerequisite test data",
                "",
                "Feature: Lead_Scoring",
                "",
                "## Lead HS-LEAD-S1-OPEN",
                "Used by: TC-110467-001",
                "- Topic = HS-LEAD-S1-OPEN (required, tester data, not a story fact)",
                "- Last Name = Hale (required, tester data, not a story fact)",
                "",
                "## Lead HS-LEAD-BLOCKED",
                "Used by: TC-110465-001",
                "- Topic = HS-LEAD-BLOCKED (required, tester data, not a story fact)",
                "",
            ]
        ),
        encoding="utf-8",
    )
    existing = feature / "110467" / "TC-110467-001"
    existing.mkdir(parents=True)
    (existing / "test-data.md").write_text(
        "\n".join(
            [
                "# Assign the shared lead",
                "",
                "Test Case ID: TC-110467-001",
                "Application: Sales",
                "Use: existing",
                "",
                "## Record opened",
                "Lead Topic = HS-LEAD-S1-OPEN",
                "Defined in ../../prerequisite-test-data.md. This file does not create that record.",
                "",
                "## Used during execution",
                "- District manager = Jordan Hale (asked by this case, tester data, not a story fact)",
                "",
            ]
        ),
        encoding="utf-8",
    )
    created = feature / "110464" / "TC-110464-001"
    created.mkdir(parents=True)
    (created / "test-data.md").write_text(
        "\n".join(
            [
                "# Create a lead",
                "",
                "Test Case ID: TC-110464-001",
                "Application: Sales",
                "Use: create",
                "",
                "## Record opened",
                "None.",
                "",
                "## Used during execution",
                "- Topic = HS-LEAD-110464-001 (required, tester data, not a story fact)",
                "- Last Name = Hale (required, tester data, not a story fact)",
                "",
            ]
        ),
        encoding="utf-8",
    )
    blocked = feature / "110465" / "TC-110465-001"
    blocked.mkdir(parents=True)
    (blocked / "test-data.md").write_text(
        "\n".join(
            [
                "# Blocked source list",
                "",
                "Test Case ID: TC-110465-001",
                "Application: Sales",
                "Use: blocked",
                "",
                "## Record opened",
                "None.",
                "",
                "## Used during execution",
                "None. This case is blocked. No records are added to the feature file.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def test_signed_in_sales_is_crm() -> None:
    assert application_from_pretest("The tester is signed in to Sales.") == "Sales"
    assert application_from_pretest("The tester is signed in to Sales as an Inside Sales user.") == "Sales"
    assert (
        application_from_pretest("The tester is signed in to Finance and Operations as a clerk.")
        == "Finance and Operations"
    )
    assert application_from_pretest("Application: Sales. The tester is signed in to Finance and Operations.") == "Sales"
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        workbook = root / "cases.xlsx"
        feature = root / "Lead_Scoring"
        _write_workbook(workbook)
        _write_files(feature)
        payload = collect(workbook, feature, "--CRM", ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml")
    assert payload["application"] == "CRM"
    selected = {case["test_case_id"]: case for case in payload["selected_cases"]}
    assert set(selected) == {"TC-110467-001", "TC-110464-001"}
    assert selected["TC-110467-001"]["application"] == "Sales"
    assert selected["TC-110467-001"]["use"] == "existing"
    assert selected["TC-110467-001"]["execution_fields"] == [
        {
            "name": "District manager",
            "value": "Jordan Hale",
            "note": "asked by this case, tester data, not a story fact",
        }
    ]
    assert selected["TC-110464-001"]["use"] == "create"
    assert [field["name"] for field in selected["TC-110464-001"]["execution_fields"]] == [
        "Topic",
        "Last Name",
    ]
    assert [row["key_value"] for row in payload["prerequisites"]] == ["HS-LEAD-S1-OPEN"]
    assert payload["prerequisites"][0]["opened_by"] == ["TC-110467-001"]
    assert payload["prerequisites"][0]["key_field"] == "Topic"
    assert "TC-110465-001" in payload["omitted_blocked"]
    assert "HS-LEAD-BLOCKED" not in {row["key_value"] for row in payload["prerequisites"]}


def test_missing_feature_file_stops() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        workbook = root / "cases.xlsx"
        feature = root / "Lead_Scoring"
        _write_workbook(workbook)
        _write_files(feature)
        (feature / "prerequisite-test-data.md").unlink()
        code = main(
            [
                "--workbook",
                str(workbook),
                "--feature-dir",
                str(feature),
                "--application",
                "--CRM",
            ]
        )
    assert code == 2


def test_cli_prints_the_shared_lead() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        workbook = root / "cases.xlsx"
        feature = root / "Lead_Scoring"
        _write_workbook(workbook)
        _write_files(feature)
        captured: dict[str, str] = {}

        def _print(text: str) -> None:
            captured["out"] = text

        real_print = __import__("builtins").print
        import builtins

        builtins.print = _print
        try:
            code = main(
                [
                    "--workbook",
                    str(workbook),
                    "--feature-dir",
                    str(feature),
                    "--application",
                    "--CRM",
                ]
            )
        finally:
            builtins.print = real_print
    assert code == 0
    payload = json.loads(captured["out"])
    assert payload["prerequisites"][0]["key_value"] == "HS-LEAD-S1-OPEN"


if __name__ == "__main__":
    test_signed_in_sales_is_crm()
    test_missing_feature_file_stops()
    test_cli_prints_the_shared_lead()
    print("PASS")
