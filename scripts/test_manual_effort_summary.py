#!/usr/bin/env python3
"""Tests for manual effort summaries."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from manual_effort_summary import build_summary, format_summary  # noqa: E402


def _register(*items: dict) -> dict:
    return {
        "schema_version": "1.0",
        "command": "/generate-user-stories-from-transcript",
        "run_date": "2026-10-30",
        "register_path": "register.json",
        "items": list(items),
    }


def _clarification(status: str = "answered", answer: str = "MediaValet is the system of record.") -> dict:
    return {
        "id": "DQ-RECON-001",
        "condition": "scope_boundary",
        "blocking": True,
        "status": status,
        "answer": answer,
        "question": "Which repository?",
    }


def _approval(status: str = "answered", answer: str = "Approve") -> dict:
    return {
        "id": "DQ-US-APPROVAL-001",
        "condition": "human_package_approval",
        "blocking": True,
        "status": status,
        "answer": answer,
        "question": "Approve?",
    }


class ManualEffortSummaryTests(unittest.TestCase):
    def test_answered_clarification_and_approve_counts_two_touchpoints(self) -> None:
        summary = build_summary(
            _register(_clarification(), _approval()),
            workflow_status="COMPLETE",
        )
        self.assertEqual(summary["clarification"]["raised"], 1)
        self.assertEqual(summary["clarification"]["answered"], 1)
        self.assertEqual(summary["clarification"]["waived"], 0)
        self.assertEqual(summary["approval"]["decision"], "Approve")
        self.assertEqual(summary["approval"]["status"], "Approved")
        self.assertEqual(summary["human_touchpoints"]["total"], 2)
        self.assertEqual(summary["human_touchpoints"]["review_actions"], 0)
        self.assertEqual(summary["human_touchpoints"]["approval_actions"], 1)
        self.assertEqual(summary["manual_triggers"], ["Generate User Stories"])
        self.assertEqual(summary["workflow_status"], "COMPLETE")
        text = format_summary(summary)
        self.assertIn("Questions Raised: 1", text)
        self.assertIn("Status: Approved", text)
        self.assertIn("Total: 2", text)
        self.assertNotIn("ADO Push", text)

    def test_review_first_is_a_review_action_and_stays_blocked(self) -> None:
        summary = build_summary(
            _register(_clarification(), _approval(status="open", answer="Review First")),
        )
        self.assertEqual(summary["approval"]["decision"], "Review First")
        self.assertEqual(summary["approval"]["status"], "Open")
        self.assertEqual(summary["review"]["status"], "Review First")
        self.assertEqual(summary["human_touchpoints"]["review_actions"], 1)
        self.assertEqual(summary["human_touchpoints"]["approval_actions"], 0)
        self.assertEqual(summary["human_touchpoints"]["total"], 2)
        self.assertEqual(summary["workflow_status"], "BLOCKED")

    def test_waived_clarification_is_not_an_answer(self) -> None:
        summary = build_summary(
            _register(_clarification(status="waived", answer="waived")),
            workflow_status="COMPLETE",
        )
        self.assertEqual(summary["clarification"]["answered"], 0)
        self.assertEqual(summary["clarification"]["waived"], 1)
        self.assertEqual(summary["human_touchpoints"]["clarification_responses"], 1)

    def test_fit_gap_rows_are_not_blocking_clarifications(self) -> None:
        fit_gap = {
            "id": "DQ-FIT-001",
            "condition": "fit_gap_clarification",
            "blocking": False,
            "status": "open",
            "answer": None,
        }
        summary = build_summary(_register(_clarification(), fit_gap), workflow_status="COMPLETE")
        self.assertEqual(summary["clarification"]["raised"], 1)

    def test_prior_review_action_survives_later_approve(self) -> None:
        summary = build_summary(
            _register(_clarification(), _approval()),
            workflow_status="COMPLETE",
            prior={"review_actions": 1, "stories_reviewed": 4},
        )
        self.assertEqual(summary["human_touchpoints"]["review_actions"], 1)
        self.assertEqual(summary["review"]["stories_reviewed"], 4)
        self.assertEqual(summary["human_touchpoints"]["approval_actions"], 1)
        self.assertEqual(summary["human_touchpoints"]["total"], 3)

    def test_cli_writes_markdown(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            register = folder / "open-dq.json"
            register.write_text(json.dumps(_register(_clarification(), _approval())), encoding="utf-8")
            out = folder / "summary.md"
            completed = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "scripts" / "manual_effort_summary.py"),
                    "--register",
                    str(register),
                    "--workflow-status",
                    "COMPLETE",
                    "--out-md",
                    str(out),
                    "--out-json",
                    str(folder / "summary.json"),
                ],
                cwd=ROOT,
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertIn("Manual Effort Summary", out.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
