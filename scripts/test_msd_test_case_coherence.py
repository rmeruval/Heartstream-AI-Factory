#!/usr/bin/env python3
"""Tests for msd_test_case_coherence heuristics."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from msd_test_case_coherence import check_case_precondition_coherence  # noqa: E402
from msd_test_case_xlsx_layout import load_rulebook  # noqa: E402


def test_flags_update_without_contract_in_preconditions() -> None:
    rulebook = load_rulebook(ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml")
    case = {
        "test_case_id": "TC01-P01",
        "test_type": "Positive",
        "preconditions": "User has access to Contract Management.",
        "test_case_description": "User to update the list price on the active contract.",
        "steps": [
            {"step_number": "TS01", "detailed_test_step": "Open the contract row."},
        ],
    }
    findings = check_case_precondition_coherence(case, rulebook)
    assert any("contract" in f.lower() or "list price" in f.lower() for f in findings)


def test_passes_when_preconditions_establish_contract() -> None:
    rulebook = load_rulebook(ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml")
    case = {
        "test_case_id": "TC01-P01",
        "test_type": "Positive",
        "preconditions": "An active contract exists with list price configured.",
        "test_case_description": "Update the list price on the active contract.",
        "steps": [
            {"step_number": "TS01", "detailed_test_step": "Open the contract row and confirm the price."},
        ],
    }
    findings = check_case_precondition_coherence(case, rulebook)
    assert not findings


def test_flags_approved_status_without_precondition() -> None:
    rulebook = load_rulebook(ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml")
    case = {
        "test_case_id": "TC04-P01",
        "test_type": "Positive",
        "preconditions": "Partner user exists in CRM.",
        "test_case_description": "Set the onboarding status to Approved.",
        "steps": [
            {"step_number": "TS01", "detailed_test_step": "Open the partner form."},
        ],
    }
    findings = check_case_precondition_coherence(case, rulebook)
    assert any("approved" in f.lower() or "onboarding" in f.lower() for f in findings)


def test_two_bs_rows_do_not_fail_a_step_floor() -> None:
    rulebook = load_rulebook(ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml")
    case = {
        "test_case_id": "TC01-P01",
        "test_type": "Positive",
        "preconditions": "An active contract exists.",
        "test_case_description": "Open the contract. Confirm the contract is active.",
        "steps": [
            {"step_number": "TS01", "detailed_test_step": "Open the contract row."},
            {"step_number": "TS02", "detailed_test_step": "Confirm the status field."},
        ],
    }
    findings = check_case_precondition_coherence(case, rulebook)
    assert not any("min_steps_positive" in f for f in findings)


if __name__ == "__main__":
    test_flags_update_without_contract_in_preconditions()
    test_passes_when_preconditions_establish_contract()
    test_flags_approved_status_without_precondition()
    test_two_bs_rows_do_not_fail_a_step_floor()
    print("OK")
