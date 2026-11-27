#!/usr/bin/env python3
"""Package-level human approval before an Azure DevOps push.

One decision covers the workbook. Review context is the consolidated Reviewer
Guidance Summary (not per-story guidance). ADO push is allowed only when this
row is answered Approve or waived.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from ado_user_story_csv_layout import (  # noqa: E402
    consolidate_reviewer_guidance,
    derive_reviewer_guidance,
)
from open_dq_register import write_register  # noqa: E402
from open_questions import (  # noqa: E402
    load_register,
    load_stories,
    render_questions,
    undisplayed,
)
from reviewer_guidance_summary import (  # noqa: E402
    assessments_from_csv,
    assessments_from_rows_json,
    build_summary,
)

APPROVAL_ID = "DQ-US-APPROVAL-001"
COMMAND = "/generate-user-stories-from-transcript"
CONDITION = "human_package_approval"


def rows_json_for_working_csv(csv_path: Path) -> Path | None:
    """Find the rows JSON for a working CSV.

    The current package keeps both files in the same folder. Older runs kept
    the CSV under .pipeline and the rows JSON on the intake root.
    """
    name = csv_path.stem.replace("-user-stories-working", "-user-story-rows") + ".json"
    candidates = (
        csv_path.parent / name,
        csv_path.parent.parent / name,
        csv_path.parent.parent / "intake" / name,
    )
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return None


def summarize_csv(path: Path, assessments: list[dict]) -> dict[str, object]:
    counts = {"High": 0, "Medium": 0, "Low": 0}
    stories = 0
    review_required = 0
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if str(row.get("Work Item Type") or "").strip() != "User Story":
                continue
            stories += 1
    for assessment in assessments:
        guidance = derive_reviewer_guidance(assessment)
        priority = str(guidance["review_priority"])
        if priority in counts:
            counts[priority] += 1
        if guidance["approval_recommendation"] == "Review Required Before Approval":
            review_required += 1
    package = consolidate_reviewer_guidance(assessments)
    return {
        "stories": stories,
        "priorities": counts,
        "review_required": review_required,
        "package_priority": package["review_priority"],
        "package_recommendation": package["approval_recommendation"],
    }


def question_for(summary: dict[str, object], review_context: str, questions_md: str = "") -> str:
    priorities = summary["priorities"]
    assert isinstance(priorities, dict)
    questions_block = (
        f"Open questions and their answers in this run:\n\n{questions_md.rstrip()}\n\n" if questions_md else ""
    )
    return (
        f"{review_context.rstrip()}\n\n"
        f"{questions_block}"
        "Human Review Required\n\n"
        f"Stories Generated: {summary['stories']}\n\n"
        f"High Priority (per story): {priorities.get('High', 0)}\n"
        f"Medium Priority (per story): {priorities.get('Medium', 0)}\n"
        f"Low Priority (per story): {priorities.get('Low', 0)}\n\n"
        f"Package Review Priority: {summary.get('package_priority')}\n"
        f"Package Approval Recommendation: {summary.get('package_recommendation')}\n\n"
        f"Stories Requiring Review: {summary['review_required']}\n\n"
        "Approve story package for ADO push?\n"
        "- Approve\n"
        "- Reject\n"
        "- Review First"
    )


def _load_items(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    payload = json.loads(path.read_text(encoding="utf-8"))
    items = payload.get("items") if isinstance(payload, dict) else None
    if not isinstance(items, list):
        return []
    return [item for item in items if isinstance(item, dict)]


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


def allows_push(register_path: Path) -> tuple[bool, str]:
    item = approval_row(_load_items(register_path))
    decision = decision_of(item)
    if decision in {"approved", "waived"}:
        return True, decision
    if item is None:
        return False, "Human approval is missing. ADO push is blocked."
    return False, str(item.get("question") or "Human approval is pending. ADO push is blocked.")


def approval_questions_md(register_path: Path, rows_json: Path | None) -> str:
    """Every register row except the approval row, with its status: open, answered, or waived."""
    register = load_register(register_path)
    stories = load_stories(rows_json)
    others = {"items": [i for i in register.get("items") or [] if i.get("id") != APPROVAL_ID]}
    return render_questions(others, stories) if others["items"] else ""


def ensure_open(
    register_path: Path,
    summary: dict[str, object],
    review_context: str,
    questions_md: str = "",
) -> dict:
    items = _load_items(register_path)
    current = approval_row(items)
    if current is not None and decision_of(current) in {"approved", "waived"}:
        return current
    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    row = {
        "id": APPROVAL_ID,
        "command": COMMAND,
        "condition": CONDITION,
        "blocking": True,
        "owner": "Operator",
        "status": "open",
        "question": question_for(summary, review_context, questions_md),
        "answer": None if current is None else current.get("answer"),
        "created_at": (current or {}).get("created_at") or now,
        "resolved_at": None,
        "scope": "story package",
        "source_path": "",
        "source_locator": "package approval",
        "raised_by": "orchestrator-agent",
    }
    if current is not None and decision_of(current) in {"rejected", "review_first"}:
        row["answer"] = current.get("answer")
    others = [item for item in items if str(item.get("id") or "") != APPROVAL_ID]
    write_register(register_path, COMMAND, others + [row])
    return row


def record(register_path: Path, choice: str) -> dict:
    items = _load_items(register_path)
    current = approval_row(items)
    if current is None:
        raise SystemExit(f"FAIL: {APPROVAL_ID} is not on {register_path}")
    normalized = choice.strip().lower()
    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    updated = dict(current)
    if normalized == "approve":
        updated["status"] = "answered"
        updated["answer"] = "Approve"
        updated["resolved_at"] = now
    elif normalized == "waive":
        updated["status"] = "waived"
        updated["answer"] = "waived"
        updated["resolved_at"] = now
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
    others = [item for item in items if str(item.get("id") or "") != APPROVAL_ID]
    write_register(register_path, COMMAND, others + [updated])
    return updated


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, required=True)
    parser.add_argument("--register", type=Path, required=True)
    parser.add_argument("--rows-json", type=Path, default=None)
    parser.add_argument("--summary-md", type=Path, default=None)
    parser.add_argument("--record", default="", help="Approve, Reject, Review First, or waive")
    args = parser.parse_args(argv)
    if not args.csv.is_file():
        print(f"FAIL: csv not found: {args.csv}", file=sys.stderr)
        return 1
    rows_json = args.rows_json
    if rows_json is None:
        rows_json = rows_json_for_working_csv(args.csv)
    # Open Question display gate: every open row must have been shown by
    # scripts/open_questions.py show before approval is requested or recorded.
    hidden = undisplayed(args.register)
    if hidden:
        print(
            "FAIL: open questions have not been displayed. Run scripts/open_questions.py show, "
            "present its output, then run this command again. Not displayed: "
            + ", ".join(str(item.get("id")) for item in hidden),
            file=sys.stderr,
        )
        return 3
    assessments: list[dict] = []
    if rows_json and rows_json.is_file():
        assessments = assessments_from_rows_json(rows_json)
    else:
        assessments = assessments_from_csv(args.csv)
    _guidance, review_context = build_summary(rows_json=rows_json, csv_path=args.csv)
    if args.summary_md:
        args.summary_md.parent.mkdir(parents=True, exist_ok=True)
        args.summary_md.write_text(review_context, encoding="utf-8")
    summary = summarize_csv(args.csv, assessments)
    questions_md = approval_questions_md(args.register, rows_json)
    ensure_open(args.register, summary, review_context, questions_md)
    if args.record:
        record(args.register, args.record)
        from workflow_metrics import refresh_latest  # noqa: WPS433

        decision = decision_of(approval_row(_load_items(args.register)))
        status = "COMPLETE" if decision in {"approved", "waived"} else "BLOCKED"
        refresh_latest(register=args.register, csv_path=args.csv, workflow_status=status)
    allowed, message = allows_push(args.register)
    if allowed:
        print(message)
        return 0
    item = approval_row(_load_items(args.register))
    pending = str((item or {}).get("question") or question_for(summary, review_context))
    print(pending)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
