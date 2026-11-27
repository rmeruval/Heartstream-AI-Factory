#!/usr/bin/env python3
"""Format a completion report from a validation result.

This module does not decide COMPLETE, BLOCKED, or FAIL. It prints the
workflow_status already stored on the report. A shape status of PASS is not
treated as COMPLETE.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ACTION_REQUIRED = "Answer or waive the listed DQs."


def _ids(report: dict[str, Any]) -> list[str]:
    raw = report.get("open_blocking_ids") or []
    if not isinstance(raw, list):
        return []
    return [str(item) for item in raw]


def _questions(report: dict[str, Any]) -> list[str]:
    raw = report.get("open_blocking_questions") or []
    if not isinstance(raw, list):
        return []
    return [str(item) for item in raw]


def _workflow_status(report: dict[str, Any]) -> str:
    value = report.get("workflow_status")
    if value in ("COMPLETE", "BLOCKED", "FAIL"):
        return str(value)
    return ""


def format_open_questions(report: dict[str, Any]) -> list[str]:
    ids = _ids(report)
    questions = _questions(report)
    lines: list[str] = []
    count = max(len(ids), len(questions))
    if count == 0:
        lines.append("- (none recorded)")
        return lines
    for index in range(count):
        item_id = ids[index] if index < len(ids) else ""
        question = questions[index] if index < len(questions) else ""
        if item_id and question:
            lines.append(f"- {item_id} {question}")
        elif item_id:
            lines.append(f"- {item_id}")
        else:
            lines.append(f"- {question}")
    return lines


def format_workflow_status(report: dict[str, Any]) -> str:
    """Human block plus the fields an audit copies. Does not infer status."""
    status = _workflow_status(report)
    if status == "BLOCKED":
        ids = _ids(report)
        count = report.get("blocking_row_count")
        if not isinstance(count, int):
            count = len(ids)
        reason = report.get("gate_reason") or ""
        lines = [
            "BLOCKED",
            "",
            "Open Questions:",
            *format_open_questions(report),
            "",
            "Action Required:",
            ACTION_REQUIRED,
            "",
            "workflow_status: BLOCKED",
            f"blocking_row_count: {count}",
            "open_blocking_ids: " + (", ".join(ids) if ids else "(none)"),
            "open_blocking_questions: " + (" | ".join(_questions(report)) if _questions(report) else "(none)"),
            f"gate_reason: {reason}",
        ]
        diagnostic = report.get("gate_diagnostic")
        if diagnostic:
            lines.append(f"gate_diagnostic: {diagnostic}")
        return "\n".join(lines)

    if status == "FAIL":
        lines = [
            "FAIL",
            "",
            "workflow_status: FAIL",
            "Action Required:",
            "Fix the shape findings. Do not treat a later gate pass as this run's completion.",
        ]
        findings = report.get("findings")
        if isinstance(findings, list) and findings:
            lines.append("")
            lines.append("Findings:")
            lines.extend(f"- {item}" for item in findings)
        return "\n".join(lines)

    if status == "COMPLETE":
        lines = [
            "COMPLETE",
            "",
            "workflow_status: COMPLETE",
            "blocking_row_count: 0",
            "open_blocking_ids: (none)",
            f"gate_reason: {report.get('gate_reason') or 'clear'}",
        ]
        non_blocking = report.get("open_non_blocking_ids") or []
        if isinstance(non_blocking, list) and non_blocking:
            lines.append("")
            lines.append("Open non-blocking:")
            lines.extend(f"- {item}" for item in non_blocking)
        return "\n".join(lines)

    return "\n".join(
        [
            "workflow_status: (not recorded)",
            "Action Required:",
            "Copy workflow_status from the validation report. Do not infer it from shape PASS or FAIL.",
        ]
    )


def register_open_items(register: dict[str, Any]) -> str:
    """Render register rows as stored. Does not decide whether a row is resolved."""
    items = register.get("items")
    if not isinstance(items, list) or not items:
        return "| ID | Condition | Blocking | Status | Question or answer |\n|----|-----------|----------|--------|--------------------|\n| | | | | |"
    lines = [
        "| ID | Condition | Blocking | Status | Question or answer |",
        "|----|-----------|----------|--------|--------------------|",
    ]
    for item in items:
        if not isinstance(item, dict):
            continue
        shown = item.get("answer") if item.get("status") in ("answered", "waived") else item.get("question")
        lines.append(
            "| {id} | {condition} | {blocking} | {status} | {shown} |".format(
                id=item.get("id") or "",
                condition=item.get("condition") or "",
                blocking=item.get("blocking"),
                status=item.get("status") or "",
                shown=str(shown or "").replace("|", "/"),
            )
        )
    return "\n".join(lines)


def emit_workflow_status(report: dict[str, Any], stream: Any | None = None) -> None:
    print(format_workflow_status(report), file=stream or sys.stderr)


def main(argv: list[str] | None = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(description="Print the workflow status block for a validation report.")
    parser.add_argument("--report", required=True, help="Validation report JSON that already contains workflow_status.")
    parser.add_argument("--register", help="Optional Open DQ register JSON. Printed as an Open Items table.")
    args = parser.parse_args(argv)
    report_path = Path(args.report)
    report = json.loads(report_path.read_text(encoding="utf-8"))
    if not isinstance(report, dict):
        print("workflow_status: (not recorded)", file=sys.stderr)
        return 1
    print(format_workflow_status(report))
    if args.register:
        payload = json.loads(Path(args.register).read_text(encoding="utf-8"))
        if isinstance(payload, dict):
            print()
            print(register_open_items(payload))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
