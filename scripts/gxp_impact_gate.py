#!/usr/bin/env python3
"""GxP questions before the user-story workbook.

One blocking question per user story whose GxP Impact is still pending.
The question shows the title, the description, and asks Yes or No.
Yes or No writes that value. Waive writes Need Clarification and why the cited text does not name the use.
The script does not choose Yes or No from the story text.
The agent must not pass --record. Only an operator message can.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

COMMAND = "/generate-user-stories-from-transcript"
CONDITION = "gxp_impact_decision"
PENDING_PREFIX = "Pending question:"
ASK = "What is the GxP impact for this user story? Yes or No."
_ID_RE = re.compile(r"^DQ-GXP-(\d+)$")


def _now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def load_rows(path: Path) -> list[dict]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise SystemExit(f"FAIL: rows JSON must be a list: {path}")
    return [row for row in payload if isinstance(row, dict)]


def save_rows(path: Path, rows: list[dict]) -> None:
    path.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")


def load_items(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    payload = json.loads(path.read_text(encoding="utf-8"))
    items = payload.get("items") if isinstance(payload, dict) else None
    if not isinstance(items, list):
        return []
    return [item for item in items if isinstance(item, dict)]


def save_items(path: Path, items: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    document = {
        "schema_version": "1.0",
        "command": COMMAND,
        "run_date": datetime.now(timezone.utc).date().isoformat(),
        "register_path": str(path),
        "items": items,
    }
    path.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")


def is_user_story(row: dict) -> bool:
    return str(row.get("Work Item Type") or "").strip() == "User Story"


def is_pending(row: dict) -> bool:
    if not is_user_story(row):
        return False
    impact = str(row.get("GxP Impact") or "").strip()
    reason = str(row.get("GxP Reasoning") or "").strip()
    return impact == "" and reason.startswith(PENDING_PREFIX) and "Question:" in reason


def split_pending(reasoning: str) -> tuple[str, str]:
    text = reasoning.strip()
    if text.startswith(PENDING_PREFIX):
        text = text[len(PENDING_PREFIX) :].strip()
    missing = text
    question = ""
    if "Question:" in text:
        missing, question = text.split("Question:", 1)
        missing = missing.strip().rstrip(".")
        question = question.strip()
    if not missing:
        missing = "the process, the downstream use, or what the control confirms"
    if not question:
        question = ASK
    return missing, question


def is_full_clause(missing: str) -> bool:
    """A pending slot that already states the gap must not be wrapped again."""
    text = missing.strip().lower()
    if text.startswith("the cited "):
        return True
    padded = f" {text} "
    return " does not name " in padded or " did not name " in padded or " names " in padded


def gap_sentence(missing: str, *, past: bool) -> str:
    text = missing.strip().rstrip(".")
    if not text:
        text = "the process, the downstream use, or what the control confirms"
    if is_full_clause(text):
        return text[0].upper() + text[1:] + "."
    verb = "did not name" if past else "does not name"
    return f"The cited text {verb} {text}."


def question_text(title: str, description: str, missing: str, question: str) -> str:
    fact = missing.strip() or "the process, the downstream use, or what the control confirms"
    asked = question.strip() or ASK
    if is_full_clause(fact):
        gap = fact[0].upper() + fact[1:].rstrip(".") + "."
    else:
        gap = f"The cited text does not name {fact.rstrip('.')}."
    return f"{title.strip()}\n\n{description.strip()}\n\n{gap}\n\n{asked}\n\n{ASK}"


def finished_reason(choice: str, description: str, missing: str, question: str) -> tuple[str, str]:
    story = (description.strip() or "the cited user story").rstrip(".")
    asked = question.strip() or ASK
    if choice == "Yes":
        return (
            "Yes",
            (
                "Yes because the operator answered Yes. "
                f"The story {story}. "
                f"{gap_sentence(missing, past=True)} Question: {asked}"
            ),
        )
    if choice == "No":
        return (
            "No",
            (
                "No because the operator answered No. "
                f"The story {story}. "
                f"{gap_sentence(missing, past=True)} Question: {asked}"
            ),
        )
    gap = gap_sentence(missing, past=False).rstrip(".")
    because = gap[0].lower() + gap[1:]
    return (
        "Need Clarification",
        (
            f"Need Clarification because {because}. "
            f"The story {story}. "
            f"Question: {asked}"
        ),
    )


def _gxp_items(items: list[dict]) -> list[dict]:
    return [item for item in items if str(item.get("condition") or "") == CONDITION]


def _next_number(items: list[dict]) -> int:
    highest = 0
    for item in items:
        match = _ID_RE.match(str(item.get("id") or ""))
        if match:
            highest = max(highest, int(match.group(1)))
    return highest + 1


def _story_by_title(rows: list[dict], title: str) -> dict | None:
    for row in rows:
        if is_user_story(row) and str(row.get("Title 3") or "").strip() == title:
            return row
    return None


def apply_decision(row: dict, choice: str) -> None:
    missing, question = split_pending(str(row.get("GxP Reasoning") or ""))
    # A row already finished still keeps the missing fact when the reason has Question:.
    if not str(row.get("GxP Reasoning") or "").strip().startswith(PENDING_PREFIX):
        reason = str(row.get("GxP Reasoning") or "")
        if "Question:" in reason:
            _ignored, question = reason.split("Question:", 1)
            question = question.strip() or question
        missing = missing or "the process, the downstream use, or what the control confirms"
    impact, reasoning = finished_reason(
        choice,
        str(row.get("Description") or ""),
        missing,
        question,
    )
    row["GxP Impact"] = impact
    row["GxP Reasoning"] = reasoning


def sync(rows: list[dict], items: list[dict], source_path: str) -> list[dict]:
    """Return the register items after pending stories have a question row."""
    pending = [row for row in rows if is_pending(row)]
    pending_titles = [str(row.get("Title 3") or "").strip() for row in pending]
    kept: list[dict] = []
    for item in items:
        if str(item.get("condition") or "") != CONDITION:
            kept.append(item)
            continue
        status = str(item.get("status") or "")
        scope = str(item.get("scope") or "")
        if status in {"answered", "waived"}:
            kept.append(item)
            story = _story_by_title(rows, scope)
            if story is not None and is_pending(story):
                choice = "waive" if status == "waived" else str(item.get("answer") or "")
                if choice in {"Yes", "No", "waive"}:
                    apply_decision(story, choice)
            continue
        if scope in pending_titles:
            kept.append(item)
    by_scope = {
        str(item.get("scope") or ""): item
        for item in kept
        if str(item.get("condition") or "") == CONDITION
    }
    number = _next_number(kept)
    for row in pending:
        title = str(row.get("Title 3") or "").strip()
        if not title:
            continue
        existing = by_scope.get(title)
        if existing is not None and str(existing.get("status") or "") in {"answered", "waived"}:
            continue
        missing, asked = split_pending(str(row.get("GxP Reasoning") or ""))
        text = question_text(title, str(row.get("Description") or ""), missing, asked)
        if existing is not None:
            existing["question"] = text
            existing["status"] = "open"
            existing["blocking"] = True
            existing["answer"] = None
            existing["resolved_at"] = None
            continue
        item_id = f"DQ-GXP-{number:03d}"
        number += 1
        created = {
            "id": item_id,
            "command": COMMAND,
            "condition": CONDITION,
            "blocking": True,
            "owner": "Operator",
            "status": "open",
            "question": text,
            "answer": None,
            "created_at": _now(),
            "resolved_at": None,
            "scope": title,
            "source_path": source_path,
            "source_locator": "Title 3",
            "raised_by": "orchestrator-agent",
        }
        kept.append(created)
        by_scope[title] = created
    return kept


def open_gxp(items: list[dict]) -> list[dict]:
    return [
        item
        for item in _gxp_items(items)
        if str(item.get("status") or "") == "open"
    ]


def record(rows: list[dict], items: list[dict], item_id: str, choice: str) -> None:
    normalized = choice.strip()
    if normalized.lower() == "waive":
        normalized = "waive"
    elif normalized.lower() == "yes":
        normalized = "Yes"
    elif normalized.lower() == "no":
        normalized = "No"
    else:
        raise SystemExit("FAIL: record Yes, No, or waive")
    target = next((item for item in items if str(item.get("id") or "") == item_id), None)
    if target is None or str(target.get("condition") or "") != CONDITION:
        raise SystemExit(f"FAIL: {item_id} is not a GxP question")
    title = str(target.get("scope") or "")
    story = _story_by_title(rows, title)
    if story is None:
        raise SystemExit(f"FAIL: no user story titled {title}")
    apply_decision(story, normalized)
    target["status"] = "waived" if normalized == "waive" else "answered"
    target["answer"] = "waived" if normalized == "waive" else normalized
    target["resolved_at"] = _now()


def render(open_items: list[dict]) -> str:
    blocks = [f"{item.get('id')}\n{item.get('question')}" for item in open_items]
    return "\n\n".join(blocks)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows-json", type=Path, required=True)
    parser.add_argument("--register", type=Path, required=True)
    parser.add_argument(
        "--record",
        default="",
        help="Operator answer only: 'DQ-GXP-001 Yes', 'DQ-GXP-001 No', or 'DQ-GXP-001 waive'",
    )
    args = parser.parse_args(argv)
    if not args.rows_json.is_file():
        print(f"FAIL: rows JSON not found: {args.rows_json}", file=sys.stderr)
        return 1
    rows = load_rows(args.rows_json)
    items = sync(rows, load_items(args.register), str(args.rows_json))
    if args.record.strip():
        parts = args.record.strip().split()
        if len(parts) != 2:
            print("FAIL: --record expects an id and Yes, No, or waive", file=sys.stderr)
            return 1
        record(rows, items, parts[0], parts[1])
        items = sync(rows, items, str(args.rows_json))
    save_rows(args.rows_json, rows)
    save_items(args.register, items)
    pending = open_gxp(items)
    if pending:
        print(render(pending))
        return 2
    print("clear")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
