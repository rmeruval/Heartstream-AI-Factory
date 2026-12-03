#!/usr/bin/env python3
"""DQ-TC-DATA-001 copies each approved Test Data block onto that case."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "pretest_data_approval.py"

SHARED = {
    "lines": [
        "Topic = AED Expansion (tester data, not a story fact)",
        "Currency = US Dollar (tester data, not a story fact)",
    ]
}
BLOCK = "\n".join(SHARED["lines"])
PROPOSAL = {
    "cases": [
        {"test_case_id": "TC-83027-001", "lines": ["Topic = AED Expansion (tester data, not a story fact)"]},
        {"test_case_id": "TC-83027-002", "lines": ["Phone = 5550100 (tester data, not a story fact)"]},
    ]
}


def _cases() -> dict:
    pretest = (
        "1) Pretest Setup: Signed in.\n"
        "2) Test Data: Not stated in the source.\n"
        "3) Security Role: Not stated in the source."
    )
    return {
        "cases": [
            {"test_case_id": "TC-83027-001", "pretest_setup": pretest, "test_data": "Not stated in the source."},
            {"test_case_id": "TC-83027-002", "pretest_setup": pretest, "test_data": "Not stated in the source."},
        ]
    }


def _run(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        check=False,
        capture_output=True,
        text=True,
    )


def _section(pretest: str) -> str:
    start = pretest.lower().index("2) test data:")
    end = pretest.lower().index("3) security role:")
    return pretest[start:end]


def test_approve_copies_one_block() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        proposal = folder / "proposal.json"
        register = folder / "register.json"
        cases = folder / "cases.json"
        proposal.write_text(json.dumps(PROPOSAL), encoding="utf-8")
        cases.write_text(json.dumps(_cases()), encoding="utf-8")
        opened = _run(["--proposal", str(proposal), "--register", str(register), "--cases", str(cases)])
        assert opened.returncode == 2, opened.stderr
        assert "AED Expansion" in opened.stdout
        row = json.loads(register.read_text(encoding="utf-8"))["items"][0]
        assert row["id"] == "DQ-TC-DATA-001"
        assert row["status"] == "open"
        recorded = _run(
            [
                "--proposal",
                str(proposal),
                "--register",
                str(register),
                "--cases",
                str(cases),
                "--record",
                "Approve",
            ]
        )
        assert recorded.returncode == 0, recorded.stderr
        saved = json.loads(cases.read_text(encoding="utf-8"))
        first, second = saved["cases"]
        assert "AED Expansion" in first["test_data"]
        assert "5550100" in second["test_data"]
        assert "5550100" not in first["test_data"]
        assert "AED Expansion" in _section(first["pretest_setup"])
        assert "5550100" in _section(second["pretest_setup"])
        assert json.loads(register.read_text(encoding="utf-8"))["items"][0]["status"] == "answered"


def test_replacement_is_verbatim() -> None:
    replacement = "Topic = Heart Monitor (tester data, not a story fact)"
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        proposal = folder / "proposal.json"
        register = folder / "register.json"
        cases = folder / "cases.json"
        proposal.write_text(json.dumps(SHARED), encoding="utf-8")
        cases.write_text(json.dumps(_cases()), encoding="utf-8")
        recorded = _run(
            [
                "--proposal",
                str(proposal),
                "--register",
                str(register),
                "--cases",
                str(cases),
                "--record",
                replacement,
            ]
        )
        assert recorded.returncode == 0, recorded.stderr
        saved = json.loads(cases.read_text(encoding="utf-8"))
        assert saved["cases"][0]["test_data"] == replacement
        assert saved["cases"][1]["test_data"] == replacement
        assert "AED Expansion" not in saved["cases"][0]["test_data"]
        row = json.loads(register.read_text(encoding="utf-8"))["items"][0]
        assert row["answer"] == replacement


def test_waive_leaves_test_data_unstated() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        proposal = folder / "proposal.json"
        register = folder / "register.json"
        cases = folder / "cases.json"
        proposal.write_text(json.dumps(PROPOSAL), encoding="utf-8")
        cases.write_text(json.dumps(_cases()), encoding="utf-8")
        recorded = _run(
            [
                "--proposal",
                str(proposal),
                "--register",
                str(register),
                "--cases",
                str(cases),
                "--record",
                "Waive",
            ]
        )
        assert recorded.returncode == 0, recorded.stderr
        saved = json.loads(cases.read_text(encoding="utf-8"))
        for case in saved["cases"]:
            assert case["test_data"] == "Not stated in the source."
            assert "AED Expansion" not in case["pretest_setup"]
        assert json.loads(register.read_text(encoding="utf-8"))["items"][0]["status"] == "waived"


def test_category_label_is_not_copied() -> None:
    labeled = {
        "lines": ["Topic = Workshop opportunity topic (tester data, not a story fact)"]
    }
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        proposal = folder / "proposal.json"
        register = folder / "register.json"
        cases = folder / "cases.json"
        proposal.write_text(json.dumps(labeled), encoding="utf-8")
        cases.write_text(json.dumps(_cases()), encoding="utf-8")
        recorded = _run(
            [
                "--proposal",
                str(proposal),
                "--register",
                str(register),
                "--cases",
                str(cases),
                "--record",
                "Approve",
            ]
        )
        assert recorded.returncode == 1
        assert "category label" in recorded.stderr
        saved = json.loads(cases.read_text(encoding="utf-8"))
        assert "Workshop opportunity topic" not in saved["cases"][0]["test_data"]


def main() -> int:
    tests = [
        test_approve_copies_one_block,
        test_replacement_is_verbatim,
        test_waive_leaves_test_data_unstated,
        test_category_label_is_not_copied,
    ]
    failed = 0
    for fn in tests:
        try:
            fn()
            print(f"PASS {fn.__name__}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"FAIL {fn.__name__}: {exc}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
