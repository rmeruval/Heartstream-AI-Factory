#!/usr/bin/env python3
"""Tests for scripts/open_questions.py and the package approval display gate.

Run: python scripts/test_open_questions.py   (also collected by pytest)
"""
from __future__ import annotations

import csv
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import open_questions as oq  # noqa: E402
import package_approval as pa  # noqa: E402
from ado_user_story_csv_layout import render_fit_gap_section  # noqa: E402

TITLE_A = "Approve the campaign"
TITLE_B = "Route the quote"


def _item(item_id: str, **over) -> dict:
    base = {
        "id": item_id,
        "command": "/generate-user-stories-from-transcript",
        "condition": "uncited_term",
        "blocking": True,
        "owner": "Operator",
        "status": "open",
        "question": f"What decision applies to {item_id}?",
        "answer": None,
        "created_at": "2026-11-15T00:00:00+00:00",
        "resolved_at": None,
        "scope": TITLE_A,
        "source_path": "transcript.txt",
        "source_locator": "Transcript 01:00",
        "raised_by": "orchestrator-agent",
    }
    base.update(over)
    return base


def _register(path: Path, items: list[dict]) -> Path:
    path.write_text(
        json.dumps({"schema_version": "1.0", "command": "/x", "run_date": "2026-11-15",
                    "register_path": str(path), "items": items}, indent=2),
        encoding="utf-8",
    )
    return path


def _rows(path: Path) -> Path:
    path.write_text(json.dumps([
        {"Work Item Type": "User Story", "Title 3": TITLE_A},
        {"Work Item Type": "User Story", "Title 3": TITLE_B},
    ]), encoding="utf-8")
    return path


def _audit(path: Path) -> Path:
    path.write_text("# Audit\n\n## What\nrun\n", encoding="utf-8")
    return path


def _items() -> list[dict]:
    return [
        _item("DQ-US-A-001"),
        _item("DQ-US-B-001", scope=TITLE_B, condition="scope_boundary", blocking=False),
        _item("DQ-GXP-001", condition="gxp_impact_decision", scope=TITLE_B),
        _item("DQ-US-APPROVAL-001", condition="human_package_approval", scope="story package"),
    ]


def test_display_excludes_gxp_and_approval_and_maps_story_ids() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        reg = _register(folder / "2026-11-15-open-dq.json", _items())
        rows = _rows(folder / "rows.json")
        register = oq.load_register(reg)
        stories = oq.load_stories(rows)
        shown = oq.display_rows(register)
        assert [i["id"] for i in shown] == ["DQ-US-A-001", "DQ-US-B-001"]
        text = oq.render_display(register, stories)
        assert "| DQ ID | Story ID | Story Title | Category | Question | Reason Raised | Status |" in text
        assert "| DQ-US-A-001 | US-001 | Approve the campaign |" in text
        assert "| DQ-US-B-001 | US-002 | Route the quote |" in text
        assert "DQ-GXP-001" not in text and "DQ-US-APPROVAL-001" not in text


def test_show_writes_receipt_and_markdown() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        reg = _register(folder / "2026-11-15-open-dq.json", _items())
        out = folder / "open-questions.md"
        assert oq.main(["show", "--register", str(reg), "--rows-json", str(_rows(folder / "r.json")),
                        "--out-md", str(out)]) == 0
        assert "DQ-US-A-001" in out.read_text(encoding="utf-8")
        assert oq.receipt_path(reg).is_file()
        assert oq.undisplayed(reg) == []


def test_resolve_refused_before_display_then_allowed() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        reg = _register(folder / "2026-11-15-open-dq.json", _items())
        assert oq.main(["resolve", "--register", str(reg), "--id", "DQ-US-A-001", "--answer", "Yes"]) == 2
        oq.main(["show", "--register", str(reg)])
        assert oq.main(["resolve", "--register", str(reg), "--id", "DQ-US-A-001", "--answer", "Yes",
                        "--response", "Yes, approved by the client"]) == 0
        row = oq.find_item(oq.load_register(reg), "DQ-US-A-001")
        assert row["status"] == "answered" and row["answer"] == "Yes" and row["resolved_at"]
        assert row["events"][0]["user_response"] == "Yes, approved by the client"


