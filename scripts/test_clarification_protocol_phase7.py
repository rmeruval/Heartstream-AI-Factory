#!/usr/bin/env python3
"""End-to-end Clarification Protocol checks for Phase 7.

Runs the real gate, the user-story validator, the SOW mapper, and story
extraction. Prompt contracts are read from the command and orchestrator
files. This script does not write the live harness board.

Run: python scripts/test_clarification_protocol_phase7.py
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from importlib.machinery import SourceFileLoader

import test_open_dq_validator_gate as fixtures  # noqa: E402
from workflow_status_report import format_workflow_status  # noqa: E402

GATE = ROOT / "scripts" / "open-dq-gate.py"
MAPPER = ROOT / "scripts" / "map-user-stories-to-sow-features.py"
RULEBOOK = ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml"
EVIDENCE_PATH = ROOT / "artifacts" / "design" / "clarification-protocol-phase7-evidence.json"

_extract = SourceFileLoader(
    "msd_test_case_xlsx_phase7",
    str(ROOT / "scripts" / "msd_test_case_xlsx.py"),
).load_module()
_sow_map = SourceFileLoader(
    "map_user_stories_to_sow_features_phase7",
    str(MAPPER),
).load_module()


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _harness_status(workflow_status: str, gate_exit: int) -> str:
    """The status harness-updater is required to write. It does not edit progress.md."""
    if workflow_status == "COMPLETE" and gate_exit == 0:
        return "Done"
    if workflow_status == "BLOCKED":
        return "Blocked"
    if workflow_status == "FAIL":
        return "In progress"
    return "unchanged"


def _audit(command: str, report: dict, next_command: str) -> str:
    body = format_workflow_status(report)
    status = report.get("workflow_status")
    if status == "COMPLETE":
        banner = f"✅ /{command.lstrip('/')} complete.\n**Next command:** /{next_command.lstrip('/')}"
    elif status == "BLOCKED":
        banner = "(completion banner withheld)"
    else:
        banner = "(completion banner withheld)"
    return body + "\n\n" + banner


def _run_validator(csv_path: Path, register: Path, report_path: Path) -> tuple[int, dict, str]:
    command = [
        sys.executable,
        str(fixtures.CSV_VALIDATOR),
        "--csv",
        str(csv_path),
        "--report",
        str(report_path),
        "--register",
        str(register),
    ]
    proc = subprocess.run(
        command,
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=str(ROOT),
    )
    report = json.loads(report_path.read_text(encoding="utf-8"))
    return proc.returncode, report, proc.stderr


def _item(item_id: str, condition: str, blocking: bool, status: str, question: str, **extra: object) -> dict:
    return fixtures._item(
        id=item_id,
        condition=condition,
        blocking=blocking,
        status=status,
        question=question,
        command="/generate-user-stories-from-transcript",
        **extra,
    )


def _scenario_record(**fields: object) -> dict:
    return fields


def scenario_missing_sow(directory: Path) -> dict:
    out_xlsx = directory / "public.xlsx"
    log_json = directory / "map-log.json"
    created = directory / "missing-sow-open-dq.json"
    dummy_csv = directory / "missing.csv"
    dummy_csv.write_text("Work Item Type\nUser Story\n", encoding="utf-8")
    proc = subprocess.run(
        [
            sys.executable,
            str(MAPPER),
            "--csv",
            str(dummy_csv),
            "--feature-bpm",
            str(directory / "SOW-does-not-exist.json"),
            "--out-xlsx",
            str(out_xlsx),
            "--log-json",
            str(log_json),
            "--register",
            str(created),
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=str(ROOT),
    )
    command_text = _read(ROOT / ".cursor" / "commands" / "generate-user-stories-from-transcript.md")
    orchestrator = _read(ROOT / ".cursor" / "agents" / "orchestrator-agent.md")
    register = fixtures._write_register(
        directory,
        [_item("DQ-SOW-001", "missing_catalog", True, "open", "Where is SOW.json?")],
        name="sow-open-dq.json",
    )
    code, report, stderr = _run_validator(fixtures._passing_csv(directory), register, directory / "sow-report.json")
    gate = subprocess.run(
        [sys.executable, str(GATE), "--register", str(register), "--json", "--require-register"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=str(ROOT),
    )
    public_written = out_xlsx.is_file()
    created_items = json.loads(created.read_text(encoding="utf-8"))["items"]
    passed = (
        proc.returncode == 1
        and not public_written
        and created_items[0]["condition"] == "missing_catalog"
        and created_items[0]["blocking"] is True
        and created_items[0]["status"] == "open"
        and code == 2
        and report["workflow_status"] == "BLOCKED"
        and gate.returncode == 2
        and "missing_catalog" in command_text
        and "Do not write the public Excel" in command_text
        and "missing_catalog" in orchestrator
        and _harness_status(report["workflow_status"], report["open_dq_gate_exit"]) == "Blocked"
        and "DQ-SOW-001" in stderr
    )
    return _scenario_record(
        id=1,
        name="Missing SOW",
        command="/generate-user-stories-from-transcript",
        result="PASS" if passed else "FAIL",
        inputs={"sow": str(directory / "SOW-does-not-exist.json"), "public_excel": str(out_xlsx)},
        steps=[
            "map-user-stories-to-sow-features.py exits before writing when the feature BPM file is absent",
            "command and orchestrator require missing_catalog blocking and withhold the public Excel",
            "validator runs the gate on that open row",
        ],
        open_dq=json.loads(register.read_text(encoding="utf-8"))["items"],
        gate_exit=gate.returncode,
        validator_exit=code,
        workflow_status=report["workflow_status"],
        audit=_audit("generate-user-stories-from-transcript", report, "generate-test-cases-from-user-stories"),
        harness=_harness_status(report["workflow_status"], report["open_dq_gate_exit"]),
        public_excel_written=public_written,
        mapper_exit=proc.returncode,
        mapper_stderr=proc.stderr.strip(),
        register_created=str(created),
        register_created_by_mapper=created_items,
        observations=[
            "The mapper writes the missing_catalog row before it returns.",
            "A validator run with no register file still skips the gate. --no-require-register remains the historical opt-out.",
        ],
    )


def scenario_missing_application(directory: Path) -> dict:
    from openpyxl import Workbook

    src_rb = _extract.load_rulebook(_extract.DEFAULT_SOURCE_RULEBOOK)
    msd_rb = _extract.load_rulebook(_extract.DEFAULT_RULEBOOK)
    workbook = directory / "stories.xlsx"
    wb = Workbook()
    ws = wb.active
    headers = ["ID", "Work Item Type", "Title 3", "Description", "Acceptance Criteria", "Area Path"]
    for index, header in enumerate(headers, start=1):
        ws.cell(1, index, header)
    ws.cell(2, 1, "10001")
    ws.cell(2, 2, "User Story")
    ws.cell(2, 3, "Capture the record")
    ws.cell(2, 4, "As a user, I need to capture the record, so that work can start.")
    ws.cell(2, 5, "The record is saved.")
    ws.cell(2, 6, "")
    wb.save(workbook)
    extracted = _extract.extract_stories(workbook, src_rb, msd_rb)
    blob = json.dumps(extracted)
    rulebook = _read(RULEBOOK)
    command_text = _read(ROOT / ".cursor" / "commands" / "generate-test-cases-from-user-stories.md")
    register = fixtures._write_register(
        directory,
        [_item("DQ-APP-001", "missing_application", True, "open", "Which application should this case use?")],
        name="app-open-dq.json",
    )
    code, report, stderr = _run_validator(fixtures._passing_csv(directory), register, directory / "app-report.json")
    python_filled = "Microsoft Dynamics" in blob or "ASSUMPTION-MSDTC-APP" in blob
    rulebook_fills = "emit `platform`" in rulebook and "ASSUMPTION-MSDTC-APP" in rulebook
    passed = (
        not python_filled
        and not rulebook_fills
        and code == 2
        and report["workflow_status"] == "BLOCKED"
        and "Do not emit `Microsoft Dynamics`" in command_text
        and "DQ-APP-001" in stderr
    )
    return _scenario_record(
        id=2,
        name="Missing application",
        command="/generate-test-cases-from-user-stories",
        result="PASS" if passed else "FAIL",
        inputs={"workbook": str(workbook), "application_cited": False},
        steps=[
            "extract-stories on a story with no application citation",
            "read application_isv.rule in the MSD rulebook",
            "validator gate on an open missing_application row",
        ],
        open_dq=json.loads(register.read_text(encoding="utf-8"))["items"],
        gate_exit=report["open_dq_gate_exit"],
        validator_exit=code,
        workflow_status=report["workflow_status"],
        audit=_audit("generate-test-cases-from-user-stories", report, "expand-test-coverage"),
        harness=_harness_status(report["workflow_status"], report["open_dq_gate_exit"]),
        extract_contains_microsoft_dynamics=python_filled,
        grouping_key=extracted["stories"][0]["grouping_key"] if extracted["stories"] else None,
        rulebook_tells_model_to_emit_platform=rulebook_fills,
        command_forbids_fill="Do not emit `Microsoft Dynamics`" in command_text,
    )


def scenario_ambiguous_parent(directory: Path) -> dict:
    features = [
        {
            "workshop_code": "WS-A",
            "title": "Capture the record",
            "topic": "Capture the record",
            "description": "Capture the record",
            "annexure_minutes": "10",
        },
        {
            "workshop_code": "WS-B",
            "title": "Capture the record",
            "topic": "Capture the record",
            "description": "Capture the record",
            "annexure_minutes": "12",
        },
    ]
    row = {
        "Work Item Type": "User Story",
        "Title 3": "Capture the record",
        "Description": "As a user, I need to capture the record, so that work can start.",
        "Acceptance Criteria": "The record is saved.",
    }
    winners, why = _sow_map.resolve_sow_feature(
        "Capture the record",
        "Capture the record",
        features,
        [],
        62,
        8,
        3,
        sow_refs=[],
    )
    chosen = [item.get("workshop_code") for item in winners]
    register = fixtures._write_register(
        directory,
        [
            _item(
                "DQ-PARENT-001",
                "ambiguous_parent_feature",
                True,
                "open",
                "WS-A and WS-B tie for Capture the record. Which parent feature should be used?",
            )
        ],
        name="parent-open-dq.json",
    )
    code, report, _stderr = _run_validator(
        fixtures._passing_csv(directory),
        register,
        directory / "parent-report.json",
    )
    automatic_single = len(chosen) == 1
    no_selection = len(chosen) == 0
    passed = no_selection and not automatic_single and code == 2 and report["workflow_status"] == "BLOCKED"
    return _scenario_record(
        id=3,
        name="Ambiguous parent feature",
        command="/generate-user-stories-from-transcript",
        result="PASS" if passed else "FAIL",
        inputs={"features": ["WS-A", "WS-B"], "story": "Capture the record", "max_related_features": 3},
        steps=[
            "resolve_sow_feature with two catalog rows that score the same",
            "validator gate on an open ambiguous_parent_feature row",
        ],
        open_dq=json.loads(register.read_text(encoding="utf-8"))["items"],
        mapper_selected=chosen,
        mapper_rationale=why,
        automatic_single_parent=automatic_single,
        gate_exit=report["open_dq_gate_exit"],
        validator_exit=code,
        workflow_status=report["workflow_status"],
        audit=_audit("generate-user-stories-from-transcript", report, "generate-test-cases-from-user-stories"),
        harness=_harness_status(report["workflow_status"], report["open_dq_gate_exit"]),
    )


def _resume(directory: Path, name: str, status: str, answer: str, scenario_id: int, title: str) -> dict:
    item = _item("DQ-RESUME-001", "missing_catalog", True, "open", "Where is SOW.json?")
    register = fixtures._write_register(directory, [item], name=f"{name}-open.json")
    csv_path = fixtures._passing_csv(directory)
    blocked_code, blocked_report, _stderr = _run_validator(csv_path, register, directory / f"{name}-blocked.json")
    resolved = _item(
        "DQ-RESUME-001",
        "missing_catalog",
        True,
        status,
        "Where is SOW.json?",
        answer=answer,
        resolved_at="2026-10-26T18:40:00+05:30",
    )
    resolved_path = fixtures._write_register(directory, [resolved], name=f"{name}-resolved.json")
    code, report, stderr = _run_validator(csv_path, resolved_path, directory / f"{name}-done.json")
    banner = "✅" in _audit("generate-user-stories-from-transcript", report, "generate-test-cases-from-user-stories")
    passed = (
        blocked_code == 2
        and blocked_report["workflow_status"] == "BLOCKED"
        and code == 0
        and report["workflow_status"] == "COMPLETE"
        and report["status"] == "PASS"
        and banner
        and _harness_status(report["workflow_status"], report["open_dq_gate_exit"]) == "Done"
        and "COMPLETE" in stderr
    )
    return _scenario_record(
        id=scenario_id,
        name=title,
        command="/generate-user-stories-from-transcript",
        result="PASS" if passed else "FAIL",
        inputs={"operator_message": answer, "named_id": "DQ-RESUME-001"},
        steps=[
            "open blocking row blocks the shape-PASS validator",
            f"operator sets status to {status} with a non-empty answer and resolved_at",
            "validator and gate run again",
        ],
        open_dq_before=json.loads(register.read_text(encoding="utf-8"))["items"],
        open_dq_after=json.loads(resolved_path.read_text(encoding="utf-8"))["items"],
        gate_exit_before=blocked_report["open_dq_gate_exit"],
        gate_exit=report["open_dq_gate_exit"],
        validator_exit_before=blocked_code,
        validator_exit=code,
        workflow_status_before=blocked_report["workflow_status"],
        workflow_status=report["workflow_status"],
        audit=_audit("generate-user-stories-from-transcript", report, "generate-test-cases-from-user-stories"),
        harness_before=_harness_status(blocked_report["workflow_status"], blocked_report["open_dq_gate_exit"]),
        harness=_harness_status(report["workflow_status"], report["open_dq_gate_exit"]),
        recorded_status=resolved["status"],
    )


def scenario_non_blocking(directory: Path) -> dict:
    register = fixtures._write_register(
        directory,
        [_item("DQ-OPT-001", "missing_exception_evidence", False, "open", "No exception evidence was cited for this group.")],
        name="optional-open-dq.json",
    )
    code, report, stderr = _run_validator(
        fixtures._passing_csv(directory),
        register,
        directory / "optional-report.json",
    )
    passed = (
        code == 0
        and report["workflow_status"] == "COMPLETE"
        and report["status"] == "PASS"
        and "DQ-OPT-001" in report.get("open_non_blocking_ids", [])
        and "DQ-OPT-001" in stderr
        and _harness_status(report["workflow_status"], report["open_dq_gate_exit"]) == "Done"
    )
    return _scenario_record(
        id=6,
        name="Non-blocking DQ",
        command="/generate-test-cases-from-user-stories",
        result="PASS" if passed else "FAIL",
        inputs={"condition": "missing_exception_evidence", "blocking": False},
        steps=["shape-PASS CSV", "open non-blocking register row", "validator and formatter"],
        open_dq=json.loads(register.read_text(encoding="utf-8"))["items"],
        gate_exit=report["open_dq_gate_exit"],
        validator_exit=code,
        workflow_status=report["workflow_status"],
        open_non_blocking_ids=report.get("open_non_blocking_ids"),
        audit=_audit("generate-test-cases-from-user-stories", report, "expand-test-coverage"),
        harness=_harness_status(report["workflow_status"], report["open_dq_gate_exit"]),
    )


def scenario_validator_enforcement(directory: Path) -> dict:
    register = fixtures._write_register(
        directory,
        [_item("DQ-GATE-001", "missing_required_input", True, "open", "transcript_path was not provided.")],
        name="gate-open-dq.json",
    )
    code, report, stderr = _run_validator(
        fixtures._passing_csv(directory),
        register,
        directory / "gate-report.json",
    )
    passed = (
        report["status"] == "PASS"
        and report["open_dq_gate_exit"] == 2
        and report["workflow_status"] == "BLOCKED"
        and code == 2
        and "COMPLETE" != report["workflow_status"]
        and not stderr.strip().startswith("COMPLETE")
    )
    return _scenario_record(
        id=7,
        name="Validator enforcement",
        command="/generate-user-stories-from-transcript",
        result="PASS" if passed else "FAIL",
        inputs={"shape": "PASS", "blocking_open": True},
        steps=["shape-PASS CSV", "open blocking register", "validator exit and stderr"],
        open_dq=json.loads(register.read_text(encoding="utf-8"))["items"],
        gate_exit=report["open_dq_gate_exit"],
        validator_exit=code,
        shape_status=report["status"],
        workflow_status=report["workflow_status"],
        audit=_audit("generate-user-stories-from-transcript", report, "generate-test-cases-from-user-stories"),
        harness=_harness_status(report["workflow_status"], report["open_dq_gate_exit"]),
        stderr_head=stderr.splitlines()[:8],
    )


def scenario_audit_visibility(blocked: dict) -> dict:
    audit = blocked["audit"]
    required = [
        "DQ-SOW-001",
        "Where is SOW.json?",
        "blocking_row_count: 1",
        "Action Required:",
        "Answer or waive the listed DQs.",
        "gate_reason: open_blocking",
        "workflow_status: BLOCKED",
    ]
    passed = all(part in audit for part in required) and "completion banner withheld" in audit
    return _scenario_record(
        id=8,
        name="Audit visibility",
        command=blocked["command"],
        result="PASS" if passed else "FAIL",
        inputs={"source_scenario": 1},
        steps=["format the scenario 1 validation report with the Phase 6 formatter and rule 10 banner rule"],
        open_dq=blocked["open_dq"],
        gate_exit=blocked["gate_exit"],
        validator_exit=blocked["validator_exit"],
        workflow_status=blocked["workflow_status"],
        audit=audit,
        harness=blocked["harness"],
        visible_without_register=passed,
    )


def scenario_harness(blocked: dict, completed: dict) -> dict:
    updater = _read(ROOT / ".cursor" / "subagents" / "harness-updater.md")
    progress = _read(ROOT / "docs" / "harness" / "progress.md")
    passed = (
        blocked["harness"] == "Blocked"
        and completed["harness"] == "Done"
        and "mark **Done** only when `workflow_status` is `COMPLETE`" in updater
        and "set the phase-changing row to **Blocked**" in updater
        and "Must NOT: move a phase to Done while a blocking row is open" in updater
    )
    return _scenario_record(
        id=9,
        name="Harness visibility",
        command="/generate-user-stories-from-transcript",
        result="PASS" if passed else "FAIL",
        inputs={"blocked_workflow": blocked["workflow_status"], "complete_workflow": completed["workflow_status"]},
        steps=[
            "map workflow_status through the harness-updater rule",
            "read harness-updater.md",
            "do not rewrite docs/harness/progress.md",
        ],
        gate_exit_blocked=blocked["gate_exit"],
        gate_exit_complete=completed["gate_exit"],
        validator_exit_blocked=blocked["validator_exit"],
        validator_exit_complete=completed["validator_exit"],
        workflow_status_blocked=blocked["workflow_status"],
        workflow_status_complete=completed["workflow_status"],
        harness_blocked=blocked["harness"],
        harness_complete=completed["harness"],
        live_progress_left_unchanged=True,
        live_progress_still_contains_historical_done="**Done**" in progress,
        updater_forbids_done_while_blocked="Must NOT: move a phase to Done while a blocking row is open" in updater,
    )


def scenario_ambiguous_grouping(directory: Path) -> dict:
    from openpyxl import Workbook

    workbook = directory / "ungrouped.xlsx"
    wb = Workbook()
    ws = wb.active
    headers = ["ID", "Work Item Type", "Title 3", "Description", "Acceptance Criteria", "Area Path"]
    for index, header in enumerate(headers, start=1):
        ws.cell(1, index, header)
    ws.cell(2, 1, "10001")
    ws.cell(2, 2, "User Story")
    ws.cell(2, 3, None)
    ws.cell(2, 4, "As a user, I need to capture the record, so that work can start.")
    ws.cell(2, 5, "The record is saved.")
    wb.save(workbook)
    extracted = _extract.extract_stories(
        workbook,
        _extract.load_rulebook(_extract.DEFAULT_SOURCE_RULEBOOK),
        _extract.load_rulebook(_extract.DEFAULT_RULEBOOK),
    )
    story = extracted["stories"][0]
    row = story["open_dq"]
    register = fixtures._write_register(directory, [row], name="grouping-open-dq.json")
    code, report, _stderr = _run_validator(
        fixtures._passing_csv(directory),
        register,
        directory / "grouping-report.json",
    )
    passed = (
        story["title"] == ""
        and story["grouping_key"] == ""
        and row["condition"] == "ambiguous_grouping"
        and row["blocking"] is True
        and "Which user story" in str(row.get("question") or "")
        and code == 2
        and report["workflow_status"] == "BLOCKED"
        and "Microsoft Dynamics" not in json.dumps(extracted)
    )
    return _scenario_record(
        id="D3",
        name="Ambiguous grouping",
        command="/generate-test-cases-from-user-stories",
        result="PASS" if passed else "FAIL",
        inputs={"story_title": ""},
        steps=["extract-stories with a blank user story title", "validator on the created row"],
        open_dq=[row],
        grouping_key=story["grouping_key"],
        story_title=story["title"],
        gate_exit=report["open_dq_gate_exit"],
        validator_exit=code,
        workflow_status=report["workflow_status"],
        audit=_audit("generate-test-cases-from-user-stories", report, "expand-test-coverage"),
        harness=_harness_status(report["workflow_status"], report["open_dq_gate_exit"]),
    )


def scenario_register_required(directory: Path) -> dict:
    import open_dq_register

    fixture = fixtures.INTAKE / "2099-01-01-open-dq.json"
    fixtures.INTAKE.mkdir(parents=True, exist_ok=True)
    historical_ok = False
    enforced = False
    try:
        item = open_dq_register.blocking_item(
            item_id="DQ-PHASE7-D4-001",
            command="/generate-user-stories-from-transcript",
            condition="missing_catalog",
            question="Where is SOW.json?",
            scope="catalog:SOW.json",
            source_path="artifacts/work-items/SOW.json",
            source_locator="SOW.json",
            raised_by="test-clarification-protocol-phase7",
        )
        open_dq_register.write_register(fixture, item["command"], [item])
        csv_path = fixtures._passing_csv(directory)
        enforced_report = directory / "d4-enforced.json"
        enforced_proc = subprocess.run(
            [
                sys.executable,
                str(fixtures.CSV_VALIDATOR),
                "--csv",
                str(csv_path),
                "--report",
                str(enforced_report),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            cwd=str(ROOT),
        )
        enforced_body = json.loads(enforced_report.read_text(encoding="utf-8"))
        historical_report = directory / "d4-historical.json"
        historical_proc = subprocess.run(
            [
                sys.executable,
                str(fixtures.CSV_VALIDATOR),
                "--csv",
                str(csv_path),
                "--report",
                str(historical_report),
                "--no-require-register",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            cwd=str(ROOT),
        )
        historical_body = json.loads(historical_report.read_text(encoding="utf-8"))
        enforced = (
            enforced_proc.returncode == 2
            and enforced_body["gate_executed"] is True
            and enforced_body["workflow_status"] == "BLOCKED"
            and "DQ-PHASE7-D4-001" in enforced_body["open_blocking_ids"]
        )
        historical_ok = (
            historical_proc.returncode == 0
            and historical_body["gate_executed"] is False
            and historical_body["open_dq_gate"] == "SKIP"
            and historical_body["workflow_status"] == "COMPLETE"
        )
    finally:
        fixture.unlink(missing_ok=True)
    passed = enforced and historical_ok and not fixture.exists()
    return _scenario_record(
        id="D4",
        name="Register created before validation",
        command="/generate-user-stories-from-transcript",
        result="PASS" if passed else "FAIL",
        inputs={"register": str(fixture), "historical_flag": "--no-require-register"},
        steps=[
            "write a blocking register where validators discover *-open-dq.json under artifacts/intake/user_stories, artifacts/intake/test_cases, artifacts/intake/execution_results, and the artifacts/intake root",
            "run the validator with no --register flag",
            "run the same CSV with --no-require-register",
        ],
        gate_executed=enforced,
        workflow_status="BLOCKED" if enforced else "not blocked",
        historical_skip=historical_ok,
        harness="Blocked" if enforced else "not blocked",
        validator_exit=2 if enforced else None,
    )


def scenario_happy_path(directory: Path) -> dict:
    register = fixtures._write_register(directory, [], name="clear-open-dq.json")
    code, report, stderr = _run_validator(
        fixtures._passing_csv(directory),
        register,
        directory / "clear-report.json",
    )
    audit = _audit("generate-user-stories-from-transcript", report, "generate-test-cases-from-user-stories")
    passed = (
        report["status"] == "PASS"
        and report["open_dq_gate"] == "PASS"
        and report["open_dq_gate_exit"] == 0
        and code == 0
        and report["workflow_status"] == "COMPLETE"
        and "workflow_status: COMPLETE" in audit
        and "✅ /generate-user-stories-from-transcript complete." in audit
        and _harness_status(report["workflow_status"], report["open_dq_gate_exit"]) == "Done"
        and stderr.strip().startswith("COMPLETE")
    )
    return _scenario_record(
        id=10,
        name="Happy path",
        command="/generate-user-stories-from-transcript",
        result="PASS" if passed else "FAIL",
        inputs={"register_items": 0, "shape": "PASS"},
        steps=["empty Open DQ register", "shape-PASS CSV", "gate", "audit banner", "harness Done"],
        open_dq=[],
        gate_exit=report["open_dq_gate_exit"],
        gate_result=report["open_dq_gate"],
        validator_exit=code,
        shape_status=report["status"],
        workflow_status=report["workflow_status"],
        audit=audit,
        harness=_harness_status(report["workflow_status"], report["open_dq_gate_exit"]),
    )


def main() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        scenarios = [
            scenario_missing_sow(directory),
            scenario_missing_application(directory),
            scenario_ambiguous_parent(directory),
            _resume(directory, "answered", "answered", "Operator supplied artifacts/work-items/SOW.json.", 4, "Blocking DQ answered"),
            _resume(directory, "waived", "waived", "Operator waived Feature hierarchy for this run.", 5, "Blocking DQ waived"),
            scenario_non_blocking(directory),
            scenario_validator_enforcement(directory),
        ]
        scenarios.append(scenario_audit_visibility(scenarios[0]))
        scenarios.append(scenario_harness(scenarios[0], scenarios[3]))
        scenarios.append(scenario_happy_path(directory))
        scenarios.append(scenario_ambiguous_grouping(directory))
        scenarios.append(scenario_register_required(directory))
    payload = {
        "date": "2026-10-26",
        "scenarios": scenarios,
        "failed": [item["id"] for item in scenarios if item["result"] != "PASS"],
    }
    EVIDENCE_PATH.parent.mkdir(parents=True, exist_ok=True)
    EVIDENCE_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    for item in scenarios:
        print(f"{item['result']} scenario {item['id']} {item['name']}")
    print(f"evidence {EVIDENCE_PATH}")
    print(f"failed {payload['failed']}")
    return 0 if not payload["failed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
