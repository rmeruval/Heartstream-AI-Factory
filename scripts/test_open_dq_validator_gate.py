#!/usr/bin/env python3
"""Validator wiring for scripts/open-dq-gate.py.

Scenarios A-F prove a shape PASS cannot become COMPLETE while a blocking
Open DQ is unresolved. Run: python scripts/test_open_dq_validator_gate.py
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from ado_user_story_csv_layout import (  # noqa: E402
    acceptance_criteria_cell,
    apply_generation_defaults,
    headers_from_rulebook,
    write_csv,
)
import open_dq_enforcement as enforcement  # noqa: E402

GATE = ROOT / "scripts" / "open-dq-gate.py"
CSV_VALIDATOR = ROOT / "scripts" / "validate-user-story-csv.py"
INTAKE = ROOT / "artifacts" / "intake"
VALIDATORS = (
    "validate-user-story-csv.py",
    "validate-msd-test-case-xlsx.py",
    "validate-sow-coverage.py",
    "validate-user-story-workshop-scope.py",
    "validate-user-story-business-entity-scope.py",
)


def _item(**overrides: object) -> dict:
    item = {
        "id": "DQ-PHASE5-001",
        "command": "/generate-user-stories-from-transcript",
        "condition": "missing_required_input",
        "blocking": True,
        "owner": "Operator",
        "status": "open",
        "question": "Which required input is missing?",
        "answer": None,
        "created_at": "2026-10-26T12:00:00+05:30",
        "resolved_at": None,
        "scope": "run",
        "source_path": "artifacts/intake/sample.csv",
        "source_locator": "sample.csv#row-1",
        "raised_by": "test-open-dq-validator-gate",
    }
    item.update(overrides)
    return item


def _write_register(directory: Path, items: list[dict], name: str = "open-dq.json") -> Path:
    path = directory / name
    payload = {
        "schema_version": "1.0",
        "command": "/generate-user-stories-from-transcript",
        "run_date": "2026-10-26",
        "register_path": str(path),
        "items": items,
    }
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path


def _rulebook() -> dict:
    return yaml.safe_load((ROOT / "docs/intake/user-story-csv-rulebook.yaml").read_text(encoding="utf-8"))


def _row(rulebook: dict, headers: list[str], wit: str, **fields: str) -> dict[str, str]:
    base = {header: "" for header in headers}
    base["Work Item Type"] = wit
    base.update(fields)
    apply_generation_defaults(rulebook, base)
    return base


def _passing_csv(directory: Path) -> Path:
    rulebook = _rulebook()
    headers = headers_from_rulebook(rulebook)
    rows = [
        _row(
            rulebook,
            headers,
            "Workshop",
            **{
                "Title 1": "WS-01 - Sample workshop",
                "Description": "Session scope",
                "Area Path": r"Day 2\Area",
            },
        ),
        _row(
            rulebook,
            headers,
            "User Story",
            **{
                "Title 3": "Capture the record",
                "Description": "As a user, I need to capture the record, so that downstream work can start.",
                "Fit Gap Status": "Gap",
                "Feasibility": "Low",
                "Acceptance Criteria": acceptance_criteria_cell("The record is saved", "A duplicate is rejected"),
                "GxP Impact": "Yes",
                "GxP Reasoning": "Yes because the cited record is a regulated quality status. Failure could affect data integrity.",
                "User Story Type": "Configuration",
            },
        ),
    ]
    path = directory / "working.csv"
    write_csv(path, headers, rows)
    return path


def _run_validator(csv_path: Path, register: Path | None, report: Path, *extra: str) -> tuple[int, dict]:
    command = [
        sys.executable,
        str(CSV_VALIDATOR),
        "--csv",
        str(csv_path),
        "--report",
        str(report),
        "--no-require-register",
    ]
    # Historical skip is opt-in. Scenario runs pass the register and require it.
    if register is not None:
        command = [part for part in command if part != "--no-require-register"]
        command.extend(["--register", str(register)])
    command.extend(extra)
    proc = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", cwd=str(ROOT))
    payload = json.loads(report.read_text(encoding="utf-8"))
    assert json.loads(proc.stdout)["workflow_status"] == payload["workflow_status"]
    return proc.returncode, payload


def _run_gate(register: Path) -> int:
    proc = subprocess.run(
        [
            sys.executable,
            str(GATE),
            "--register",
            str(register),
            "--json",
            "--require-register",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=str(ROOT),
    )
    return proc.returncode


def test_scenarios_a_through_f() -> None:
    scenarios = (
        ("A", "missing_required_input", True, "open", 2, "BLOCKED", "DQ-PHASE5-A"),
        ("B", "missing_required_input", True, "answered", 0, "COMPLETE", "DQ-PHASE5-B"),
        ("C", "missing_optional_input", False, "open", 0, "COMPLETE", "DQ-PHASE5-C"),
        ("D", "missing_catalog", True, "open", 2, "BLOCKED", "DQ-PHASE5-D"),
        ("E", "ambiguous_parent_feature", True, "open", 2, "BLOCKED", "DQ-PHASE5-E"),
        ("F", "missing_application", True, "open", 2, "BLOCKED", "DQ-PHASE5-F"),
    )
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        csv_path = _passing_csv(directory)
        for name, condition, blocking, status, gate_exit, workflow, item_id in scenarios:
            overrides: dict[str, object] = {
                "id": item_id,
                "condition": condition,
                "blocking": blocking,
                "status": status,
                "question": f"Scenario {name}: {condition}",
            }
            if status == "answered":
                overrides["answer"] = "Operator answered this question."
                overrides["resolved_at"] = "2026-10-26T13:00:00+05:30"
            register = _write_register(directory, [_item(**overrides)], name=f"{name}-open-dq.json")
            assert _run_gate(register) == gate_exit, name
            report_path = directory / f"{name}-report.json"
            code, report = _run_validator(csv_path, register, report_path)
            assert report["status"] == "PASS", (name, report)
            assert report["gate_executed"] is True, name
            assert report["workflow_status"] == workflow, (name, report)
            assert code == (0 if workflow == "COMPLETE" else 2), (name, code, report)
            if workflow == "BLOCKED":
                assert report["open_dq_gate"] == "FAIL", name
                assert report["open_dq_gate_exit"] == 2, name
                assert report["blocking_row_count"] == 1, name
                assert report["open_blocking_ids"] == [item_id], name
                assert report["workflow_status"] != "COMPLETE"
            else:
                assert report["open_dq_gate"] == "PASS", name
                assert report["open_dq_gate_exit"] == 0, name
                assert report["blocking_row_count"] == 0, name
                assert report["open_blocking_ids"] == [], name


def test_malformed_register_is_blocked() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        csv_path = _passing_csv(directory)
        register = directory / "broken-open-dq.json"
        register.write_text("{not-json", encoding="utf-8")
        report_path = directory / "report.json"
        code, report = _run_validator(csv_path, register, report_path)
        assert code == 2, report
        assert report["status"] == "PASS"
        assert report["workflow_status"] == "BLOCKED"
        assert report["open_dq_gate"] == "FAIL"
        assert report["open_dq_gate_exit"] == 1
        assert report["gate_diagnostic"]
        assert "COMPLETE" != report["workflow_status"]


def test_gate_crash_is_blocked() -> None:
    original = enforcement.subprocess.run

    def boom(*_args, **_kwargs):
        raise OSError("simulated gate crash")

    enforcement.subprocess.run = boom
    try:
        report = {"status": "PASS", "findings": []}
        code = enforcement.attach_open_dq_gate(
            report,
            register="artifacts/intake/does-not-need-to-exist.json",
            no_require_register=False,
        )
    finally:
        enforcement.subprocess.run = original
    assert code == 2
    assert report["workflow_status"] == "BLOCKED"
    assert report["gate_executed"] is True
    assert "simulated gate crash" in str(report["gate_diagnostic"])


def test_missing_register_path_is_blocked() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        csv_path = _passing_csv(directory)
        missing = directory / "absent-open-dq.json"
        report_path = directory / "report.json"
        code, report = _run_validator(csv_path, missing, report_path)
        assert code == 2, report
        assert report["workflow_status"] == "BLOCKED"
        assert report["gate_reason"] == "missing_register"
        assert report["blocking_row_count"] == 0


def test_historical_skip_allows_complete() -> None:
    fixture = INTAKE / "2099-01-01-open-dq.json"
    INTAKE.mkdir(parents=True, exist_ok=True)
    try:
        _write_register(
            INTAKE,
            [_item(id="DQ-PHASE5-HIST", condition="missing_catalog", blocking=True, status="open")],
            name="2099-01-01-open-dq.json",
        )
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            csv_path = _passing_csv(directory)
            report_path = directory / "report.json"
            command = [
                sys.executable,
                str(CSV_VALIDATOR),
                "--csv",
                str(csv_path),
                "--report",
                str(report_path),
                "--no-require-register",
            ]
            proc = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", cwd=str(ROOT))
            report = json.loads(report_path.read_text(encoding="utf-8"))
            assert proc.returncode == 0, proc.stderr
            assert report["status"] == "PASS"
            assert report["workflow_status"] == "COMPLETE"
            assert report["gate_executed"] is False
            assert report["open_dq_gate"] == "SKIP"
    finally:
        fixture.unlink(missing_ok=True)


def test_discovered_blocking_register_blocks_without_flag() -> None:
    fixture = INTAKE / "2099-01-01-open-dq.json"
    INTAKE.mkdir(parents=True, exist_ok=True)
    try:
        _write_register(
            INTAKE,
            [_item(id="DQ-PHASE5-DISC", condition="missing_application", blocking=True, status="open")],
            name="2099-01-01-open-dq.json",
        )
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            csv_path = _passing_csv(directory)
            report_path = directory / "report.json"
            command = [
                sys.executable,
                str(CSV_VALIDATOR),
                "--csv",
                str(csv_path),
                "--report",
                str(report_path),
            ]
            proc = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", cwd=str(ROOT))
            report = json.loads(report_path.read_text(encoding="utf-8"))
            assert proc.returncode == 2, (proc.returncode, proc.stderr, report)
            assert report["status"] == "PASS"
            assert report["workflow_status"] == "BLOCKED"
            assert "DQ-PHASE5-DISC" in report["open_blocking_ids"]
            assert report["blocking_row_count"] >= 1
            assert "BLOCKED" in proc.stderr
    finally:
        fixture.unlink(missing_ok=True)


def test_shape_fail_and_open_blocking_is_blocked() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        csv_path = directory / "bad.csv"
        csv_path.write_text("Nope\n", encoding="utf-8")
        register = _write_register(
            directory,
            [_item(id="DQ-PHASE5-BOTH", condition="ambiguous_parent_feature", blocking=True, status="open")],
        )
        report_path = directory / "report.json"
        code, report = _run_validator(csv_path, register, report_path)
        assert code == 2, report
        assert report["status"] == "FAIL"
        assert report["workflow_status"] == "BLOCKED"


def test_validators_accept_register_flag() -> None:
    for name in VALIDATORS:
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / name), "--help"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            cwd=str(ROOT),
        )
        assert proc.returncode == 0, name
        assert "--register" in proc.stdout, name
        assert "--no-require-register" in proc.stdout, name


def main() -> None:
    tests = (
        test_scenarios_a_through_f,
        test_malformed_register_is_blocked,
        test_gate_crash_is_blocked,
        test_missing_register_path_is_blocked,
        test_historical_skip_allows_complete,
        test_discovered_blocking_register_blocks_without_flag,
        test_shape_fail_and_open_blocking_is_blocked,
        test_validators_accept_register_flag,
    )
    for test in tests:
        test()
        print(f"PASS {test.__name__}")
    print(f"PASS {len(tests)} validator gate tests")


if __name__ == "__main__":
    main()
