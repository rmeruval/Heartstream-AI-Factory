#!/usr/bin/env python3
"""Registry profile resolution and companion workbook tests.

Run: python scripts/test_d365_application_profile.py
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from resolve_d365_application_profile import (  # noqa: E402
    ResolveError,
    load_registry,
    main,
    resolve_from_stories,
    resolve_profile,
)
from write_functional_tc_companion import (  # noqa: E402
    consultant_id,
    validate_companion,
    write_companion,
)

REGISTRY = load_registry()


def test_finance_node2() -> None:
    profile = resolve_profile(registry=REGISTRY, area_path=r"Heartstream\Finance\General ledger")
    assert profile["application_key"] == "Finance"
    assert profile["client"] == "Finance and Operations"
    assert profile["content_pull"] == "FNO"
    assert "General Ledger" in profile["modules"]
    assert "Project Management and Accounting" in profile["modules"]
    assert "Senior Microsoft Dynamics 365 Finance Functional Consultant" in profile["generate_roles"]
    assert "Senior D365 Finance QA Lead" in profile["review_roles"]
    sections = {item["section"] for item in profile["validation_pack"]}
    assert "Budgeting and Budget Control" in sections
    assert "Tax Management" in sections
    assert "Credit and Collections" in sections
    assert "Project Management and Accounting" in sections


def test_crm_tokens() -> None:
    for token in ("Sales", "Sales Hub", "Customer Service Hub", "CRM"):
        profile = resolve_profile(registry=REGISTRY, application_isv=token)
        assert profile["application_key"] == "CRM", token
        assert profile["sitemap_skill"].endswith("crm-sitemap-map/SKILL.md")
    profile = resolve_profile(registry=REGISTRY, area_path="Heartstream/CRM/Sales")
    assert "Senior MSD365 CRM test architect" in profile["generate_roles"]
    assert "record status" in profile["validation_pack"][0]["checks"]


def test_scm_stays_in_fno_client() -> None:
    profile = resolve_profile(registry=REGISTRY, area_path=r"Heartstream\SCM\Inventory")
    assert profile["application_key"] == "SCM"
    assert profile["client"] == "Finance and Operations"
    assert profile["content_pull"] == "FNO"
    assert profile["playwright_flag"] == "--FNO"
    assert "Inventory Management" in profile["modules"]
    assert "Demand planning" in profile["modules"]
    roles = profile["generate_roles"]
    assert "D365 Senior Dynamics SCM/Manufacturing Functional consultant" in roles
    assert "QA Manager / D365 F&O Solution architect with testing as the major domain" in roles
    assert "D365 F&O Finance Consultant/SCM/Manufacturing" in roles
    assert "on-hand quantity" in profile["validation_pack"][0]["checks"]


def test_dualwrite_flag_only() -> None:
    profile = resolve_profile(registry=REGISTRY, dual_write=True, area_path=r"Heartstream\Finance\GL")
    assert profile["application_key"] == "DualWrite"
    assert profile["content_pull"] == "DualWrite"
    assert profile["generate_roles"] == ["Senior Microsoft Dynamics 365 Dual-write Integration QA Analyst"]
    try:
        resolve_profile(registry=REGISTRY, application_isv="Dual-write")
    except ResolveError as exc:
        assert exc.condition == "missing_application"
    else:
        raise AssertionError("Dual-write must not resolve from story text")


def test_unresolved_is_missing_application() -> None:
    try:
        resolve_profile(registry=REGISTRY, area_path="Heartstream\\Day2 PLM\\Something")
    except ResolveError as exc:
        assert exc.condition == "missing_application"
    else:
        raise AssertionError("expected missing_application")


def test_finance_and_operations_token_without_scm() -> None:
    profile = resolve_profile(registry=REGISTRY, application_isv="Finance and Operations")
    assert profile["application_key"] == "Finance"


def test_pretest_sales_and_fno() -> None:
    crm = resolve_profile(registry=REGISTRY, pretest="1) Pretest Setup:\nApplication: Sales")
    assert crm["application_key"] == "CRM"
    fno = resolve_profile(registry=REGISTRY, pretest="Application: Finance and Operations")
    assert fno["application_key"] == "Finance"
    cs = resolve_profile(registry=REGISTRY, pretest="Application: Customer Service Hub")
    assert cs["application_key"] == "CRM"


def test_stories_resolve() -> None:
    profile = resolve_from_stories(
        [{"area_path": r"Heartstream\Finance\AP", "title": "Post invoice"}],
        registry=REGISTRY,
    )
    assert profile["application_key"] == "Finance"


def test_cli_json_and_missing() -> None:
    code = main(["--area-path", r"Heartstream\SCM\Warehouse", "--json"])
    assert code == 0
    code = main(["--area-path", "Unknown\\Path", "--json"])
    assert code == 2


def _sample_cases() -> dict:
    return {
        "cases": [
            {
                "test_case_id": "TC-83014-001",
                "user_story_id": "83014",
                "source_story_title": "Post a general journal",
                "test_case_title": "83014-AC1 — Verify: a valid journal posts",
                "d365_module": "General Ledger",
                "business_process": "GeneralJournal",
                "test_type": "Positive",
                "priority": "High",
                "pretest_setup": "1) Pretest Setup:\nApplication: Finance and Operations\n2) Test Data:\nJournal name\n3) Security Role:\nAccountant",
                "navigation_path": "General ledger > Journal entries > General journals",
                "user_role": "Accountant",
                "expected_transaction_status": "Posted",
                "ac_ids": ["AC1"],
                "steps": [
                    {
                        "step_action": "Open General ledger > Journal entries > General journals.",
                        "step_expected": "The General journals page should be displayed.",
                    },
                    {
                        "step_action": "Select Post.",
                        "step_expected": "The journal posting status should be Posted.",
                    },
                ],
            }
        ],
        "meta": {"acceptance_criteria": [{"ac_id": "AC1", "text": "A valid journal posts."}]},
        "gaps": [{"gap_id": "GAP-001", "user_story_id": "83014", "question": "Which journal name?", "status": "open"}],
    }


def test_companion_write_and_validate() -> None:
    registry = REGISTRY
    cid = consultant_id(
        {"d365_module": "General Ledger", "business_process": "GeneralJournal"},
        1,
        registry,
    )
    assert cid == "TCGLGeneralJournal_001"
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        cases_path = folder / "cases.json"
        out_path = folder / "companion.xlsx"
        cases_path.write_text(json.dumps(_sample_cases()), encoding="utf-8")
        write_companion(cases_path, out_path)
        findings = validate_companion(out_path, _sample_cases()["cases"])
        assert findings == [], findings


def test_companion_rejects_generic_expected() -> None:
    payload = _sample_cases()
    payload["cases"][0]["steps"][1]["step_expected"] = "System should display an error."
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        cases_path = folder / "cases.json"
        out_path = folder / "companion.xlsx"
        cases_path.write_text(json.dumps(payload), encoding="utf-8")
        write_companion(cases_path, out_path)
        findings = validate_companion(out_path, payload["cases"])
        assert any("generic expected result" in item for item in findings)


def main_tests() -> int:
    tests = [
        test_finance_node2,
        test_crm_tokens,
        test_scm_stays_in_fno_client,
        test_dualwrite_flag_only,
        test_unresolved_is_missing_application,
        test_finance_and_operations_token_without_scm,
        test_pretest_sales_and_fno,
        test_stories_resolve,
        test_cli_json_and_missing,
        test_companion_write_and_validate,
        test_companion_rejects_generic_expected,
    ]
    failed = 0
    for test in tests:
        try:
            test()
            print(f"PASS {test.__name__}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"FAIL {test.__name__}: {exc}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main_tests())
