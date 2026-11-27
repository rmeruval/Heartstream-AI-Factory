#!/usr/bin/env python3
"""Human approval before an Azure DevOps test-case push.

One decision covers the workbook. ADO push is allowed only when
DQ-TC-APPROVAL-001 is answered Approve or waived. That row is opened only
after every test case resolves one User Story id. A missing parent Feature id
does not open DQ-TC-LINK-001. A missing User Story id does.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

APPROVAL_ID = "DQ-TC-APPROVAL-001"
LINK_ID = "DQ-TC-LINK-001"
COMMAND = "/generate-test-cases-from-user-stories"
CONDITION = "human_package_approval"
LINK_CONDITION = "unresolved_ado_link"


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


def _row(items: list[dict], item_id: str) -> dict | None:
    for item in items:
        if str(item.get("id") or "") == item_id:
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


def approval_row(items: list[dict]) -> dict | None:
    return _row(items, APPROVAL_ID)


def link_row(items: list[dict]) -> dict | None:
    return _row(items, LINK_ID)


def allows_push(register_path: Path) -> tuple[bool, str]:
    item = approval_row(_load_items(register_path))
    decision = decision_of(item)
    if decision in {"approved", "waived"}:
        return True, decision
    if item is None:
        return False, "Human approval is missing. ADO push is blocked."
    return False, str(item.get("question") or "Human approval is pending. ADO push is blocked.")


def link_waived(register_path: Path) -> bool:
    return decision_of(link_row(_load_items(register_path))) == "waived"


def question_for(links: dict[str, dict], unlinked: list[str]) -> str:
    lines = ["Approve test-case package for ADO push?", ""]
    for case_id, link in links.items():
        stories = ", ".join(str(item) for item in link.get("user_story_ids") or [])
        feature = link.get("feature_id")
        if feature is None:
            lines.append(f"{case_id}: User Story {stories}")
        else:
            lines.append(f"{case_id}: User Story {stories}; Feature {feature}")
    if unlinked:
        lines.extend(["", "Unresolved cases: " + ", ".join(unlinked)])
    lines.extend(["", "- Approve", "- Reject", "- Review First"])
    return "\n".join(lines)


def link_question(unlinked: list[str]) -> str:
    names = ", ".join(unlinked)
    return (
        f"These test cases have no User Story id: {names}. "
        "Which User Story id should each one use?"
    )


def _base_row(item_id: str, condition: str, question: str, *, current: dict | None) -> dict:
    return {
        "id": item_id,
        "command": COMMAND,
        "condition": condition,
        "blocking": True,
        "owner": "Operator",
        "status": "open",
        "question": question,
        "answer": None if current is None else current.get("answer"),
        "created_at": (current or {}).get("created_at") or _now(),
        "resolved_at": None,
        "scope": "test case package",
        "source_path": "",
        "source_locator": "ado link map" if item_id == LINK_ID else "package approval",
        "raised_by": "orchestrator-agent",
    }


def _without(items: list[dict], item_id: str) -> list[dict]:
    return [item for item in items if str(item.get("id") or "") != item_id]


def ensure_link_open(register_path: Path, unlinked: list[str]) -> dict:
    items = _load_items(register_path)
    current = link_row(items)
    if current is not None and decision_of(current) == "waived":
        return current
    row = _base_row(LINK_ID, LINK_CONDITION, link_question(unlinked), current=current)
    _save(register_path, _without(items, LINK_ID) + [row])
    return row


def _drop_open_link(items: list[dict], unlinked: list[str]) -> list[dict]:
    if unlinked:
        return items
    return [
        item
        for item in items
        if not (str(item.get("id") or "") == LINK_ID and decision_of(item) == "pending")
    ]


def ensure_open(register_path: Path, links: dict[str, dict], unlinked: list[str]) -> dict:
    items = _drop_open_link(_load_items(register_path), unlinked)
    current = approval_row(items)
    if current is not None and decision_of(current) in {"approved", "waived"}:
        _save(register_path, items)
        return current
    row = _base_row(APPROVAL_ID, CONDITION, question_for(links, unlinked), current=current)
    if current is not None and decision_of(current) in {"rejected", "review_first"}:
        row["answer"] = current.get("answer")
    _save(register_path, _without(items, APPROVAL_ID) + [row])
    return row


def prepare(register_path: Path, links: dict[str, dict], unlinked: list[str]) -> str:
    """Write the link row or the approval row. Return ``link`` or ``approval``."""
    if unlinked and not link_waived(register_path):
        ensure_link_open(register_path, unlinked)
        return "link"
    ensure_open(register_path, links, unlinked)
    return "approval"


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
    _save(register_path, _without(items, APPROVAL_ID) + [updated])
    return updated


def waive_link(register_path: Path) -> dict:
    items = _load_items(register_path)
    current = link_row(items)
    if current is None:
        raise SystemExit(f"FAIL: {LINK_ID} is not on {register_path}")
    updated = dict(current)
    updated["status"] = "waived"
    updated["answer"] = "waived"
    updated["resolved_at"] = _now()
    _save(register_path, _without(items, LINK_ID) + [updated])
    return updated


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--register", type=Path, required=True)
    parser.add_argument("--xlsx", type=Path, required=True)
    parser.add_argument(
        "--rows-json",
        type=Path,
        default=None,
        help="Functional case JSON. When set, approval reads these cases instead of the import sheet.",
    )
    parser.add_argument("--stories-json", type=Path, default=None)
    parser.add_argument("--feature-push-result", type=Path, default=None)
    parser.add_argument("--links-json", type=Path, default=None)
    parser.add_argument("--record", default="", help="Approve, Reject, Review First, or waive")
    parser.add_argument("--waive-link", action="store_true")
    args = parser.parse_args(argv)

    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "push_test_cases_to_ado",
        _SCRIPTS / "push-test-cases-to-ado.py",
    )
    assert spec and spec.loader
    push = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(push)

    if args.rows_json:
        cases = push.cases_from_rows_json(args.rows_json)
    else:
        cases = push.group_cases(push.load_register_rows(args.xlsx))
    if args.links_json:
        links, unlinked = push.apply_explicit_links(cases, push.load_links(args.links_json))
    elif args.stories_json:
        stories = json.loads(args.stories_json.read_text(encoding="utf-8"))
        feature_push: dict = {}
        if args.feature_push_result and args.feature_push_result.is_file():
            feature_push = json.loads(args.feature_push_result.read_text(encoding="utf-8"))
        links, unlinked = push.build_feature_links(stories, cases, feature_push)
    else:
        links, unlinked = {}, [str(case["id"]) for case in cases]

    if args.waive_link:
        waive_link(args.register)
    kind = prepare(args.register, links, unlinked)
    if args.record:
        if kind != "approval":
            print(link_question(unlinked))
            return 2
        record(args.register, args.record)
    if kind == "link":
        print(link_question(unlinked))
        return 2
    allowed, message = allows_push(args.register)
    if allowed:
        print(message)
        return 0
    item = approval_row(_load_items(args.register))
    print(str((item or {}).get("question") or message))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
