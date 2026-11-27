#!/usr/bin/env python3
"""GxP question gate: one DQ per pending story, then Yes, No, or waive."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_PATH = ROOT / "scripts" / "gxp_impact_gate.py"
_spec = importlib.util.spec_from_file_location("gxp_impact_gate", _PATH)
if _spec is None or _spec.loader is None:
    raise RuntimeError(f"cannot load {_PATH}")
gate = importlib.util.module_from_spec(_spec)
sys.modules["gxp_impact_gate"] = gate
_spec.loader.exec_module(gate)

ASK = "What is the GxP impact for this user story? Yes or No."


def _story(title: str, description: str, impact: str = "", reasoning: str = "") -> dict:
    return {
        "Work Item Type": "User Story",
        "Title 3": title,
        "Description": description,
        "GxP Impact": impact,
        "GxP Reasoning": reasoning,
    }


def _pending(title: str, description: str) -> dict:
    return _story(
        title,
        description,
        reasoning=(
            "Pending question: the downstream process. "
            "Question: which process does this record feed?"
        ),
    )


def test_pending_story_opens_one_question_and_a_sure_story_does_not(tmp: Path) -> None:
    rows_path = tmp / "rows.json"
    register = tmp / "open-dq.json"
    sure = _story(
        "Release the batch",
        "As a quality analyst, I need to release the batch, so that only checked stock ships.",
        impact="Yes",
        reasoning=(
            "Yes because the release confirms the batch may ship. "
            "Failure could affect product quality."
        ),
    )
    pending = _pending(
        "Route the case",
        "As a service agent, I need to route the case, so that the right team receives it.",
    )
    rows_path.write_text(json.dumps([sure, pending], indent=2), encoding="utf-8")
    code = gate.main(["--rows-json", str(rows_path), "--register", str(register)])
    assert code == 2
    items = gate.load_items(register)
    gxp = [item for item in items if item.get("condition") == "gxp_impact_decision"]
    assert len(gxp) == 1
    assert gxp[0]["id"] == "DQ-GXP-001"
    assert gxp[0]["scope"] == "Route the case"
    assert gxp[0]["status"] == "open"
    question = gxp[0]["question"]
    assert "Route the case" in question
    assert "As a service agent, I need to route the case" in question
    assert ASK in question
    assert "the downstream process" in question
    assert "which process does this record feed?" in question
    assert "Release the batch" not in question


def test_yes_no_and_waive_write_the_cell_and_why(tmp: Path) -> None:
    rows_path = tmp / "rows.json"
    register = tmp / "open-dq.json"
    rows = [
        _pending("Route the case", "As a service agent, I need to route the case, so that the right team receives it."),
        _pending("Time the reply", "As a planner, I need to time the reply, so that the queue stays current."),
        _pending("Store the note", "As an analyst, I need to store the note, so that the record can be found."),
    ]
    rows_path.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    assert gate.main(["--rows-json", str(rows_path), "--register", str(register)]) == 2
    assert gate.main(
        ["--rows-json", str(rows_path), "--register", str(register), "--record", "DQ-GXP-001 Yes"]
    ) == 2
    assert gate.main(
        ["--rows-json", str(rows_path), "--register", str(register), "--record", "DQ-GXP-002 No"]
    ) == 2
    assert gate.main(
        ["--rows-json", str(rows_path), "--register", str(register), "--record", "DQ-GXP-003 waive"]
    ) == 0
    written = gate.load_rows(rows_path)
    by_title = {row["Title 3"]: row for row in written}
    yes = by_title["Route the case"]
    no = by_title["Time the reply"]
    waived = by_title["Store the note"]
    assert yes["GxP Impact"] == "Yes"
    assert yes["GxP Reasoning"].startswith("Yes because the operator answered Yes.")
    assert "The story As a service agent, I need to route the case, so that the right team receives it." in yes["GxP Reasoning"]
    assert "did not name the downstream process" in yes["GxP Reasoning"]
    assert "Question: which process does this record feed?" in yes["GxP Reasoning"]
    assert no["GxP Impact"] == "No"
    assert no["GxP Reasoning"].startswith("No because the operator answered No.")
    assert "The story As a planner, I need to time the reply, so that the queue stays current." in no["GxP Reasoning"]
    assert "did not name the downstream process" in no["GxP Reasoning"]
    assert waived["GxP Impact"] == "Need Clarification"
    assert waived["GxP Reasoning"].startswith(
        "Need Clarification because the cited text does not name the downstream process."
    )
    assert "waived" not in waived["GxP Reasoning"].lower()
    assert "The story As an analyst, I need to store the note, so that the record can be found." in waived["GxP Reasoning"]
    assert "does not name the downstream process" in waived["GxP Reasoning"]
    assert "Question: which process does this record feed?" in waived["GxP Reasoning"]
    items = gate.load_items(register)
    statuses = {item["id"]: item["status"] for item in items}
    assert statuses == {
        "DQ-GXP-001": "answered",
        "DQ-GXP-002": "answered",
        "DQ-GXP-003": "waived",
    }


def main() -> int:
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        test_pending_story_opens_one_question_and_a_sure_story_does_not(Path(tmp))
    with tempfile.TemporaryDirectory() as tmp:
        test_yes_no_and_waive_write_the_cell_and_why(Path(tmp))
    with tempfile.TemporaryDirectory() as tmp:
        test_full_clause_is_not_wrapped_again(Path(tmp))
    print("gxp_impact_gate tests OK")
    return 0


def test_full_clause_is_not_wrapped_again(tmp: Path) -> None:
    rows_path = tmp / "rows.json"
    register = tmp / "open-dq.json"
    rows = [
        _story(
            "Receive the product",
            "As a service team, I need to receive a product.",
            reasoning=(
                "Pending question: the cited excerpt names the product moving into CRM "
                "and does not name a fault, a warranty, or a complaint. "
                "Question: Is this product record used for a regulated service record?"
            ),
        )
    ]
    rows_path.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    assert gate.main(["--rows-json", str(rows_path), "--register", str(register)]) == 2
    question = gate.load_items(register)[0]["question"]
    assert "The cited excerpt names the product moving into CRM" in question
    assert "does not name the cited excerpt names" not in question
    assert "Is this product record used for a regulated service record?" in question
    assert gate.main(
        ["--rows-json", str(rows_path), "--register", str(register), "--record", "DQ-GXP-001 waive"]
    ) == 0
    reason = gate.load_rows(rows_path)[0]["GxP Reasoning"]
    assert reason.startswith("Need Clarification because the cited excerpt names the product moving into CRM")
    assert "does not name the cited excerpt names" not in reason
    assert "does not name a fault, a warranty, or a complaint" in reason
    assert "waived" not in reason.lower()
    assert "Question: Is this product record used for a regulated service record?" in reason


if __name__ == "__main__":
    raise SystemExit(main())
