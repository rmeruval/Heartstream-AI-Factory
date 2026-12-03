#!/usr/bin/env python3
"""Regression tests for the Playwright application-flag resolver.

Run: python scripts/test_resolve_playwright_application.py
"""
from __future__ import annotations

import contextlib
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from resolve_playwright_application import (  # noqa: E402
    ResolveError,
    application_matches,
    main,
    resolve,
)

CONFIG = ROOT / ".cursor" / "config.yaml"


def _apps() -> dict:
    import yaml

    data = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    return data["playwright_execution"]["applications"]


def test_crm_and_fno_resolve_to_sitemap_hosts() -> None:
    apps = _apps()
    crm = resolve(apps, ["--CRM"])
    assert crm["key"] == "CRM"
    assert crm["url"] == "https://heartstreamworkshop.crm.dynamics.com/"
    assert crm["host"] == "heartstreamworkshop.crm.dynamics.com"
    assert crm["sitemap_skill"].endswith("crm-sitemap-map/SKILL.md")
    assert "Sales Hub" in crm["application_isv_tokens"]
    assert "Sales" in crm["application_isv_tokens"]
    assert "unclicked" not in crm

    fno = resolve(apps, ["--fno"])
    assert fno["key"] == "FNO"
    assert fno["url"] == "https://heartstreamworkshop.operations.dynamics.com/"
    assert fno["host"] == "heartstreamworkshop.operations.dynamics.com"
    assert "Finance and Operations" in fno["application_isv_tokens"]
    assert "unclicked" not in fno


def test_composite_token_matches_fno_and_not_crm() -> None:
    apps = _apps()
    fno_tokens = resolve(apps, ["--FNO"])["application_isv_tokens"]
    crm_tokens = resolve(apps, ["--CRM"])["application_isv_tokens"]
    assert application_matches("Finance and Operations / Excel", fno_tokens)
    assert not application_matches("Finance and Operations / Excel", crm_tokens)
    assert application_matches("Customer Service Hub", crm_tokens)
    assert application_matches("Sales", crm_tokens)
    assert not application_matches("Sales", fno_tokens)
    assert not application_matches("", crm_tokens)
    assert not application_matches("SCM", fno_tokens)


def test_missing_unknown_and_two_flags_exit_2() -> None:
    apps = _apps()
    for flags in ([], ["--SCM"], ["--CRM", "--FNO"]):
        try:
            resolve(apps, flags)
        except ResolveError as exc:
            assert "Registered arguments" in str(exc)
        else:
            raise AssertionError(f"expected ResolveError for {flags}")

    err = io.StringIO()
    with contextlib.redirect_stderr(err):
        code = main(["--config", str(CONFIG), "--SCM"])
    assert code == 2
    assert "--SCM" in err.getvalue()

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = main(["--argument", "--CRM", "--config", str(CONFIG)])
    assert code == 0
    payload = json.loads(out.getvalue())
    assert payload["key"] == "CRM"
    assert "unclicked" not in payload


def main_tests() -> int:
    tests = [
        test_crm_and_fno_resolve_to_sitemap_hosts,
        test_composite_token_matches_fno_and_not_crm,
        test_missing_unknown_and_two_flags_exit_2,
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
    raise SystemExit(main_tests())
