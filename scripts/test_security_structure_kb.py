#!/usr/bin/env python3
"""CRM security-structure knowledge-base tests.

Run: python scripts/test_security_structure_kb.py
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from security_structure_kb import (  # noqa: E402
    VISIBLE_SHEETS,
    ensure_current,
    load_kb,
    lookup,
    match_personas,
    settled_security_role,
    story_is_crm,
    text_for_story,
    waiver_is_current,
)


def test_kb_loads_personas_and_draft_status() -> None:
    assert ensure_current()
    kb = load_kb()
    assert kb is not None
    assert kb["document_status"] == "Draft"
    assert kb.get("visible_sheets_only") is True
    assert kb.get("sheets_used") == list(VISIBLE_SHEETS)
    names = {row["persona"] for row in kb["personas"]}
    assert "Sales Leader" in names
    assert "Inside Sales Representative" in names
    assert "District Manager" in names
    assert "Strategic Account Manager" in names
    assert "Partner Account Manager" in names
    assert "Corporate Account Manager" not in names
    hidden = set(kb.get("sheets_hidden") or [])
    assert "Personas Identified" in hidden
    assert "v2 Open Points" in hidden
    assert all(row.get("sheet") != "Personas Identified" for row in kb["personas"])
    assert all(row.get("sheet") != "v2 Open Points" for row in kb.get("open_points") or [])
    assert all(row.get("version") == "v2" for row in kb.get("privileges") or [])


def test_sales_leader_maps_to_sales_manager() -> None:
    kb = load_kb()
    assert kb is not None
    assert settled_security_role(kb, "Sales Leader") == "Sales Manager – OOB"


def test_partner_account_manager_role_is_settled_on_visible_sheet() -> None:
    kb = load_kb()
    assert kb is not None
    assert settled_security_role(kb, "Partner Account Manager") == "Partner Account Manager – Custom"
    record = next(row for row in kb["personas"] if row["persona"] == "Partner Account Manager")
    assert record["role_conflict"] is False
    assert record["sheet"] == "v2 Personas"


def test_commercial_operations_role_stays_unsettled() -> None:
    kb = load_kb()
    assert kb is not None
    assert settled_security_role(kb, "Commercial Operations") == ""


def test_lookup_sales_leader_lead_returns_cited_privileges() -> None:
    payload = lookup(
        story={
            "id": "110473",
            "title": "Restrict Lead Access",
            "description": "As a sales leader, I want lead visibility controlled by BU and role.",
            "acceptance_criteria": "Sales Leader can view leads in the region.",
            "area_path": "Heartstream\\CRM",
        }
    )
    assert payload["matched"] is True
    assert any(row["persona"] == "Sales Leader" for row in payload["personas"])
    assert any(row["entity"] == "Lead" and row["persona"] == "Sales Leader" for row in payload["privileges"])
    assert "Sales Manager" in payload["text"]
    assert "Personas Identified" not in payload["text"]
    assert "v1 security role" not in payload["text"]


def test_story_text_does_not_pick_a_conflicted_depth() -> None:
    kb = load_kb()
    assert kb is not None
    text = text_for_story(
        kb,
        {
            "title": "District Manager edits an account",
            "description": "As a District Manager, I want to update an account.",
            "acceptance_criteria": "",
        },
    )
    assert "District Manager" in text
    assert "Conflict:" in text
    assert "Account Write" in text
    assert waiver_is_current(kb) is True
    assert "operator waived" in text.lower()
    assert "stays unpicked" in text


def test_waiver_does_not_settle_commercial_operations() -> None:
    kb = load_kb()
    assert kb is not None
    assert waiver_is_current(kb) is True
    assert settled_security_role(kb, "Commercial Operations") == ""
    assert settled_security_role(kb, "Order Management") == ""


def test_finance_story_is_not_crm() -> None:
    assert story_is_crm({"area_path": "Heartstream\\Finance", "title": "Post a journal"}) is False
    assert story_is_crm({"area_path": "Heartstream\\CRM", "title": "Create a lead"}) is True


def test_match_personas_keeps_inside_sales() -> None:
    found = match_personas("As an Inside Sales user, I want duplicate lead creation restricted.")
    assert "Inside Sales Representative" in found


def test_customer_service_manager_is_not_service_manager() -> None:
    found = match_personas("As a Customer Service Manager, I want to view a case.")
    assert found == ["Customer Service Manager"]
    kb = load_kb()
    assert kb is not None
    assert settled_security_role(kb, "Customer Service Manager") == "Customer Service Manager – OOB"
    assert settled_security_role(kb, "Service Manager") == "Service Manager – Custom"
    record = next(row for row in kb["personas"] if row["persona"] == "Service Manager")
    assert record["raw_persona"].startswith("Service Manager")
    assert record["sheet"] == "v2 Personas"


if __name__ == "__main__":
    tests = [
        test_kb_loads_personas_and_draft_status,
        test_sales_leader_maps_to_sales_manager,
        test_partner_account_manager_role_is_settled_on_visible_sheet,
        test_commercial_operations_role_stays_unsettled,
        test_lookup_sales_leader_lead_returns_cited_privileges,
        test_story_text_does_not_pick_a_conflicted_depth,
        test_waiver_does_not_settle_commercial_operations,
        test_finance_story_is_not_crm,
        test_match_personas_keeps_inside_sales,
        test_customer_service_manager_is_not_service_manager,
    ]
    for test in tests:
        test()
        print(f"PASS {test.__name__}")
    print(f"{len(tests)} passed")
