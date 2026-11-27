#!/usr/bin/env python3
"""Tests for scripts/open-dq-gate.py. Validator wiring is covered by test_open_dq_validator_gate.py."""
from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_GATE = ROOT / "scripts" / "open-dq-gate.py"
_spec = importlib.util.spec_from_file_location("open_dq_gate", _GATE)
if _spec is None or _spec.loader is None:
    raise RuntimeError(f"cannot load {_GATE}")
_gate = importlib.util.module_from_spec(_spec)
sys.modules["open_dq_gate"] = _gate
_spec.loader.exec_module(_gate)

RegisterError = _gate.RegisterError
evaluate_register = _gate.evaluate_register
exit_code = _gate.exit_code
main = _gate.main


def _item(**overrides: object) -> dict:
    item = {
        "id": "DQ-MSDTC-001",
        "command": "/generate-test-cases-from-user-stories",
        "condition": "missing_application",
        "blocking": True,
        "owner": "Operator",
        "status": "open",
        "question": "Which application should TC02-P01 use? The stories cite none.",
        "answer": None,
        "created_at": "2026-10-26T12:00:00+05:30",
        "resolved_at": None,
        "scope": "group:70-campaign-setup",
        "source_path": "artifacts/intake/2026-10-26-user-stories.xlsx",
        "source_locator": "user-stories.xlsx#row-25",
        "raised_by": "msd-test-case-extractor",
    }
    item.update(overrides)
    return item


def _write(directory: Path, items: list[dict], name: str = "open-dq.json") -> Path:
    path = directory / name
    payload = {
        "schema_version": "1.0",
        "command": "/generate-test-cases-from-user-stories",
        "run_date": "2026-10-26",
        "register_path": str(path),
        "items": items,
    }
    path.write_text(json.dumps(payload), encoding="utf-8")
    return path


def test_open_blocking_exits_2() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        path = _write(Path(tmp), [_item()])
        result = evaluate_register(path, require_register=True)
        assert exit_code(result) == 2
        assert result["open_dq_gate"] == "FAIL"
        assert result["open_blocking_ids"] == ["DQ-MSDTC-001"]
        assert result["questions"] == [
            "Which application should TC02-P01 use? The stories cite none."
        ]
        assert main(["--register", str(path)]) == 2


def test_answered_blocking_exits_0() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        path = _write(
            Path(tmp),
            [
                _item(
                    status="answered",
                    answer="Customer Insights",
                    resolved_at="2026-10-26T13:00:00+05:30",
                )
            ],
        )
        result = evaluate_register(path, require_register=True)
        assert exit_code(result) == 0
        assert result["open_blocking_ids"] == []


def test_waived_blocking_exits_0() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        path = _write(
            Path(tmp),
            [
                _item(
                    status="waived",
                    answer="Accept Microsoft Dynamics for TC02-P01",
                    resolved_at="2026-10-26T13:00:00+05:30",
                )
            ],
        )
        result = evaluate_register(path, require_register=True)
        assert exit_code(result) == 0
        assert result["open_dq_gate"] == "PASS"


def test_open_non_blocking_does_not_fail() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        path = _write(
            Path(tmp),
            [
                _item(
                    id="DQ-MSDTC-E2E-DEPTH",
                    condition="missing_exception_evidence",
                    blocking=False,
                    question="No exception evidence was cited for this group.",
                )
            ],
        )
        result = evaluate_register(path, require_register=True)
        assert exit_code(result) == 0
        assert result["open_dq_gate"] == "PASS"
        assert result["open_non_blocking_ids"] == ["DQ-MSDTC-E2E-DEPTH"]
        assert result["questions"] == []


def test_open_blocking_fails_even_when_a_non_blocking_row_is_present() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        path = _write(
            Path(tmp),
            [
                _item(),
                _item(
                    id="DQ-OPT-001",
                    condition="missing_optional_input",
                    blocking=False,
                    question="No clarification file was supplied.",
                    scope="run",
                ),
            ],
        )
        result = evaluate_register(path, require_register=True)
        assert exit_code(result) == 2
        assert result["open_blocking_ids"] == ["DQ-MSDTC-001"]
        assert result["open_non_blocking_ids"] == ["DQ-OPT-001"]


