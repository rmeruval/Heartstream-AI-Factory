#!/usr/bin/env python3
"""Tests for automatic workflow metrics."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import workflow_metrics  # noqa: E402


def _clarification() -> dict:
    return {
        "id": "DQ-RECON-001",
        "condition": "scope_boundary",
        "blocking": True,
        "status": "answered",
        "answer": "MediaValet is the system of record.",
        "question": "Which repository?",
    }


def _approval(answer: str = "Review First", status: str = "open") -> dict:
    return {
        "id": "DQ-US-APPROVAL-001",
        "condition": "human_package_approval",
        "blocking": True,
        "status": status,
        "answer": answer,
        "question": "Approve?",
    }


class WorkflowMetricsTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        root = Path(self._tmp.name)
        self._patchers = [
            patch.object(workflow_metrics, "ROOT", root),
            patch.object(workflow_metrics, "METRICS_DIR", root / "artifacts" / "metrics"),
            patch.object(workflow_metrics, "OPEN_RUNS", root / "artifacts" / "metrics" / "open-runs.json"),
        ]
        for patcher in self._patchers:
            patcher.start()

    def tearDown(self) -> None:
        for patcher in self._patchers:
            patcher.stop()
        self._tmp.cleanup()

    def test_tokens_stay_unreported_when_the_payload_has_none(self) -> None:
        started = workflow_metrics.observe_prompt({"prompt": "/generate-user-stories-from-transcript"})
        self.assertIsNotNone(started)
        assert started is not None
        self.assertIsNone(started["prompt_tokens"])
        self.assertIsNone(started["completion_tokens"])
        self.assertIsNone(started["total_tokens"])
        self.assertIsNone(started["model"])
        closed = workflow_metrics.observe_stop({})
        assert closed is not None
        self.assertIsNone(closed["total_tokens"])
        self.assertIsNotNone(closed["ended_at"])
        self.assertGreaterEqual(closed["duration_seconds"], 0)

    def test_reported_usage_is_stored(self) -> None:
        workflow_metrics.observe_prompt(
            {
                "prompt": "Please /generate-test-cases-from-user-stories",
                "model_id": "gpt-5.6",
            }
        )
        closed = workflow_metrics.observe_stop(
            {
                "generation_id": "gen-1",
                "model_id": "gpt-5.6",
                "input_tokens": 100,
                "output_tokens": 40,
                "cache_read_tokens": 80,
            }
        )
        assert closed is not None
        self.assertEqual(closed["model"], "gpt-5.6")
        self.assertEqual(closed["prompt_tokens"], 100)
        self.assertEqual(closed["completion_tokens"], 40)
        self.assertEqual(closed["total_tokens"], 140)
        self.assertEqual(closed["cache_read_tokens"], 80)

    def test_cursor_hook_fields_fill_model_and_tokens(self) -> None:
        started = workflow_metrics.observe_prompt(
            {"prompt": "/generate-user-stories-from-transcript", "model_id": "grok-4.6"}
        )
        assert started is not None
        self.assertEqual(started["model"], "grok-4.6")
        closed = workflow_metrics.observe_stop(
            {
                "model": "cursor-grok-4.6-high-fast",
                "model_id": "grok-4.6",
                "model_params": [{"id": "effort", "value": "high"}],
                "input_tokens": 1180993,
                "output_tokens": 8146,
            }
        )
        assert closed is not None
        self.assertEqual(closed["model"], "cursor-grok-4.6-high-fast")
        self.assertEqual(closed["prompt_tokens"], 1180993)
        self.assertEqual(closed["completion_tokens"], 8146)
        self.assertEqual(closed["total_tokens"], 1189139)
        stored = json.loads((workflow_metrics.ROOT / closed["path"]).read_text(encoding="utf-8"))
        self.assertEqual(stored["model"], "cursor-grok-4.6-high-fast")
        self.assertEqual(stored["prompt_tokens"], 1180993)
        self.assertIsNotNone(stored["total_tokens"])
        markdown = (workflow_metrics.ROOT / closed["path"]).with_suffix(".md").read_text(encoding="utf-8")
        self.assertIn("Model Used: cursor-grok-4.6-high-fast", markdown)
        self.assertIn("Prompt Tokens: 1180993", markdown)
        self.assertIn("Completion Tokens: 8146", markdown)
        self.assertIn("Total Tokens: 1189139", markdown)

    def test_empty_model_does_not_replace_a_saved_model(self) -> None:
        workflow_metrics.observe_prompt(
            {"prompt": "/expand-test-coverage", "model": "kept-model", "input_tokens": 4, "output_tokens": 1}
        )
        closed = workflow_metrics.observe_stop({"model": "", "model_id": None, "input_tokens": 4, "output_tokens": 1})
        assert closed is not None
        self.assertEqual(closed["model"], "kept-model")
        self.assertEqual(closed["prompt_tokens"], 4)
        self.assertEqual(closed["completion_tokens"], 1)
        self.assertEqual(closed["total_tokens"], 5)

    def test_stop_and_response_merge_into_the_same_file(self) -> None:
        started = workflow_metrics.observe_prompt({"prompt": "/process-work-items-csv"})
        assert started is not None
        workflow_metrics.observe_agent_response(
            {"generation_id": "turn-1", "model_id": "composer-2.5", "input_tokens": "20", "output_tokens": "6"}
        )
        closed = workflow_metrics.observe_stop(
            {"generation_id": "turn-1", "model": None, "input_tokens": 20, "output_tokens": 6}
        )
        assert closed is not None
        self.assertEqual(closed["path"], started["path"])
        self.assertEqual(closed["model"], "composer-2.5")
        self.assertEqual(closed["prompt_tokens"], 20)
        self.assertEqual(closed["completion_tokens"], 6)
        self.assertEqual(closed["total_tokens"], 26)
        again = workflow_metrics.observe_agent_response(
            {"generation_id": "turn-2", "input_tokens": 3, "output_tokens": 1}
        )
        assert again is not None
        self.assertEqual(again["path"], started["path"])
        self.assertEqual(again["prompt_tokens"], 23)
        self.assertEqual(again["total_tokens"], 30)
        self.assertEqual(again["model"], "composer-2.5")
        kept = workflow_metrics.observe_agent_response(
            {"generation_id": "turn-3", "model_id": "other-model", "input_tokens": 1, "output_tokens": 1}
        )
        assert kept is not None
        self.assertEqual(kept["model"], "composer-2.5")
        self.assertEqual(kept["prompt_tokens"], 24)
        self.assertEqual(kept["total_tokens"], 32)

    def test_approval_refresh_keeps_usage_on_the_same_file(self) -> None:
        register = Path(self._tmp.name) / "open-dq.json"
        register.write_text(
            json.dumps(
                {
                    "command": "/generate-user-stories-from-transcript",
                    "items": [_clarification(), _approval("Review First", "open")],
                }
            ),
            encoding="utf-8",
        )
        workflow_metrics.observe_prompt({"prompt": "/generate-user-stories-from-transcript"})
        blocked_metrics = workflow_metrics.observe_stop(
            {"model_id": "gpt-5.6", "input_tokens": 11, "output_tokens": 2}
        )
        assert blocked_metrics is not None
        blocked = workflow_metrics.finish_run(kind="command", register=register, workflow_status="BLOCKED")
        assert blocked is not None
        self.assertEqual(blocked["path"], blocked_metrics["path"])
        self.assertEqual(blocked["model"], "gpt-5.6")
        self.assertEqual(blocked["total_tokens"], 13)
        register.write_text(
            json.dumps(
                {
                    "command": "/generate-user-stories-from-transcript",
                    "items": [_clarification(), _approval("Approve", "answered")],
                }
            ),
            encoding="utf-8",
        )
        completed = workflow_metrics.finish_run(kind="command", register=register, workflow_status="COMPLETE")
        assert completed is not None
        self.assertEqual(completed["path"], blocked["path"])
        self.assertEqual(completed["workflow_status"], "COMPLETE")
        self.assertEqual(completed["model"], "gpt-5.6")
        self.assertEqual(completed["prompt_tokens"], 11)
        self.assertEqual(completed["completion_tokens"], 2)
        self.assertEqual(completed["total_tokens"], 13)

    def test_finish_copies_clarification_and_review_counts(self) -> None:
        register = Path(self._tmp.name) / "open-dq.json"
        register.write_text(
            json.dumps(
                {
                    "command": "/generate-user-stories-from-transcript",
                    "items": [_clarification(), _approval()],
                }
            ),
            encoding="utf-8",
        )
        workflow_metrics.start_run("/generate-user-stories-from-transcript")
        closed = workflow_metrics.finish_run(kind="command", register=register, workflow_status="BLOCKED")
        assert closed is not None
        self.assertEqual(closed["blocking_clarifications_raised"], 1)
        self.assertEqual(closed["blocking_clarifications_answered"], 1)
        self.assertEqual(closed["review_actions"], 1)
        self.assertEqual(closed["approval_actions"], 0)
        self.assertEqual(closed["total_human_interventions"], 2)
        self.assertEqual(closed["workflow_status"], "BLOCKED")
        text = Path(workflow_metrics.ROOT / closed["path"]).with_suffix(".md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("Workflow Metrics Summary"))
        self.assertNotIn('\\n', text)
        self.assertIn("Blocking questions raised: 1", text)

    def test_second_finish_keeps_the_original_end(self) -> None:
        workflow_metrics.start_run("/expand-test-coverage")
        first = workflow_metrics.finish_run(kind="command", workflow_status="COMPLETE")
        assert first is not None
        ended = first["ended_at"]
        path = workflow_metrics.ROOT / first["path"]
        record = json.loads(path.read_text(encoding="utf-8"))
        record["ended_at"] = (datetime.now(timezone.utc) - timedelta(hours=2)).replace(microsecond=0).isoformat()
        path.write_text(json.dumps(record), encoding="utf-8")
        runs = [{"path": first["path"], "kind": "command"}]
        workflow_metrics._save_open_runs(runs)
        second = workflow_metrics.finish_run(kind="command")
        assert second is not None
        self.assertEqual(second["ended_at"], record["ended_at"])
        self.assertNotEqual(second["ended_at"], ended)

    def test_unrelated_prompt_does_not_start_a_run(self) -> None:
        self.assertIsNone(workflow_metrics.observe_prompt({"prompt": "review the summary"}))
        self.assertEqual(workflow_metrics._open_runs(), [])

    def test_closed_run_refreshes_to_complete_and_updates_the_audit(self) -> None:
        register = Path(self._tmp.name) / "2026-10-30-v2-open-dq.json"

        def write_register(answer: str, status: str) -> None:
            register.write_text(
                json.dumps(
                    {
                        "command": "/generate-user-stories-from-transcript",
                        "items": [_clarification(), _approval(answer=answer, status=status)],
                    }
                ),
                encoding="utf-8",
            )

        write_register("Review First", "open")
        audit_dir = workflow_metrics.ROOT / "artifacts" / "audit"
        audit_dir.mkdir(parents=True)
        audit = audit_dir / "2026-10-30-orchestrator-agent-generate-user-stories-from-transcript-v2.md"
        audit.write_text("# Audit\n\n## Next command\n\nlater\n", encoding="utf-8")
        workflow_metrics.start_run("/generate-user-stories-from-transcript")
        blocked = workflow_metrics.finish_run(kind="command", register=register, workflow_status="BLOCKED")
        assert blocked is not None
        self.assertEqual(workflow_metrics._open_runs(), [])
        self.assertEqual(blocked["review_actions"], 1)
        write_register("Approve", "answered")
        completed = workflow_metrics.finish_run(
            kind="command",
            register=register,
            workflow_status="COMPLETE",
        )
        assert completed is not None
        self.assertEqual(completed["path"], blocked["path"])
        self.assertEqual(completed["workflow_status"], "COMPLETE")
        self.assertEqual(completed["approval_actions"], 1)
        self.assertEqual(completed["review_actions"], 1)
        self.assertGreaterEqual(completed["duration_seconds"], blocked["duration_seconds"])
        markdown = (workflow_metrics.ROOT / completed["path"]).with_suffix(".md").read_text(encoding="utf-8")
        self.assertTrue(markdown.startswith("Workflow Metrics Summary"))
        self.assertIn("Workflow Status: COMPLETE", markdown)
        audit_text = audit.read_text(encoding="utf-8")
        self.assertIn("## Workflow Metrics Summary", audit_text)
        self.assertIn("Workflow Status: COMPLETE", audit_text)
        self.assertIn("## Next command", audit_text)

    def test_capture_merge_survives_finish_and_refresh(self) -> None:
        raw = {
            "model": "cursor-test-model",
            "model_id": "test-model-id",
            "input_tokens": 5000,
            "output_tokens": 1200,
        }
        register = Path(self._tmp.name) / "open-dq.json"
        register.write_text(
            json.dumps({"command": "/generate-user-stories-from-transcript", "items": []}),
            encoding="utf-8",
        )
        workflow_metrics.observe_prompt({"prompt": "/generate-user-stories-from-transcript"})
        blocked = workflow_metrics.finish_run(kind="command", register=register, workflow_status="BLOCKED")
        assert blocked is not None
        merged = workflow_metrics.apply_hook_usage_from_payload(raw, "stop")
        assert merged is not None
        self.assertEqual(merged["model"], "cursor-test-model")
        self.assertEqual(merged["prompt_tokens"], 5000)
        self.assertEqual(merged["completion_tokens"], 1200)
        self.assertEqual(merged["total_tokens"], 6200)
        completed = workflow_metrics.refresh_latest(register=register, workflow_status="COMPLETE")
        assert completed is not None
        self.assertEqual(completed["path"], blocked["path"])
        self.assertEqual(completed["model"], "cursor-test-model")
        self.assertEqual(completed["prompt_tokens"], 5000)
        stored = json.loads((workflow_metrics.ROOT / completed["path"]).read_text(encoding="utf-8"))
        self.assertIsNotNone(stored["model"])
        self.assertIsNotNone(stored["total_tokens"])

    def test_ado_push_is_its_own_run(self) -> None:
        started = workflow_metrics.observe_shell(
            {"command": "python scripts/push-user-stories-to-ado.py --register artifacts/intake/reg.json"},
            phase="start",
        )
        assert started is not None
        self.assertEqual(started["command"], "ADO Push")
        closed = workflow_metrics.observe_shell({"command": "python scripts/push-user-stories-to-ado.py", "exit_code": 0}, phase="finish")
        assert closed is not None
        self.assertEqual(closed["command"], "ADO Push")
        self.assertIsNotNone(closed["duration_seconds"])


if __name__ == "__main__":
    unittest.main()
