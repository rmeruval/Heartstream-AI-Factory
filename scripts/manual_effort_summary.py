#!/usr/bin/env python3
"""Manual effort summary for a workflow run.

Reads the Open DQ register, the working CSV (reviewer guidance already on
the stories), and an optional activity log. Does not change clarification,
reconciliation, question quality, fit-gap, reviewer guidance, or approval.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from package_approval import (  # noqa: E402
    APPROVAL_ID,
    decision_of,
    rows_json_for_working_csv,
    summarize_csv,
)
from reviewer_guidance_summary import (  # noqa: E402
    assessments_from_csv,
    assessments_from_rows_json,
)

APPROVAL_CONDITION = "human_package_approval"
FINAL_APPROVAL = {"approved", "rejected", "waived"}

COMMAND_TRIGGERS = {
    "/generate-user-stories-from-transcript": "Generate User Stories",
    "/generate-test-cases-from-user-stories": "Generate Test Cases",
    "/expand-test-coverage": "Expand Test Coverage",
    "/process-work-items-csv": "Process Work Items CSV",
    "/evaluate-user-stories": "Evaluate User Stories",
    "/generate-html-for-user-stories": "Generate HTML For User Stories",
}

DECISION_LABEL = {
    "approved": "Approve",
    "rejected": "Reject",
    "review_first": "Review First",
    "waived": "Waive",
    "pending": "",
    "missing": "",
}

STATUS_LABEL = {
    "approved": "Approved",
    "rejected": "Open",
    "review_first": "Open",
    "waived": "Waived",
    "pending": "Requested",
    "missing": "Not requested",
}


def _items(register: dict[str, Any]) -> list[dict[str, Any]]:
    raw = register.get("items")
    if not isinstance(raw, list):
        return []
    return [item for item in raw if isinstance(item, dict)]


def _is_approval(item: dict[str, Any]) -> bool:
    return (
        str(item.get("id") or "") == APPROVAL_ID
        or str(item.get("condition") or "") == APPROVAL_CONDITION
    )


def _blocking_clarifications(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        item
        for item in items
        if item.get("blocking") is True and not _is_approval(item)
    ]


def _load_json(path: Path | None) -> dict[str, Any]:
    if path is None or not path.is_file():
        return {}
    payload = json.loads(path.read_text(encoding="utf-8"))
    return payload if isinstance(payload, dict) else {}


def _triggers(register: dict[str, Any], activity: dict[str, Any], ado_push: bool) -> list[str]:
    found: list[str] = []

    def add(label: str) -> None:
        text = label.strip()
        if text and text not in found:
            found.append(text)

    command = str(register.get("command") or "").strip()
    if command in COMMAND_TRIGGERS:
        add(COMMAND_TRIGGERS[command])
    raw = activity.get("triggers")
    if isinstance(raw, list):
        for item in raw:
            add(str(item))
    elif isinstance(raw, str):
        add(raw)
    if ado_push or activity.get("ado_push") is True:
        add("ADO Push")
    return found


def _review_status(
    *,
    requiring: int,
    reviewed: int,
    decision: str,
) -> str:
    if decision == "review_first":
        return "Review First"
    if requiring <= 0:
        return "Not required"
    if reviewed >= requiring:
        return "Reviewed"
    if reviewed > 0:
        return "Partial"
    return "Pending"


def build_summary(
    register: dict[str, Any],
    *,
    csv_path: Path | None = None,
    activity: dict[str, Any] | None = None,
    workflow_status: str = "",
    ado_push: bool = False,
    prior: dict[str, Any] | None = None,
) -> dict[str, Any]:
    activity = activity or {}
    prior = prior or {}
    items = _items(register)
    clarifications = _blocking_clarifications(items)
    raised = len(clarifications)
    answered = sum(1 for item in clarifications if item.get("status") == "answered")
    waived = sum(1 for item in clarifications if item.get("status") == "waived")
    decisions = [
        {
            "id": str(item.get("id") or ""),
            "status": str(item.get("status") or ""),
            "answer": item.get("answer"),
        }
        for item in clarifications
        if item.get("status") in ("answered", "waived")
    ]

    stories = 0
    requiring = 0
    if csv_path is not None and csv_path.is_file():
        rows_json = rows_json_for_working_csv(csv_path)
        if rows_json is not None and rows_json.is_file():
            assessments = assessments_from_rows_json(rows_json)
        else:
            assessments = assessments_from_csv(csv_path)
        counts = summarize_csv(csv_path, assessments)
        stories = int(counts["stories"])
        requiring = int(counts["review_required"])

    approval = next((item for item in items if _is_approval(item)), None)
    decision = decision_of(approval)
    requested = approval is not None

    reviewed = activity.get("stories_reviewed", prior.get("stories_reviewed", 0))
    try:
        reviewed = int(reviewed)
    except (TypeError, ValueError):
        reviewed = 0
    if reviewed < 0:
        reviewed = 0

    review_actions = 1 if decision == "review_first" else 0
    extra_review = activity.get("review_actions", prior.get("review_actions", 0))
    try:
        extra_review = int(extra_review)
    except (TypeError, ValueError):
        extra_review = 0
    review_actions = max(review_actions, extra_review, int(prior.get("review_actions") or 0))

    approval_actions = 1 if decision in FINAL_APPROVAL else 0
    if int(prior.get("approval_actions") or 0) > approval_actions and decision in FINAL_APPROVAL:
        approval_actions = int(prior["approval_actions"])
    clarification_responses = answered + waived
    total = clarification_responses + review_actions + approval_actions

    status = workflow_status.strip().upper()
    if status not in {"COMPLETE", "BLOCKED", "FAIL"}:
        open_blocking = any(
            item.get("blocking") is True and item.get("status") == "open" for item in items
        )
        status = "BLOCKED" if open_blocking else "COMPLETE"

    return {
        "stories_generated": stories,
        "clarification": {
            "raised": raised,
            "answered": answered,
            "waived": waived,
            "decisions": decisions,
        },
        "review": {
            "stories_requiring_review": requiring,
            "stories_reviewed": reviewed,
            "status": _review_status(requiring=requiring, reviewed=reviewed, decision=decision),
        },
        "approval": {
            "requested": requested,
            "decision": DECISION_LABEL.get(decision, ""),
            "status": STATUS_LABEL.get(decision, "Not requested"),
        },
        "manual_triggers": _triggers(register, activity, ado_push),
        "human_touchpoints": {
            "clarification_responses": clarification_responses,
            "review_actions": review_actions,
            "approval_actions": approval_actions,
            "total": total,
        },
        "workflow_status": status,
        "command": str(register.get("command") or ""),
    }


def format_summary(summary: dict[str, Any]) -> str:
    clarification = summary["clarification"]
    review = summary["review"]
    approval = summary["approval"]
    touch = summary["human_touchpoints"]
    lines = [
        "Manual Effort Summary",
        "---------------------",
        "",
        f"Stories Generated: {summary['stories_generated']}",
        "",
        "Clarification Activity",
        f"- Questions Raised: {clarification['raised']}",
        f"- Questions Answered: {clarification['answered']}",
        f"- Questions Waived: {clarification['waived']}",
    ]
    decisions = clarification.get("decisions") or []
    if decisions:
        lines.append("- Decisions:")
        for item in decisions:
            answer = item.get("answer")
            shown = "" if answer is None else str(answer).replace("\n", " ")
            lines.append(f"  - {item.get('id')}: {shown}")
    lines.extend(
        [
            "",
            "Review Activity",
            f"- Stories Requiring Review: {review['stories_requiring_review']}",
            f"- Stories Reviewed: {review['stories_reviewed']}",
            f"- Review Status: {review['status']}",
            "",
            "Approval Activity",
            f"- Requested: {'Yes' if approval['requested'] else 'No'}",
            f"- Decision: {approval['decision'] or '(none)'}",
            f"- Status: {approval['status']}",
            "",
            "Manual Triggers",
        ]
    )
    triggers = summary.get("manual_triggers") or []
    if triggers:
        lines.extend(f"- {item}" for item in triggers)
    else:
        lines.append("- (none recorded)")
    lines.extend(
        [
            "",
            "Human Touchpoints",
            f"- Clarification Responses: {touch['clarification_responses']}",
            f"- Review Actions: {touch['review_actions']}",
            f"- Approval Actions: {touch['approval_actions']}",
            f"- Total: {touch['total']}",
            "",
            f"Workflow Status: {summary['workflow_status']}",
        ]
    )
    return "\n".join(lines) + "\n"


def write_summary(summary: dict[str, Any], markdown_path: Path, json_path: Path | None) -> None:
    markdown_path.parent.mkdir(parents=True, exist_ok=True)
    markdown_path.write_text(format_summary(summary), encoding="utf-8")
    if json_path is not None:
        json_path.parent.mkdir(parents=True, exist_ok=True)
        json_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--register", type=Path, required=True)
    parser.add_argument("--csv", type=Path, default=None)
    parser.add_argument("--activity", type=Path, default=None)
    parser.add_argument("--workflow-status", default="")
    parser.add_argument("--ado-push-result", type=Path, default=None)
    parser.add_argument("--out-md", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, default=None)
    args = parser.parse_args(argv)
    if not args.register.is_file():
        print(f"FAIL: register not found: {args.register}", file=sys.stderr)
        return 1
    register = json.loads(args.register.read_text(encoding="utf-8"))
    if not isinstance(register, dict):
        print("FAIL: register root must be an object", file=sys.stderr)
        return 1
    prior = _load_json(args.out_json)
    summary = build_summary(
        register,
        csv_path=args.csv,
        activity=_load_json(args.activity),
        workflow_status=args.workflow_status,
        ado_push=args.ado_push_result is not None and args.ado_push_result.is_file(),
        prior=prior,
    )
    write_summary(summary, args.out_md, args.out_json)
    sys.stdout.write(format_summary(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
