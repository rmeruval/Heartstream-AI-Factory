#!/usr/bin/env python3
"""Package approval blocks ADO push until Approve or waive."""
from __future__ import annotations

import csv
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from ado_user_story_csv_layout import render_fit_gap_section  # noqa: E402
import importlib.util

from package_approval import (  # noqa: E402
    allows_push,
    ensure_open,
    record,
    summarize_csv,
)
from reviewer_guidance_summary import assessments_from_csv, build_summary  # noqa: E402

_push_path = ROOT / "scripts" / "push-user-stories-to-ado.py"
_spec = importlib.util.spec_from_file_location("push_user_stories_to_ado", _push_path)
assert _spec is not None and _spec.loader is not None
push_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(push_mod)


def _csv(folder: Path) -> Path:
    path = folder / "stories.csv"
    fit_gap = render_fit_gap_section(
        {
            "classification": "Gap",
            "reasoning": "The sources state the need and do not state a standard capability that covers it.",
            "feasibility": "Low",
            "clarification_required": "Yes",
            "questions": ["Which cited capability covers this need?"],
        }
    )
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["Work Item Type", "Title 3", "Description"],
        )
        writer.writeheader()
        writer.writerow(
            {
                "Work Item Type": "User Story",
                "Title 3": "Approve the campaign",
                "Description": "As a marketer, I need to approve the campaign, so that it can be sent.\n\n" + fit_gap,
            }
        )
    return path


def test_pending_blocks_and_approve_allows_push() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        csv_path = _csv(folder)
        register = folder / "open-dq.json"
        assessments = assessments_from_csv(csv_path)
        summary = summarize_csv(csv_path, assessments)
        _guidance, review_context = build_summary(csv_path=csv_path)
        assert summary["stories"] == 1
        assert summary["review_required"] == 1
        assert "Reviewer Guidance Summary" in review_context
        ensure_open(register, summary, review_context)
        allowed, _message = allows_push(register)
        assert allowed is False
        record(register, "Reject")
        allowed, _message = allows_push(register)
        assert allowed is False
        record(register, "Approve")
        allowed, decision = allows_push(register)
        assert allowed is True
        assert decision == "approved"


def test_push_without_register_exits_before_create() -> None:
    assert push_mod.main(["--xlsx", "missing.xlsx"]) == 2


if __name__ == "__main__":
    test_pending_blocks_and_approve_allows_push()
    test_push_without_register_exits_before_create()
    print("OK")
