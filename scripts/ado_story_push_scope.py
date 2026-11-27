#!/usr/bin/env python3
"""Second gate for an Azure DevOps push when a Feature title already exists.

Package approval stays on DQ-US-APPROVAL-001. This row asks whether to create
only the New user stories, hold the preview for review, or cancel.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

SCOPE_ID = "DQ-US-PUSH-SCOPE-001"
COMMAND = "/generate-user-stories-from-transcript"
CONDITION = "human_ado_push_scope"


def _now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def _load(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        return []
    payload = json.loads(path.read_text(encoding="utf-8"))
    items = payload.get("items") if isinstance(payload, dict) else None
    if not isinstance(items, list):
        return []
    return [item for item in items if isinstance(item, dict)]


def _write(path: Path, items: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    by_id = {str(item.get("id")): item for item in items if item.get("id")}
    document = {
        "schema_version": "1.0",
        "command": COMMAND,
        "run_date": date.today().isoformat(),
        "register_path": str(path),
        "items": list(by_id.values()),
    }
    path.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")


def scope_row(items: list[dict[str, Any]]) -> dict[str, Any] | None:
    for item in items:
        if str(item.get("id") or "") == SCOPE_ID:
            return item
    return None


def same_preview(register_path: Path, preview_sha256: str) -> bool:
    row = scope_row(_load(register_path))
    return bool(row) and str(row.get("preview_sha256") or "") == preview_sha256


def resolutions_of(register_path: Path) -> list[dict[str, Any]]:
    row = scope_row(_load(register_path))
    if row is None:
        return []
    stored = row.get("resolutions") or []
    return [item for item in stored if isinstance(item, dict)]


def _titles(rows: list[dict[str, Any]]) -> str:
    names = [str(row.get("title") or "") for row in rows]
    return ", ".join(name for name in names if name) or "none"


def _review_line(story: dict[str, Any]) -> str:
    found = story.get("also_found_under") or []
    ado_text = story.get("existing_description") or ""
    book_text = story.get("workbook_description") or ""
    if story.get("existing_id") is not None and story.get("description_match") is False:
        where = f'ID {story.get("existing_id")}'
    elif found:
        where = f'found under work item {found[0].get("id")}'
    else:
        where = "held"
    return (
        f'- {story.get("title")} ({where}): '
        f'ADO description "{ado_text}" / workbook description "{book_text}"'
    )


def _stories_for(items: list[dict[str, Any]], group: object) -> list[dict[str, Any]]:
    return [
        item
        for item in items
        if item.get("type") == "User Story" and item.get("group") == group
    ]


def question_for(items: list[dict[str, Any]]) -> str:
    features = [item for item in items if item.get("type") == "Feature"]
    pending = [item for item in features if item.get("action") == "choose_id"]
    if pending:
        lines = ["Several Azure DevOps Features share a title. Name one candidate id."]
        for feature in pending:
            lines.append(f'Feature "{feature.get("title")}"')
            for candidate in feature.get("candidates") or []:
                lines.append(f'- {candidate.get("id")} (parent {candidate.get("parent_id")})')
        lines.append("Name one of those ids. No work items are created until then.")
        return "\n".join(lines)
    reused = [item for item in features if item.get("action") == "reuse"]
    if not reused:
        return ""
    lines: list[str] = []
    for feature in reused:
        state = "differs" if feature.get("description_match") is False else "matches"
        lines.append(
            f'Feature "{feature.get("title")}" already exists '
            f'(ID {feature.get("existing_id")}), under Epic {feature.get("parent_id")}.'
        )
        lines.append(f"The Feature description {state}. The existing Feature will not be edited.")
        stories = _stories_for(items, feature.get("group"))
        skipped = [story for story in stories if story.get("action") == "skip"]
        created = [story for story in stories if story.get("action") == "create"]
        review = [story for story in stories if story.get("action") == "review"]
        lines.append(f"Skip: {len(skipped)} ({_titles(skipped)})")
        lines.append(f"New: {len(created)} ({_titles(created)})")
        lines.append(f"Review: {len(review)}")
        lines.extend(_review_line(story) for story in review)
        lines.append("")
    lines.append("Push new — create only the New rows under the existing Feature.")
    lines.append("Review — show the held rows, then ask again. Create nothing.")
    lines.append("Cancel — create nothing.")
    return "\n".join(lines).rstrip() + "\n"


def _base_row(question: str, preview_sha256: str, features: list[dict[str, Any]], resolutions: list) -> dict[str, Any]:
    return {
        "id": SCOPE_ID,
        "command": COMMAND,
        "condition": CONDITION,
        "blocking": True,
        "owner": "Operator",
        "status": "open",
        "question": question,
        "answer": None,
        "created_at": _now(),
        "resolved_at": None,
        "scope": "ado feature scope",
        "source_path": "artifacts/intake/user_stories/ado-push-preview.json",
        "source_locator": "DQ-US-PUSH-SCOPE-001",
        "raised_by": "orchestrator-agent",
        "preview_sha256": preview_sha256,
        "features": features,
        "resolutions": resolutions,
    }


def ensure_open(
    register_path: Path,
    *,
    question: str,
    preview_sha256: str,
    features: list[dict[str, Any]],
) -> dict[str, Any]:
    if not question.strip():
        raise SystemExit("FAIL: the feature-scope question is empty")
    items = _load(register_path)
    current = scope_row(items)
    others = [item for item in items if str(item.get("id") or "") != SCOPE_ID]
    kept_answer = None
    if current and str(current.get("preview_sha256") or "") == preview_sha256:
        if current.get("status") in {"answered", "waived"}:
            return current
        resolutions = list(current.get("resolutions") or [])
        created_at = current.get("created_at") or _now()
        if str(current.get("answer") or "").strip().casefold() == "review":
            kept_answer = "Review"
    else:
        resolutions = []
        created_at = _now()
    row = _base_row(question, preview_sha256, features, resolutions)
    row["created_at"] = created_at
    row["answer"] = kept_answer
    _write(register_path, others + [row])
    return row


def push_decision(register_path: Path, preview_sha256: str) -> str:
    row = scope_row(_load(register_path))
    if row is None:
        return "missing"
    if str(row.get("preview_sha256") or "") != preview_sha256:
        return "hash_mismatch"
    status = str(row.get("status") or "")
    answer = str(row.get("answer") or "").strip().casefold()
    if status == "waived":
        return "push_new"
    if status == "answered" and answer == "push new":
        return "push_new"
    if status == "answered" and answer == "cancel":
        return "cancel"
    if answer == "review":
        return "review"
    return "pending"


def _unresolved_choose(row: dict[str, Any]) -> list[dict[str, Any]]:
    features = [item for item in row.get("features") or [] if isinstance(item, dict)]
    resolutions = [item for item in row.get("resolutions") or [] if isinstance(item, dict)]
    covered = {
        (str(item.get("type") or "Feature"), str(item.get("title") or ""))
        for item in resolutions
    }
    pending = []
    for feature in features:
        if feature.get("action") != "choose_id":
            continue
        key = ("Feature", str(feature.get("title") or ""))
        if key not in covered:
            pending.append(feature)
    return pending


def record(register_path: Path, choice: str) -> dict[str, Any]:
    items = _load(register_path)
    current = scope_row(items)
    if current is None:
        raise SystemExit(f"FAIL: {SCOPE_ID} is not on {register_path}")
    others = [item for item in items if str(item.get("id") or "") != SCOPE_ID]
    updated = dict(current)
    normalized = choice.strip().casefold()
    if normalized.isdigit():
        chosen = int(normalized)
        match = None
        for feature in current.get("features") or []:
            if not isinstance(feature, dict) or feature.get("action") != "choose_id":
                continue
            if chosen in [int(item) for item in feature.get("candidates") or []]:
                match = feature
                break
        if match is None:
            raise SystemExit("FAIL: no approved work item id")
        resolutions = [item for item in current.get("resolutions") or [] if isinstance(item, dict)]
        resolutions.append(
            {"type": "Feature", "title": match.get("title") or "", "existing_id": chosen}
        )
        updated["resolutions"] = resolutions
        updated["status"] = "open"
        updated["answer"] = None
        updated["resolved_at"] = None
        updated["question"] = (
            f'Id {chosen} recorded for Feature "{match.get("title")}". '
            "Reconcile again for Skip, New, and Review, then choose Push new, Review, or Cancel.\n"
        )
        _write(register_path, others + [updated])
        return updated
    if normalized in {"push new", "push-new"}:
        if _unresolved_choose(current):
            raise SystemExit("FAIL: choose_id requires a named candidate id")
        updated["status"] = "answered"
        updated["answer"] = "Push new"
        updated["resolved_at"] = _now()
    elif normalized == "review":
        updated["status"] = "open"
        updated["answer"] = "Review"
        updated["resolved_at"] = None
    elif normalized == "cancel":
        updated["status"] = "answered"
        updated["answer"] = "Cancel"
        updated["resolved_at"] = _now()
    elif normalized == "waive":
        if _unresolved_choose(current):
            raise SystemExit("FAIL: choose_id requires a named candidate id")
        updated["status"] = "waived"
        updated["answer"] = "waived"
        updated["resolved_at"] = _now()
    else:
        raise SystemExit("FAIL: record Push new, Review, Cancel, waive, or a candidate id")
    _write(register_path, others + [updated])
    return updated


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--register", type=Path, required=True)
    parser.add_argument("--record", required=True, help="Push new, Review, Cancel, waive, or a Feature id")
    args = parser.parse_args(argv)
    updated = record(args.register, args.record)
    print(str(updated.get("question") or updated.get("answer") or ""))
    if updated.get("status") == "open":
        return 2
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:
        raise SystemExit(0)
