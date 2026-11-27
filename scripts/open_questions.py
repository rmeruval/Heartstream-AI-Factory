#!/usr/bin/env python3
"""Open Question display, operator resolution, and the Open Question Resolution Log.

Used by /generate-user-stories-from-transcript (command phase "Open Question display",
orchestrator-agent, rules 09 and 10).

Subcommands
-----------
    show     Print every displayed open row (blocking and non-blocking, every category),
             write the markdown list, and write a display receipt next to the register.
    resolve  Record the operator's Yes, No, or Waive for one row that was displayed.
    audit    Replace the Open Question Resolution Log block in an existing audit file.

Display receipt
---------------
`show` writes `<register-stem>.open-questions-display.json`. It fingerprints each
displayed row (id, condition, question). `resolve` and `scripts/package_approval.py`
refuse a row whose fingerprint is not in that receipt. A changed row is undisplayed again.

Excluded from display and resolve
---------------------------------
- `gxp_impact_decision` rows: asked by scripts/gxp_impact_gate.py, recorded with --record.
- `human_package_approval`, `human_ado_push_scope` rows and DQ-US-APPROVAL-001: human gates
  recorded by scripts/package_approval.py and scripts/ado_story_push_scope.py.

Exit codes
----------
    0  success
    1  usage error or unreadable input (register missing, audit file missing)
    2  refused: row not displayed, already resolved, excluded row, or answer not Yes/No/Waive
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

APPROVAL_ID = "DQ-US-APPROVAL-001"
GXP_CONDITION = "gxp_impact_decision"
EXCLUDED_CONDITIONS = frozenset({GXP_CONDITION, "human_package_approval", "human_ado_push_scope"})
LOG_START = "<!-- open-question-resolution-log:start -->"
LOG_END = "<!-- open-question-resolution-log:end -->"
LOG_HEADING = "## Open Question Resolution Log"
DISPLAY_SUFFIX = ".open-questions-display.json"
DISPLAY_COLUMNS = ("DQ ID", "Story ID", "Story Title", "Category", "Question", "Reason Raised", "Status")


class OQError(Exception):
    """A refusal or a usage problem. `code` is the process exit code."""

    def __init__(self, message: str, code: int = 2) -> None:
        super().__init__(message)
        self.code = code


def _now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


# ---------------------------------------------------------------- register I/O

def load_register(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise OQError(f"register not found: {path}", code=1)
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise OQError(f"register is not JSON: {path}: {exc}", code=1) from exc
    if not isinstance(payload, dict) or not isinstance(payload.get("items"), list):
        raise OQError(f"register has no items list: {path}", code=1)
    return payload


def save_register(path: Path, register: dict[str, Any]) -> None:
    path.write_text(json.dumps(register, indent=2) + "\n", encoding="utf-8")


def items_of(register: dict[str, Any]) -> list[dict[str, Any]]:
    return [item for item in register.get("items") or [] if isinstance(item, dict)]


def open_rows(register: dict[str, Any]) -> list[dict[str, Any]]:
    """Every open row, any condition. Used by gxp_reviewer_guidance.py."""
    return [item for item in items_of(register) if str(item.get("status") or "") == "open"]


def display_rows(register: dict[str, Any]) -> list[dict[str, Any]]:
    """Open rows the operator must see before package approval."""
    return [
        item
        for item in open_rows(register)
        if str(item.get("id") or "") != APPROVAL_ID
        and str(item.get("condition") or "") not in EXCLUDED_CONDITIONS
    ]


def find_item(register: dict[str, Any], item_id: str) -> dict[str, Any] | None:
    for item in items_of(register):
        if str(item.get("id") or "") == item_id:
            return item
    return None


# ---------------------------------------------------------------- stories

def load_stories(rows_json: Path | None) -> list[dict[str, Any]]:
    if rows_json is None or not rows_json.is_file():
        return []
    payload = json.loads(rows_json.read_text(encoding="utf-8"))
    if isinstance(payload, dict):
        payload = payload.get("stories") or payload.get("rows") or []
    return [row for row in payload if isinstance(row, dict)]


def _story_match(stories: list[dict[str, Any]], title: str) -> tuple[int, dict[str, Any]] | None:
    wanted = title.strip()
    if not wanted:
        return None
    for index, row in enumerate(stories):
        if str(row.get("Title 3") or "").strip() == wanted:
            return index, row
    return None


def enrich(register: dict[str, Any], stories: list[dict[str, Any]]) -> None:
    """Set story_id and story_title on each item, in memory only.

    Story ID is US-<nnn>, the story's 1-based position in the rows JSON. A row whose
    scope is not a story title keeps "-". Callers must not save an enriched register.
    """
    for item in items_of(register):
        match = _story_match(stories, str(item.get("scope") or ""))
        if match is None:
            item["story_id"] = "-"
            item["story_title"] = "-"
        else:
            index, row = match
            item["story_id"] = f"US-{index + 1:03d}"
            item["story_title"] = str(row.get("Title 3") or "").strip()


# ---------------------------------------------------------------- display receipt

def fingerprint(item: dict[str, Any]) -> str:
    basis = json.dumps(
        [str(item.get("id") or ""), str(item.get("condition") or ""), str(item.get("question") or "")],
        ensure_ascii=False,
    )
    return hashlib.sha256(basis.encode("utf-8")).hexdigest()[:16]


def receipt_path(register_path: Path) -> Path:
    return register_path.with_name(register_path.stem + DISPLAY_SUFFIX)


def read_receipt(register_path: Path) -> dict[str, str]:
    path = receipt_path(register_path)
    if not path.is_file():
        return {}
    payload = json.loads(path.read_text(encoding="utf-8"))
    rows = payload.get("rows") if isinstance(payload, dict) else None
    return {str(k): str(v) for k, v in (rows or {}).items()}


def write_receipt(register_path: Path, rows: list[dict[str, Any]]) -> Path:
    path = receipt_path(register_path)
    document = {
        "register": register_path.name,
        "displayed_at": _now(),
        "rows": {str(item.get("id")): fingerprint(item) for item in rows},
    }
    path.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")
    return path


def undisplayed(register_path: Path) -> list[dict[str, Any]]:
    """Display rows whose current text was not shown. Empty when the register is absent."""
    if not register_path.is_file():
        return []
    register = load_register(register_path)
    shown = read_receipt(register_path)
    return [item for item in display_rows(register) if shown.get(str(item.get("id"))) != fingerprint(item)]


# ---------------------------------------------------------------- rendering

def _cell(value: Any) -> str:
    text = " ".join(str(value if value is not None else "").split())
    return text.replace("|", "\\|")


def render_questions(register: dict[str, Any], stories: list[dict[str, Any]] | None = None) -> str:
    """Markdown table with the seven display columns. Accepts a register-shaped dict."""
    working = copy.deepcopy(register)
    enrich(working, stories or [])
    lines = ["| " + " | ".join(DISPLAY_COLUMNS) + " |", "|" + "---|" * len(DISPLAY_COLUMNS)]
    for item in items_of(working):
        raised = f"{item.get('source_locator') or '-'} (raised by {item.get('raised_by') or '-'})"
        lines.append(
            "| "
            + " | ".join(
                _cell(v)
                for v in (
                    item.get("id"),
                    item.get("story_id"),
                    item.get("story_title"),
                    item.get("condition"),
                    item.get("question"),
                    raised,
                    item.get("status"),
                )
            )
            + " |"
        )
    return "\n".join(lines) + "\n"


def render_display(register: dict[str, Any], stories: list[dict[str, Any]]) -> str:
    rows = display_rows(register)
    head = f"## Open questions ({len(rows)})\n\n"
    if not rows:
        return head + "No open questions.\n"
    subset = {"items": rows}
    return head + render_questions(subset, stories) + "\nAnswer each question Yes, No, or Waive.\n"


# ---------------------------------------------------------------- subcommands

def cmd_show(args: argparse.Namespace) -> int:
    register = load_register(args.register)
    stories = load_stories(args.rows_json)
    rows = display_rows(register)
    text = render_display(register, stories)
    write_receipt(args.register, rows)
    if args.out_md:
        args.out_md.parent.mkdir(parents=True, exist_ok=True)
        args.out_md.write_text(text, encoding="utf-8")
    sys.stdout.write(text)
    return 0


_ANSWERS = {
    "yes": ("answered", "Yes"),
    "no": ("answered", "No"),
    "waive": ("waived", "waived"),
    "waived": ("waived", "waived"),
}


def cmd_resolve(args: argparse.Namespace) -> int:
    register = load_register(args.register)
    item = find_item(register, args.id)
    if item is None:
        raise OQError(f"{args.id} is not on {args.register}")
    if args.id == APPROVAL_ID:
        raise OQError(f"{APPROVAL_ID} is recorded by scripts/package_approval.py --record, not here")
    if str(item.get("condition") or "") == GXP_CONDITION:
        raise OQError(
            f"{args.id} is a GxP question. Record it with scripts/gxp_impact_gate.py --record "
            f'"{args.id} Yes|No|waive"'
        )
    if str(item.get("status") or "") != "open":
        raise OQError(f"{args.id} is already {item.get('status')}")
    if read_receipt(args.register).get(args.id) != fingerprint(item):
        raise OQError(f"{args.id} has not been displayed. Run scripts/open_questions.py show first")
    answer_key = " ".join(args.answer.split()).lower()
    if answer_key not in _ANSWERS:
        raise OQError(f"answer must be Yes, No, or Waive, not {args.answer!r}")
    status, stored = _ANSWERS[answer_key]
    stamp = _now()
    response = args.response if args.response is not None else args.answer
    item["status"] = status
    item["answer"] = stored
    item["resolved_at"] = stamp
    item["user_response"] = response
    item.setdefault("events", []).append(
        {"at": stamp, "action": "resolved", "user_response": response, "stored_value": stored}
    )
    save_register(args.register, register)
    print(f"Recorded {args.id}: {status}, stored value {stored}")
    return 0


def _log_block(register: dict[str, Any], stories: list[dict[str, Any]]) -> str:
    working = copy.deepcopy(register)
    enrich(working, stories)
    header = (
        "| Question ID | Story ID | Story Title | Category | Question Text | User Response | "
        "Final Stored Value | Timestamp | Resolution Type |"
    )
    lines = [LOG_START, LOG_HEADING, "", header, "|" + "---|" * 9]
    history: list[str] = []
    for item in items_of(working):
        if str(item.get("id") or "") == APPROVAL_ID:
            continue  # the package approval is a human gate, recorded by package_approval.py
        status = str(item.get("status") or "")
        kind = {"answered": "Answered", "waived": "Waived"}.get(status, "Open")
        resolved = status in ("answered", "waived")
        lines.append(
            "| "
            + " | ".join(
                _cell(v)
                for v in (
                    item.get("id"),
                    item.get("story_id"),
                    item.get("story_title"),
                    item.get("condition"),
                    item.get("question"),
                    item.get("user_response") or (item.get("answer") if resolved else ""),
                    item.get("answer") if resolved else "",
                    item.get("resolved_at") or "",
                    kind,
                )
            )
            + " |"
        )
        events = item.get("events") or []
        if events:
            for event in events:
                history.append(
                    f"- {_cell(item.get('id'))} at {_cell(event.get('at'))}: "
                    f"{_cell(event.get('action'))}, stored {_cell(event.get('stored_value'))}, "
                    f"response {_cell(event.get('user_response'))}"
                )
        else:
            history.append(f"- {_cell(item.get('id'))}: no events")
    lines += ["", "### Event history", ""] + history + ["", LOG_END]
    return "\n".join(lines) + "\n"


def cmd_audit(args: argparse.Namespace) -> int:
    register = load_register(args.register)
    if not args.audit_md.is_file():
        raise OQError(f"audit file not found: {args.audit_md}. This script never creates it.", code=1)
    stories = load_stories(args.rows_json)
    block = _log_block(register, stories)
    text = args.audit_md.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(LOG_START) + r".*?" + re.escape(LOG_END) + r"\n?", re.DOTALL)
    if pattern.search(text):
        text = pattern.sub(lambda _m: block, text, count=1)
    else:
        text = text.rstrip() + "\n\n" + block
    args.audit_md.write_text(text, encoding="utf-8")
    print(f"Open Question Resolution Log written to {args.audit_md}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    show = sub.add_parser("show", help="display open rows and write the display receipt")
    show.add_argument("--register", type=Path, required=True)
    show.add_argument("--rows-json", type=Path, default=None)
    show.add_argument("--out-md", type=Path, default=None)
    show.set_defaults(func=cmd_show)

    resolve = sub.add_parser("resolve", help="record the operator's answer for one displayed row")
    resolve.add_argument("--register", type=Path, required=True)
    resolve.add_argument("--id", required=True, help="DQ id, for example DQ-US-BLS-001")
    resolve.add_argument("--answer", required=True, help="Yes, No, or Waive, from the operator's words")
    resolve.add_argument("--response", default=None, help="the operator's words, kept in the log")
    resolve.set_defaults(func=cmd_resolve)

    audit = sub.add_parser("audit", help="replace the resolution log block in an existing audit")
    audit.add_argument("--register", type=Path, required=True)
    audit.add_argument("--audit-md", type=Path, required=True)
    audit.add_argument("--rows-json", type=Path, default=None)
    audit.set_defaults(func=cmd_audit)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except OQError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return exc.code


if __name__ == "__main__":
    sys.exit(main())
