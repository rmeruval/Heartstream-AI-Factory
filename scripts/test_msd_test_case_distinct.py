#!/usr/bin/env python3
"""Tests for distinct-outcome checks. Synthetic cases only."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from msd_test_case_distinct import check_cases_distinct  # noqa: E402
from msd_test_case_xlsx_layout import load_rulebook  # noqa: E402

RULEBOOK = load_rulebook(ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml")


def _case(
    case_id: str,
    title: str,
    expected: str,
    test_type: str,
    locator: str | None = None,
) -> dict:
    case = {
        "scenario_id": 1,
        "test_case_id": case_id,
        "test_case_title": title,
        "test_type": test_type,
        "steps": [
            {
                "detailed_test_step": "Open the record named in the story.",
                "expected_result": expected,
            }
        ],
    }
    if locator:
        case["provenance"] = {"source_path": "synthetic.xlsx", "source_locator": locator}
    return case


def test_duplicate_title_fails() -> None:
    cases = [
        _case("TC01-P01", "Unify duplicate customer masters", "The hospital profile shows one sold-to.", "Positive"),
        _case("TC01-P02", "Unify duplicate customer masters", "Ship-to addresses stay on that sold-to.", "Positive"),
    ]
    findings = check_cases_distinct(cases, RULEBOOK)
    assert any("duplicate test case title" in finding for finding in findings), findings


def test_shared_expected_sentence_fails() -> None:
    sentence = "The in-use customer number is not deleted."
    cases = [
        _case("TC01-P01", "Narrow duplicate customer masters", sentence, "Positive"),
        _case("TC01-N01", "Keep a customer number that can still receive a purchase order", sentence, "Negative / Control"),
    ]
    findings = check_cases_distinct(cases, RULEBOOK)
    assert any("shared expected-result sentence" in finding for finding in findings), findings


def test_positive_restates_exception_title_fails() -> None:
    cases = [
        _case(
            "TC01-P01",
            "Unify duplicate customer masters before migration",
            "Customer numbers the business still needs are not deleted.",
            "Positive",
        ),
        _case(
            "TC01-N01",
            "Do not delete a customer number still needed for a purchase order",
            "The customer number is not deleted.",
            "Negative / Control",
        ),
    ]
    findings = check_cases_distinct(cases, RULEBOOK)
    assert any("repeat the exception outcome" in finding for finding in findings), findings


def test_distinct_outcomes_pass() -> None:
    cases = [
        _case(
            "TC05-P01",
            "Approve campaign readiness without a promotion",
            "The marketing leader approves the campaign. Finance is not required.",
            "Positive",
        ),
        _case(
            "TC05-P02",
            "Include finance when the campaign has a promotion",
            "Finance approves the buy five get one promotion.",
            "Positive",
        ),
    ]
    findings = check_cases_distinct(cases, RULEBOOK)
    assert findings == [], findings


def test_control_stated_only_on_exception_passes() -> None:
    cases = [
        _case(
            "TC02-P01",
            "Send a satisfaction survey after each direct sale",
            "The survey responses stay available for planning.",
            "Positive",
        ),
        _case(
            "TC02-N01",
            "Do not share an unvalidated field note as an approved claim",
            "The note cannot be shared as a claim.",
            "Negative / Control",
        ),
    ]
    findings = check_cases_distinct(cases, RULEBOOK)
    assert findings == [], findings


def test_equal_source_locators_fail() -> None:
    cases = [
        _case(
            "TC01-P01",
            "Show the account analytics profile",
            "The account profile lists linked contacts.",
            "Positive",
            "row-15, row-16",
        ),
        _case(
            "TC01-N01",
            "Represent the subsidiary as its own customer",
            "The subsidiary remains its own customer.",
            "Negative / Control",
            "row-16, row-15",
        ),
    ]
    findings = check_cases_distinct(cases, RULEBOOK)
    assert any("same source_locator set" in finding for finding in findings), findings


def test_shared_entity_words_pass() -> None:
    cases = [
        _case(
            "TC01-P01",
            "Direct sale from lead through cash",
            "The approved quotation is locked and the customer order is released.",
            "Positive",
        ),
        _case(
            "TC01-N01",
            "Credit hold blocks order release",
            "The quote stays on credit hold and the order is not released.",
            "Negative / Control",
        ),
    ]
    findings = check_cases_distinct(cases, RULEBOOK)
    assert findings == [], findings


def test_different_source_locators_pass() -> None:
    cases = [
        _case(
            "TC01-P01",
            "Show the account analytics profile",
            "The account profile lists linked contacts.",
            "Positive",
            "row-15",
        ),
        _case(
            "TC01-N01",
            "Represent the subsidiary as its own customer",
            "The subsidiary remains its own customer.",
            "Negative / Control",
            "row-17",
        ),
    ]
    findings = check_cases_distinct(cases, RULEBOOK)
    assert findings == [], findings


if __name__ == "__main__":
    test_duplicate_title_fails()
    test_shared_expected_sentence_fails()
    test_positive_restates_exception_title_fails()
    test_distinct_outcomes_pass()
    test_control_stated_only_on_exception_passes()
    test_shared_entity_words_pass()
    test_equal_source_locators_fail()
    test_different_source_locators_pass()
    print("OK")