def test_resolve_waive_and_refusals() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        reg = _register(folder / "2026-11-15-open-dq.json", _items())
        oq.main(["show", "--register", str(reg)])
        assert oq.main(["resolve", "--register", str(reg), "--id", "DQ-US-B-001", "--answer", "waive"]) == 0
        assert oq.find_item(oq.load_register(reg), "DQ-US-B-001")["status"] == "waived"
        assert oq.main(["resolve", "--register", str(reg), "--id", "DQ-US-B-001", "--answer", "Yes"]) == 2
        assert oq.main(["resolve", "--register", str(reg), "--id", "DQ-GXP-001", "--answer", "Yes"]) == 2
        assert oq.main(["resolve", "--register", str(reg), "--id", "DQ-US-APPROVAL-001", "--answer", "Yes"]) == 2
        assert oq.main(["resolve", "--register", str(reg), "--id", "DQ-US-A-001", "--answer", "maybe"]) == 2


def test_changed_question_is_undisplayed_again() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        reg = _register(folder / "2026-11-15-open-dq.json", _items())
        oq.main(["show", "--register", str(reg)])
        register = oq.load_register(reg)
        oq.find_item(register, "DQ-US-A-001")["question"] = "A different question?"
        oq.save_register(reg, register)
        assert [i["id"] for i in oq.undisplayed(reg)] == ["DQ-US-A-001"]


def test_audit_replaces_block_idempotently_and_never_creates_file() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        reg = _register(folder / "2026-11-15-open-dq.json", _items())
        audit = _audit(folder / "audit.md")
        oq.main(["show", "--register", str(reg)])
        oq.main(["resolve", "--register", str(reg), "--id", "DQ-US-A-001", "--answer", "No"])
        rows = _rows(folder / "rows.json")
        assert oq.main(["audit", "--register", str(reg), "--audit-md", str(audit), "--rows-json", str(rows)]) == 0
        first = audit.read_text(encoding="utf-8")
        assert oq.LOG_HEADING in first and "| DQ-US-A-001 | US-001 | Approve the campaign |" in first
        assert "Answered" in first and "| No |" in first
        assert "DQ-US-APPROVAL-001 |" not in first, "the approval gate is not an open-question row"
        assert "DQ-GXP-001 |" in first, "GxP rows are open-question rows and belong in the log" 
        assert oq.main(["audit", "--register", str(reg), "--audit-md", str(audit), "--rows-json", str(rows)]) == 0
        assert audit.read_text(encoding="utf-8") == first
        missing = folder / "missing-audit.md"
        assert oq.main(["audit", "--register", str(reg), "--audit-md", str(missing)]) == 1
        assert not missing.exists()


def _csv(folder: Path) -> Path:
    path = folder / "stories.csv"
    fit_gap = render_fit_gap_section({
        "classification": "Gap",
        "reasoning": "The sources state the need and do not state a standard capability that covers it.",
        "feasibility": "Low",
        "clarification_required": "Yes",
        "questions": ["Which cited capability covers this need?"],
    })
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["Work Item Type", "Title 3", "Description"])
        writer.writeheader()
        writer.writerow({
            "Work Item Type": "User Story",
            "Title 3": TITLE_A,
            "Description": "As a marketer, I need to approve the campaign, so that it can be sent.\n\n" + fit_gap,
        })
    return path


def test_package_approval_exit_3_until_displayed() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        reg = _register(folder / "2026-11-15-open-dq.json",
                        [i for i in _items() if i["id"] != "DQ-US-APPROVAL-001"])
        csv_path = _csv(folder)
        rows = _rows(folder / "rows.json")
        args = ["--csv", str(csv_path), "--register", str(reg), "--rows-json", str(rows)]
        assert pa.main(args) == 3
        assert pa.approval_row(pa._load_items(reg)) is None, "no approval row may be opened while undisplayed"
        oq.main(["show", "--register", str(reg), "--rows-json", str(rows)])
        assert pa.main(args) == 2, "displayed: approval is requested, push still blocked"
        approval = pa.approval_row(pa._load_items(reg))
        assert approval is not None and "DQ-US-A-001" in approval["question"]
        oq.main(["resolve", "--register", str(reg), "--id", "DQ-US-A-001", "--answer", "Yes"])
        assert pa.main(args) == 2, "a row resolved after display changes nothing: approval still pending"
        assert pa.main(args + ["--record", "Approve"]) == 0


def main() -> int:
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
    print("open_questions tests OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
