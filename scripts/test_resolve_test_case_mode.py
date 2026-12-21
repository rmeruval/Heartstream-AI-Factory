#!/usr/bin/env python3
"""Regression tests for the Dual-write test-case mode resolver.

Run: python scripts/test_resolve_test_case_mode.py
"""
from __future__ import annotations

import contextlib
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from resolve_test_case_mode import ResolveError, main, resolve  # noqa: E402


def test_dualwrite_flags_resolve() -> None:
    for flag in ("--DualWrite", "--dualwrite"):
        payload = resolve([flag])
        assert payload == {"mode": "DualWrite", "application": "DualWrite", "branch": "dualwrite"}


def test_no_flag_keeps_cited_mode() -> None:
    assert resolve([]) == {"mode": "cited"}


def test_unknown_and_two_flags_exit_2() -> None:
    for flags in (["--CRM"], ["--DualWrite", "--dualwrite"], ["--FNO"]):
        try:
            resolve(flags)
        except ResolveError as exc:
            assert "Registered arguments" in str(exc) or "Unknown mode flag" in str(exc) or "At most one" in str(exc)
        else:
            raise AssertionError(f"expected ResolveError for {flags}")

    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        code = main(["--CRM"])
    assert code == 2
    assert "--CRM" in err.getvalue()


def test_cli_prints_json() -> None:
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = main(["--DualWrite"])
    assert code == 0
    payload = json.loads(out.getvalue())
    assert payload["mode"] == "DualWrite"
    assert payload["application"] == "DualWrite"
    assert payload["branch"] == "dualwrite"

    cited = io.StringIO()
    with contextlib.redirect_stdout(cited):
        code = main([])
    assert code == 0
    assert json.loads(cited.getvalue()) == {"mode": "cited"}


def main_tests() -> int:
    tests = [value for name, value in sorted(globals().items()) if name.startswith("test_") and callable(value)]
    failed = 0
    for test in tests:
        try:
            test()
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"FAIL {test.__name__}: {exc!r}")
        else:
            print(f"PASS {test.__name__}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main_tests())
