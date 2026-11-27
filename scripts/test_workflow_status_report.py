#!/usr/bin/env python3
"""Formatting tests for workflow status reports. Run: python scripts/test_workflow_status_report.py"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from workflow_status_report import (  # noqa: E402
    format_workflow_status,
    register_open_items,
)

SCHEMA = ROOT / ".cursor" / "templates" / "workflow-status-report.schema.json"


def test_blocked_shape_pass_is_not_complete() -> None:
    text = format_workflow_status(
        {
            "status": "PASS",
            "workflow_status": "BLOCKED",
            "blocking_row_count": 2,
            "open_blocking_ids": ["DQ-102", "DQ-103"],
            "open_blocking_questions": ["Missing SOW.json", "Ambiguous parent feature"],
            "gate_reason": "open_blocking",
        }
    )
    assert text.startswith("BLOCKED")
    assert "Open Questions:" in text
    assert "- DQ-102 Missing SOW.json" in text
    assert "- DQ-103 Ambiguous parent feature" in text
    assert "Action Required:" in text
    assert "Answer or waive the listed DQs." in text
    assert "blocking_row_count: 2" in text
    assert "open_blocking_ids: DQ-102, DQ-103" in text
    assert "gate_reason: open_blocking" in text
    assert "workflow_status: BLOCKED" in text
    assert "✅" not in text
    assert "Next command" not in text
    assert "\nCOMPLETE\n" not in f"\n{text}\n"


def test_complete_lists_non_blocking_without_blocking_action() -> None:
    text = format_workflow_status(
        {
            "status": "PASS",
            "workflow_status": "COMPLETE",
            "gate_reason": "clear",
            "open_non_blocking_ids": ["DQ-OPT-1"],
        }
    )
    assert text.startswith("COMPLETE")
    assert "workflow_status: COMPLETE" in text
    assert "- DQ-OPT-1" in text
    assert "Answer or waive the listed DQs." not in text
    assert "✅" not in text


def test_fail_has_no_completion_banner() -> None:
    text = format_workflow_status(
        {
            "status": "FAIL",
            "workflow_status": "FAIL",
            "findings": ["header mismatch"],
        }
    )
    assert text.startswith("FAIL")
    assert "workflow_status: FAIL" in text
    assert "- header mismatch" in text
    assert "✅" not in text
    assert "Next command" not in text


def test_missing_workflow_status_is_not_inferred() -> None:
    text = format_workflow_status({"status": "PASS"})
    assert "workflow_status: (not recorded)" in text
    assert "COMPLETE" not in text
    assert "BLOCKED" not in text


def test_register_table_copies_stored_rows() -> None:
    table = register_open_items(
        {
            "items": [
                {
                    "id": "DQ-102",
                    "condition": "missing_catalog",
                    "blocking": True,
                    "status": "open",
                    "question": "Where is SOW.json?",
                    "answer": None,
                },
                {
                    "id": "DQ-102",
                    "condition": "missing_catalog",
                    "blocking": True,
                    "status": "answered",
                    "question": "Where is SOW.json?",
                    "answer": "Operator supplied the catalog.",
                },
            ]
        }
    )
    assert "Where is SOW.json?" in table
    assert "Operator supplied the catalog." in table
    assert "| DQ-102 | missing_catalog | True | open |" in table
    assert "| DQ-102 | missing_catalog | True | answered |" in table


def test_cli_prints_report_and_register() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        report = directory / "report.json"
        register = directory / "open-dq.json"
        report.write_text(
            json.dumps(
                {
                    "status": "PASS",
                    "workflow_status": "BLOCKED",
                    "blocking_row_count": 1,
                    "open_blocking_ids": ["DQ-102"],
                    "open_blocking_questions": ["Missing SOW.json"],
                    "gate_reason": "open_blocking",
                }
            ),
            encoding="utf-8",
        )
        register.write_text(
            json.dumps(
                {
                    "items": [
                        {
                            "id": "DQ-102",
                            "condition": "missing_catalog",
                            "blocking": True,
                            "status": "open",
                            "question": "Missing SOW.json",
                        }
                    ]
                }
            ),
            encoding="utf-8",
        )
        proc = subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts" / "workflow_status_report.py"),
                "--report",
                str(report),
                "--register",
                str(register),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            cwd=str(ROOT),
        )
        assert proc.returncode == 0, proc.stderr
        assert "BLOCKED" in proc.stdout
        assert "DQ-102 Missing SOW.json" in proc.stdout
        assert "missing_catalog" in proc.stdout


def test_schema_requires_blocked_fields() -> None:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    assert schema["properties"]["workflow_status"]["enum"] == ["COMPLETE", "BLOCKED", "FAIL"]
    assert "blocking_row_count" in schema["properties"]
    assert "open_blocking_ids" in schema["properties"]
    assert "open_blocking_questions" in schema["properties"]
    assert "gate_reason" in schema["properties"]


def main() -> None:
    tests = (
        test_blocked_shape_pass_is_not_complete,
        test_complete_lists_non_blocking_without_blocking_action,
        test_fail_has_no_completion_banner,
        test_missing_workflow_status_is_not_inferred,
        test_register_table_copies_stored_rows,
        test_cli_prints_report_and_register,
        test_schema_requires_blocked_fields,
    )
    for test in tests:
        test()
        print(f"PASS {test.__name__}")
    print(f"PASS {len(tests)} workflow status report tests")


if __name__ == "__main__":
    main()