def test_answered_without_answer_or_resolved_at_stays_blocking() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        missing_answer = _write(
            Path(tmp),
            [_item(status="answered", answer="", resolved_at="2026-10-26T13:00:00+05:30")],
            name="no-answer.json",
        )
        missing_time = _write(
            Path(tmp),
            [_item(status="waived", answer="Accept Microsoft Dynamics", resolved_at=None)],
            name="no-time.json",
        )
        assert exit_code(evaluate_register(missing_answer, require_register=True)) == 2
        assert exit_code(evaluate_register(missing_time, require_register=True)) == 2


def test_status_open_is_unresolved_even_if_answer_is_filled() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        path = _write(
            Path(tmp),
            [_item(answer="Customer Insights", resolved_at="2026-10-26T13:00:00+05:30")],
        )
        result = evaluate_register(path, require_register=True)
        assert exit_code(result) == 2
        assert result["open_blocking_ids"] == ["DQ-MSDTC-001"]


def test_missing_register() -> None:
    missing = Path(tempfile.gettempdir()) / "heartstream-open-dq-missing.json"
    if missing.exists():
        missing.unlink()
    required = evaluate_register(missing, require_register=True)
    assert exit_code(required) == 2
    assert required["reason"] == "missing_register"
    assert main(["--register", str(missing), "--require-register"]) == 2

    optional = evaluate_register(missing, require_register=False)
    assert exit_code(optional) == 0
    assert optional["reason"] == "register_not_required"
    assert main(["--register", str(missing), "--no-require-register"]) == 0


def test_empty_items_pass() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        path = _write(Path(tmp), [])
        result = evaluate_register(path, require_register=True)
        assert exit_code(result) == 0
        assert result["open_blocking_ids"] == []


def test_malformed_register_exits_1() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        bad = Path(tmp) / "bad.json"
        bad.write_text("{", encoding="utf-8")
        try:
            evaluate_register(bad, require_register=True)
        except RegisterError:
            pass
        else:
            raise AssertionError("expected RegisterError")
        assert main(["--register", str(bad)]) == 1

        incomplete = Path(tmp) / "incomplete.json"
        incomplete.write_text(json.dumps({"schema_version": "1.0", "items": []}), encoding="utf-8")
        assert main(["--register", str(incomplete)]) == 1


def test_schema_file_lists_status_and_required_fields() -> None:
    schema = json.loads(
        (ROOT / ".cursor" / "templates" / "open-dq-register.schema.json").read_text(encoding="utf-8")
    )
    item = schema["$defs"]["item"]
    assert item["properties"]["status"]["enum"] == ["open", "answered", "waived"]
    for field in (
        "id",
        "command",
        "condition",
        "blocking",
        "owner",
        "status",
        "question",
        "answer",
        "created_at",
        "resolved_at",
    ):
        assert field in item["required"]
    assert "missing_application" in item["properties"]["condition"]["enum"]
    assert "missing_exception_evidence" in item["properties"]["condition"]["enum"]
    assert "scope_boundary" in item["properties"]["condition"]["enum"]
    assert "uncited_term" in item["properties"]["condition"]["enum"]


if __name__ == "__main__":
    test_open_blocking_exits_2()
    test_answered_blocking_exits_0()
    test_waived_blocking_exits_0()
    test_open_non_blocking_does_not_fail()
    test_open_blocking_fails_even_when_a_non_blocking_row_is_present()
    test_answered_without_answer_or_resolved_at_stays_blocking()
    test_status_open_is_unresolved_even_if_answer_is_filled()
    test_missing_register()
    test_empty_items_pass()
    test_malformed_register_exits_1()
    test_schema_file_lists_status_and_required_fields()
    print("OK")
