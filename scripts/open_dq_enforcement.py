#!/usr/bin/env python3
"""Run scripts/open-dq-gate.py and fold its exit code into a validator report.

Validators call attach_open_dq_gate after shape checks. This module does not
classify conditions. It executes the gate and maps the process result:

    shape PASS and gate exit 0  -> workflow_status COMPLETE, validator exit 0
    gate exit 2                  -> workflow_status BLOCKED, validator exit 2
    any other gate failure       -> workflow_status BLOCKED, validator exit 2
    shape FAIL and gate exit 0   -> workflow_status FAIL, validator exit 1

When --register is omitted, every *-open-dq.json file under
artifacts/intake/user_stories, artifacts/intake/test_cases,
artifacts/intake/execution_results, and the artifacts/intake root is
checked. Discovery does not recurse into .pipeline. A missing folder or no
matching file skips the gate so historical
re-validation without a register still follows the shape result.
--no-require-register also skips that discovery. An explicit --register is
the only file checked.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
GATE = ROOT / "scripts" / "open-dq-gate.py"
INTAKE = ROOT / "artifacts" / "intake"


def add_register_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--register",
        default=None,
        help=(
            "Open DQ register JSON. When omitted, every *-open-dq.json file "
            "under artifacts/intake/user_stories, artifacts/intake/test_cases, "
            "artifacts/intake/execution_results, and the artifacts/intake root "
            "is checked."
        ),
    )
    parser.add_argument(
        "--no-require-register",
        action="store_true",
        help=(
            "Historical re-validation. Do not discover a register, and do not "
            "fail when an explicit --register path is missing."
        ),
    )


def register_paths(explicit: str | None, *, no_require_register: bool) -> list[Path] | None:
    """Return paths to execute, or None when the gate is not required."""
    if explicit:
        return [Path(explicit)]
    if no_require_register:
        return None
    folders = (
        INTAKE / "user_stories",
        INTAKE / "test_cases",
        INTAKE / "execution_results",
        INTAKE,
    )
    found = sorted(
        {
            path
            for folder in folders
            if folder.is_dir()
            for path in folder.glob("*-open-dq.json")
            if path.is_file()
        }
    )
    return found or None


def _blocked_payload(
    *,
    exit_code: int,
    diagnostic: str,
    reason: str,
    ids: list[str] | None = None,
    questions: list[str] | None = None,
    registers: list[str] | None = None,
) -> dict[str, Any]:
    blocking_ids = list(ids or [])
    return {
        "gate_executed": True,
        "open_dq_gate": "FAIL",
        "open_dq_gate_exit": exit_code,
        "blocking_row_count": len(blocking_ids),
        "open_blocking_ids": blocking_ids,
        "open_blocking_questions": list(questions or []),
        "gate_diagnostic": diagnostic or None,
        "gate_reason": reason,
        "registers": list(registers or []),
    }


def _execute_one(register: Path, *, require_register: bool) -> dict[str, Any]:
    command = [
        sys.executable,
        str(GATE),
        "--register",
        str(register),
        "--json",
        "--require-register" if require_register else "--no-require-register",
    ]
    try:
        proc = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=60,
            cwd=str(ROOT),
        )
    except Exception as exc:  # noqa: BLE001 — unexpected gate failure must block
        return _blocked_payload(
            exit_code=2,
            diagnostic=f"gate execution failed: {exc}",
            reason="gate_error",
            registers=[str(register)],
        )

    payload: dict[str, Any] = {}
    stdout = (proc.stdout or "").strip()
    stderr = (proc.stderr or "").strip()
    if stdout:
        try:
            parsed = json.loads(stdout)
        except json.JSONDecodeError as exc:
            return _blocked_payload(
                exit_code=2,
                diagnostic=f"gate JSON unreadable ({exc}): {stdout[:500]}",
                reason="gate_error",
                registers=[str(register)],
            )
        if isinstance(parsed, dict):
            payload = parsed

    ids = payload.get("open_blocking_ids") or []
    if not isinstance(ids, list):
        ids = []
    questions = payload.get("questions") or []
    if not isinstance(questions, list):
        questions = []
    ids = [str(item) for item in ids]
    questions = [str(item) for item in questions]
    non_blocking = payload.get("open_non_blocking_ids") or []
    if not isinstance(non_blocking, list):
        non_blocking = []
    non_blocking = [str(item) for item in non_blocking]

    if proc.returncode == 0 and payload.get("open_dq_gate") == "PASS":
        return {
            "gate_executed": True,
            "open_dq_gate": "PASS",
            "open_dq_gate_exit": 0,
            "blocking_row_count": 0,
            "open_blocking_ids": [],
            "open_blocking_questions": [],
            "open_non_blocking_ids": non_blocking,
            "gate_diagnostic": None,
            "gate_reason": payload.get("reason"),
            "registers": [str(register)],
        }

    if proc.returncode == 0 and not payload:
        diagnostic = "gate exit 0 produced no JSON"
        recorded_exit = 2
    elif proc.returncode not in (0, 2):
        diagnostic = stderr or stdout or f"gate exit {proc.returncode}"
        recorded_exit = proc.returncode
    elif proc.returncode == 0 and payload.get("open_dq_gate") != "PASS":
        diagnostic = "gate exit 0 disagreed with open_dq_gate FAIL"
        recorded_exit = 2
    else:
        diagnostic = None
        recorded_exit = proc.returncode if proc.returncode != 0 else 2

    return _blocked_payload(
        exit_code=recorded_exit,
        diagnostic=diagnostic or "",
        reason=str(payload.get("reason") or "gate_error"),
        ids=ids,
        questions=questions,
        registers=[str(register)],
    )


def execute_open_dq_gate(paths: list[Path] | None, *, require_register: bool) -> dict[str, Any]:
    if paths is None:
        return {
            "gate_executed": False,
            "open_dq_gate": "SKIP",
            "open_dq_gate_exit": 0,
            "blocking_row_count": 0,
            "open_blocking_ids": [],
            "open_blocking_questions": [],
            "open_non_blocking_ids": [],
            "gate_diagnostic": None,
            "gate_reason": "register_not_supplied",
            "registers": [],
        }

    merged_ids: list[str] = []
    merged_questions: list[str] = []
    merged_non_blocking: list[str] = []
    diagnostics: list[str] = []
    reasons: list[str] = []
    registers: list[str] = []
    failed = False
    exits: list[int] = []
    for path in paths:
        one = _execute_one(path, require_register=require_register)
        registers.extend(one["registers"])
        for item_id in one.get("open_non_blocking_ids") or []:
            if item_id not in merged_non_blocking:
                merged_non_blocking.append(item_id)
        if one.get("gate_reason"):
            reasons.append(str(one["gate_reason"]))
        if one["open_dq_gate"] != "PASS" or one["open_dq_gate_exit"] != 0:
            failed = True
            exits.append(int(one["open_dq_gate_exit"]))
            merged_ids.extend(one["open_blocking_ids"])
            merged_questions.extend(one["open_blocking_questions"])
            if one.get("gate_diagnostic"):
                diagnostics.append(str(one["gate_diagnostic"]))
    if failed:
        deduped: list[str] = []
        for item_id in merged_ids:
            if item_id not in deduped:
                deduped.append(item_id)
        if 2 in exits:
            raw_exit = 2
        else:
            raw_exit = next(code for code in exits if code != 0)
        return _blocked_payload(
            exit_code=raw_exit,
            diagnostic="; ".join(diagnostics),
            reason=reasons[0] if len(reasons) == 1 else "multiple_registers",
            ids=deduped,
            questions=merged_questions,
            registers=registers,
        )
    return {
        "gate_executed": True,
        "open_dq_gate": "PASS",
        "open_dq_gate_exit": 0,
        "blocking_row_count": 0,
        "open_blocking_ids": [],
        "open_blocking_questions": [],
        "open_non_blocking_ids": merged_non_blocking,
        "gate_diagnostic": None,
        "gate_reason": reasons[0] if len(set(reasons)) == 1 else "clear",
        "registers": registers,
    }


def workflow_status(shape_status: str, gate: dict[str, Any]) -> tuple[str, int]:
    """Return (workflow_status, validator exit code). Gate failure wins."""
    blocked = gate.get("open_dq_gate") == "FAIL" or gate.get("open_dq_gate_exit") not in (0, None)
    if blocked:
        return "BLOCKED", 2
    if shape_status not in ("PASS", "PASS_WITH_WARNINGS"):
        return "FAIL", 1
    return "COMPLETE", 0


def attach_open_dq_gate(
    report: dict[str, Any],
    *,
    register: str | None,
    no_require_register: bool,
) -> int:
    """Merge gate evidence into report and return the validator exit code."""
    paths = register_paths(register, no_require_register=no_require_register)
    gate = execute_open_dq_gate(paths, require_register=not no_require_register)
    report.update(gate)
    status, code = workflow_status(str(report.get("status") or "FAIL"), gate)
    report["workflow_status"] = status
    if status == "BLOCKED":
        findings = report.get("findings")
        if isinstance(findings, list):
            for question in gate.get("open_blocking_questions") or []:
                line = f"Open DQ blocking: {question}"
                if line not in findings:
                    findings.append(line)
            diagnostic = gate.get("gate_diagnostic")
            if diagnostic:
                line = f"Open DQ gate diagnostic: {diagnostic}"
                if line not in findings:
                    findings.append(line)
            if "finding_count" in report:
                report["finding_count"] = len(findings)
    return code


def write_blocked(report: dict[str, Any]) -> None:
    """Print the BLOCKED audit block. Does not change the exit decision."""
    from workflow_status_report import emit_workflow_status

    emit_workflow_status(report)
