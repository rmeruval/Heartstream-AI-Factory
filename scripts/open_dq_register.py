#!/usr/bin/env python3
"""Write Open DQ register rows for generation blockers.

This module does not decide whether an existing row is resolved. The gate does that.
Generation scripts call it before a public artifact or a validator run.
"""
from __future__ import annotations

import json
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]


def default_register_path(
    day: date | None = None,
    *,
    directory: Path | None = None,
    stem: str = "open-dq",
) -> Path:
    stamp = (day or date.today()).isoformat()
    folder = directory if directory is not None else ROOT / "artifacts" / "intake" / "user_stories"
    return folder / f"{stamp}-{stem}.json"


def blocking_item(
    *,
    item_id: str,
    command: str,
    condition: str,
    question: str,
    scope: str,
    source_path: str,
    source_locator: str,
    raised_by: str,
) -> dict[str, Any]:
    return {
        "id": item_id,
        "command": command,
        "condition": condition,
        "blocking": True,
        "owner": "Operator",
        "status": "open",
        "question": question,
        "answer": None,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "resolved_at": None,
        "scope": scope,
        "source_path": source_path,
        "source_locator": source_locator,
        "raised_by": raised_by,
    }


def write_register(path: Path, command: str, items: list[dict[str, Any]]) -> Path:
    """Create or extend a register. An existing resolved row with the same id is kept."""
    path.parent.mkdir(parents=True, exist_ok=True)
    existing: list[dict[str, Any]] = []
    if path.is_file():
        payload = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(payload, dict) and isinstance(payload.get("items"), list):
            existing = [item for item in payload["items"] if isinstance(item, dict)]
    by_id = {str(item.get("id")): item for item in existing if item.get("id")}
    for item in items:
        item_id = str(item.get("id") or "")
        previous = by_id.get(item_id)
        if previous and previous.get("status") in ("answered", "waived"):
            continue
        by_id[item_id] = item
    ordered = list(by_id.values())
    document = {
        "schema_version": "1.0",
        "command": command,
        "run_date": date.today().isoformat(),
        "register_path": str(path),
        "items": ordered,
    }
    path.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")
    return path
