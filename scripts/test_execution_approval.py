#!/usr/bin/env python3
"""Human approval before uploading Playwright execution results to Azure DevOps.

One decision covers the run. The upload is allowed only when
DQ-TC-EXEC-APPROVAL-001 is answered Approve or waived. The agent that opens
the row cannot answer or waive it.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path

APPROVAL_ID = "DQ-TC-EXEC-APPROVAL-001"
COMMAND = "/execute-test-steps-playwright"
CONDITION = "human_execution_upload"


def _now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def _load_items(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    payload = json.loads(path.read_text(encoding="utf-8"))
    items = payload.get("items") if isinstance(payload, dict) else None
    if not isinstance(items, list):
        return []
    return [item for item in items if isinstance(item, dict)]


def _save(path: Path, items: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    document = {
        "schema_version": "1.0",
        "command": COMMAND,
        "run_date": date.today().isoformat(),
        "register_path": str(path),
        "items": items,
    }
    path.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")


def approval_row(items: list[dict]) -> dict | None:
    for item in items:
        if str(item.get("id") or "") == APPROVAL_ID:
            return item
    return None


def decision_of(item: dict | None) -> str:
    if item is None:
        return "missing"
    status = str(item.get("status") or "")
    answer = str(item.get("answer") or "").strip().lower()
    if status == "waived":
        return "waived"
    if status == "answered" and answer == "approve":
        return "approved"
    if answer == "reject":
        return "rejected"
    if answer in {"review first", "review-first"}:
        return "review_first"
    return "pending"


def allows_upload(register_path: Path) -> tuple[bool, str]:
    item = approval_row(_load_items(register_path))
    decision = decision_of(item)
    if decision in {"approved", "waived"}:
        return True, decision
    if item is None:
        return False, "Human approval is missing. ADO execution upload is blocked."
    return False, str(item.get("question") or "Human approval is pending. ADO execution upload is blocked.")


def question_for(case_ids: list[str], story_labels: dict[str, str] | None = None) -> str:
    labels = {key: value for key, value in (story_labels or {}).items() if value}
    if not labels:
        names = ", ".join(case_ids) if case_ids else "(none)"
        body = f"Test cases: {names}"
    else:
        lines = []
        for case_id in case_ids:
            story = labels.get(case_id, "")
            lines.append(f"{case_id}: User Story {story}" if story else case_id)
        body = "\n".join(lines) if lines else "Test cases: (none)"
    return (
        "Approve upload of Playwright execution results to Azure DevOps?\n"
        f"{body}\n"
        "\n"
        "- Approve\n"
        "- Reject\n"
        "- Review First"
    )


def story_labels_from_workbook(xlsx: Path) -> dict[str, str]:
    """Business Process is the user story title on the register."""
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "push_test_cases_to_ado",
        Path(__file__).resolve().parent / "push-test-cases-to-ado.py",
    )
    assert spec and spec.loader
    push = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(push)
    labels: dict[str, str] = {}
    for row in push.load_register_rows(xlsx):
        case_id = str(row.get("Test Case ID") or "").strip()
        story = str(row.get("Business Process") or "").strip()
        if case_id and story and case_id not in labels:
            labels[case_id] = story
    return labels


def _without(items: list[dict]) -> list[dict]:
    return [item for item in items if str(item.get("id") or "") != APPROVAL_ID]


def ensure_open(
    register_path: Path,
    case_ids: list[str],
    story_labels: dict[str, str] | None = None,
) -> dict:
    items = _load_items(register_path)
    current = approval_row(items)
    if current is not None and decision_of(current) in {"approved", "waived"}:
        return current
    row = {
        "id": APPROVAL_ID,
        "command": COMMAND,
        "condition": CONDITION,
        "blocking": True,
        "owner": "Operator",
        "status": "open",
        "question": question_for(case_ids, story_labels),
        "answer": None if current is None else current.get("answer"),
        "created_at": (current or {}).get("created_at") or _now(),
        "resolved_at": None,
        "scope": "playwright execution upload",
        "source_path": "",
        "source_locator": "execution approval",
        "raised_by": "orchestrator-agent",
    }
    if current is not None and decision_of(current) in {"rejected", "review_first"}:
        row["answer"] = current.get("answer")
        row["status"] = "open"
        row["resolved_at"] = None
    _save(register_path, _without(items) + [row])
    return row


def record(register_path: Path, choice: str) -> dict:
    items = _load_items(register_path)
    current = approval_row(items)
    if current is None:
        raise SystemExit(f"FAIL: {APPROVAL_ID} is not on {register_path}")
    normalized = choice.strip().lower()
    updated = dict(current)
    if normalized == "approve":
        updated["status"] = "answered"
        updated["answer"] = "Approve"
        updated["resolved_at"] = _now()
    elif normalized == "waive":
        updated["status"] = "waived"
        updated["answer"] = "waived"
        updated["resolved_at"] = _now()
    elif normalized == "reject":
        updated["status"] = "open"
        updated["answer"] = "Reject"
        updated["resolved_at"] = None
    elif normalized in {"review first", "review-first"}:
        updated["status"] = "open"
        updated["answer"] = "Review First"
        updated["resolved_at"] = None
    else:
        raise SystemExit("FAIL: record Approve, Reject, Review First, or waive")
    _save(register_path, _without(items) + [updated])
    return updated


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--register", type=Path, required=True)
    parser.add_argument("--case-id", action="append", default=[])
    parser.add_argument("--xlsx", type=Path, default=None, help="Workbook whose Business Process column is the user story title")
    parser.add_argument("--record", default="", help="Approve, Reject, Review First, or waive")
    args = parser.parse_args(argv)
    case_ids = [item.strip() for item in args.case_id if item.strip()]
    labels = story_labels_from_workbook(args.xlsx) if args.xlsx else None
    if args.record:
        if approval_row(_load_items(args.register)) is None:
            ensure_open(args.register, case_ids, labels)
        record(args.register, args.record)
    else:
        ensure_open(args.register, case_ids, labels)
    allowed, message = allows_upload(args.register)
    if allowed:
        print(message)
        return 0
    item = approval_row(_load_items(args.register))
    print(str((item or {}).get("question") or message))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
