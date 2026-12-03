#!/usr/bin/env python3
"""Confirm each case's PreTest Test Data before the workbook is written.

DQ-TC-DATA-001 stays open until the operator approves the proposed lines,
supplies a replacement, or waives. Approve copies each case block onto that
case only. A replacement is stored verbatim and replaces every case. Waive
leaves Test Data as "Not stated in the source." The script does not invent values.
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

from msd_test_case_xlsx_layout import is_category_tester_value  # noqa: E402
from open_dq_register import write_register  # noqa: E402

DATA_ID = "DQ-TC-DATA-001"
COMMAND = "/generate-test-cases-from-user-stories"
CONDITION = "pretest_data_confirmation"
ABSENT = "Not stated in the source."
_SECTION = re.compile(
    r"(?is)((?:2\)\s*)?test data:\s*)(.*?)(\n\s*(?:3\)\s*)?security roles?:|$)"
)
_FIELD_LINE = re.compile(r"^([^=\n]+?)\s*=\s*(.+?)\s*$")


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


def data_row(items: list[dict]) -> dict | None:
    for item in items:
        if str(item.get("id") or "") == DATA_ID:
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
    if status == "answered" and answer:
        return "replaced"
    return "pending"


def allows_workbook(item: dict | None) -> bool:
    return decision_of(item) in {"approved", "replaced", "waived"}


def load_proposal(path: Path) -> dict:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise SystemExit(f"FAIL: {path} must be a JSON object")
    return payload


def _lines_block(lines: object, block: object) -> str:
    if isinstance(lines, list) and lines:
        return "\n".join(str(line).strip() for line in lines if str(line).strip())
    if isinstance(block, str) and block.strip():
        return block.strip()
    return ""


def case_blocks(proposal: dict) -> dict[str, str]:
    """Map test case id to its Test Data. An empty key means one block for every case."""
    rows = proposal.get("cases")
    if isinstance(rows, list) and rows:
        mapped: dict[str, str] = {}
        for row in rows:
            if not isinstance(row, dict):
                continue
            cid = str(row.get("test_case_id") or row.get("public_case_id") or "").strip()
            text = _lines_block(row.get("lines"), row.get("block"))
            if cid and text:
                mapped[cid] = text
        if mapped:
            return mapped
    shared = _lines_block(proposal.get("lines"), proposal.get("block"))
    return {"": shared} if shared else {}


def block_from_proposal(proposal: dict) -> str:
    return "\n\n".join(case_blocks(proposal).values())


def question_for(blocks: dict[str, str]) -> str:
    parts = ["Approve this PreTest Test Data? Each case keeps its own block.", ""]
    for cid, text in blocks.items():
        label = cid or "Every case"
        parts.append(f"{label}:")
        parts.append(text.strip())
        parts.append("")
    parts.append(
        "Approve uses each block on that case only. "
        "A reply that replaces the lines is stored verbatim, applies to every case, "
        "and is not written into the user story. "
        'Waive leaves Test Data as "Not stated in the source."'
    )
    parts.append("")
    parts.append("- Approve")
    parts.append("- Waive")
    return "\n".join(parts)


def classify_choice(choice: str) -> str:
    normalized = choice.strip().lower()
    if normalized in {"approve", "approved"}:
        return "approve"
    if normalized in {"waive", "waived"}:
        return "waive"
    return "replace"


def category_lines(block: str) -> list[str]:
    found: list[str] = []
    for line in block.splitlines():
        match = _FIELD_LINE.match(line.strip())
        if not match:
            continue
        value = match.group(2).strip()
        if is_category_tester_value(value):
            found.append(line.strip())
    return found


def ensure_open(register_path: Path, blocks: dict[str, str]) -> dict:
    items = _load_items(register_path)
    current = data_row(items)
    if current is not None and allows_workbook(current):
        return current
    row = {
        "id": DATA_ID,
        "command": COMMAND,
        "condition": CONDITION,
        "blocking": True,
        "owner": "Operator",
        "status": "open",
        "question": question_for(blocks),
        "answer": None,
        "created_at": (current or {}).get("created_at") or _now(),
        "resolved_at": None,
        "scope": "per-case pretest data",
        "source_path": "",
        "source_locator": "cursor-pretest-data",
        "raised_by": "orchestrator-agent",
    }
    write_register(register_path, COMMAND, [row])
    return row


def record(register_path: Path, choice: str, block: str) -> dict:
    items = _load_items(register_path)
    current = data_row(items)
    if current is None:
        raise SystemExit(f"FAIL: {DATA_ID} is not on {register_path}")
    kind = classify_choice(choice)
    updated = dict(current)
    if kind == "approve":
        updated["status"] = "answered"
        updated["answer"] = "Approve"
        updated["resolved_at"] = _now()
    elif kind == "waive":
        updated["status"] = "waived"
        updated["answer"] = "waived"
        updated["resolved_at"] = _now()
    else:
        updated["status"] = "answered"
        updated["answer"] = choice.strip()
        updated["resolved_at"] = _now()
        updated["accepted_block"] = block
    write_register(register_path, COMMAND, [updated])
    return updated


def apply_test_data(case: dict, block: str) -> None:
    text = block.rstrip()
    case["test_data"] = text
    key = "pretest_setup" if case.get("pretest_setup") else "preconditions"
    raw = str(case.get(key) or "")
    if not re.search(r"(?i)test data:", raw):
        return

    def repl(match: re.Match[str]) -> str:
        label = match.group(1)
        tail = match.group(3) or ""
        body = text if label.lower().startswith("2") or "\n" not in label else text
        if label.strip().lower().startswith("2"):
            written = f"2) Test Data: {body}"
        elif "\n" in label:
            written = f"Test Data:\n{body}\n"
        else:
            written = f"{label}{body}"
        if tail:
            return f"{written}\n{tail.lstrip()}"
        return written

    case[key] = _SECTION.sub(repl, raw, count=1)


def load_case_document(path: Path) -> tuple[dict | list, list[dict]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(payload, list):
        cases = [item for item in payload if isinstance(item, dict)]
        return payload, cases
    if isinstance(payload, dict) and isinstance(payload.get("cases"), list):
        cases = [item for item in payload["cases"] if isinstance(item, dict)]
        return payload, cases
    raise SystemExit(f"FAIL: {path} must contain a cases array")


def save_case_document(path: Path, document: dict | list) -> None:
    path.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8")


def case_key(case: dict) -> str:
    return str(case.get("test_case_id") or case.get("public_case_id") or "").strip()


def copy_blocks(cases_path: Path, blocks: dict[str, str]) -> int:
    document, cases = load_case_document(cases_path)
    if not cases:
        raise SystemExit(f"FAIL: {cases_path} has no cases")
    shared = blocks.get("") if list(blocks.keys()) == [""] else None
    for case in cases:
        block = shared if shared is not None else blocks.get(case_key(case), ABSENT)
        apply_test_data(case, block)
    save_case_document(cases_path, document)
    return len(cases)


def store_proposal(path: Path, proposal: dict, status: str, block: str) -> None:
    updated = dict(proposal)
    updated["status"] = status
    updated["accepted_block"] = block
    path.write_text(json.dumps(updated, indent=2) + "\n", encoding="utf-8")


def resolved_block(choice: str, proposal_block: str) -> tuple[str, str]:
    kind = classify_choice(choice)
    if kind == "waive":
        return "waived", ABSENT
    if kind == "replace":
        text = choice.strip()
        if not text:
            raise SystemExit("FAIL: a replacement must contain the Test Data lines")
        return "replaced", text
    return "approved", proposal_block


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proposal", type=Path, required=True)
    parser.add_argument("--register", type=Path, required=True)
    parser.add_argument("--cases", type=Path, default=None)
    parser.add_argument(
        "--record",
        default="",
        help="Approve, waive, or the replacement lines",
    )
    args = parser.parse_args(argv)

    proposal = load_proposal(args.proposal)
    blocks = case_blocks(proposal)
    if not blocks:
        print(f"FAIL: {args.proposal} has no Test Data lines", file=sys.stderr)
        return 1

    current = data_row(_load_items(args.register))
    if args.record:
        kind, accepted = resolved_block(args.record, block_from_proposal(proposal))
        if kind == "waived":
            applied = {"": ABSENT}
        elif kind == "replaced":
            applied = {"": accepted}
        else:
            applied = blocks
        if kind != "waived":
            labeled = category_lines("\n".join(applied.values()))
            if labeled:
                print(
                    "FAIL: Test Data still uses a category label:\n" + "\n".join(labeled),
                    file=sys.stderr,
                )
                return 1
        if current is None or not allows_workbook(current):
            ensure_open(args.register, blocks)
        record(args.register, args.record, accepted)
        if args.cases is None:
            print("FAIL: --cases is required to copy the Test Data", file=sys.stderr)
            return 1
        count = copy_blocks(args.cases, applied)
        store_proposal(args.proposal, proposal, kind, accepted)
        print(f"{kind}: copied Test Data onto {count} cases")
        return 0

    if current is not None and allows_workbook(current):
        print(decision_of(current))
        return 0
    row = ensure_open(args.register, blocks)
    print(str(row.get("question") or ""))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
