#!/usr/bin/env python3
"""Partner intake questionnaire knowledge-base tests.

Run: python scripts/test_partner_intake_questionnaire_kb.py
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from partner_intake_questionnaire_kb import (  # noqa: E402
    answers_gap,
    conflict_is_open,
    ensure_current,
    load_kb,
    lookup,
    story_matches,
    text_for_story,
)


def test_kb_loads_questions_rules_and_draft_status() -> None:
    assert ensure_current()
    kb = load_kb()
    assert kb is not None
    assert kb["document_status"] == "DRAFT"
    ids = {row["id"] for row in kb["questions"]}
    assert "Q01" in ids
    assert "Q53" in ids
    assert len(kb["questions"]) == 57
    assert len(kb["rules"]) == 27
    assert len(kb["open_items"]) == 5


def test_matching_story_attaches_and_lead_story_does_not() -> None:
    assert story_matches(
        {
            "id": "122834",
            "title": "Case intake form validations, mandatory and show/hide business rules",
            "description": "Partner intake questionnaire on the B2B portal.",
            "acceptance_criteria": "Mandatory fields are checked before submit.",
            "area_path": "Heartstream\\CRM",
        }
    )
    assert not story_matches(
        {
            "id": "110464",
            "title": "Capture inquiry details",
            "description": "As a sales user I want to save a lead.",
            "acceptance_criteria": "Required inquiry details can be entered and saved.",
            "area_path": "Heartstream\\CRM",
        }
    )
    assert not story_matches(
        {
            "id": "120522",
            "title": "Initial queue assignment",
            "description": "Assign the case to the initial queue.",
            "acceptance_criteria": "The case is assigned.",
            "area_path": "Heartstream\\CRM",
        }
    )


def test_lookup_q10_returns_150_character_rule() -> None:
    payload = lookup(
        story={
            "id": "122834",
            "title": "Case intake form validations",
            "description": "Partner intake questionnaire.",
            "acceptance_criteria": "Brief summary length is validated.",
        },
        query="Q10",
    )
    assert payload["matched"] is True
    text = payload["text"]
    assert "Q10" in text
    assert "150" in text


def test_dictionary_conflicts_are_recorded() -> None:
    kb = load_kb()
    assert kb is not None
    by_id = {row["id"]: row for row in kb.get("conflicts") or []}
    assert set(by_id) >= {"QC-001", "QC-002", "QC-003", "QC-004", "QC-005"}
    for conflict_id in ("QC-001", "QC-002", "QC-003", "QC-004", "QC-005"):
        assert by_id[conflict_id]["disposition"] == "RESOLVED_DICTIONARY"
        assert not conflict_is_open(by_id[conflict_id])
        assert by_id[conflict_id].get("governing_fact")
    assert "Maximum 200 characters" in by_id["QC-001"]["governing_fact"]
    assert "Additional Data" in by_id["QC-001"]["governing_fact"]


def test_dictionary_age_list_answers_the_gap() -> None:
    kb = load_kb()
    assert kb is not None
    assert answers_gap(
        kb,
        "Patient age band values are required.",
        "Which Age Category values should the form use?",
    )


def test_dictionary_brief_summary_length_answers_the_gap() -> None:
    kb = load_kb()
    assert kb is not None
    assert answers_gap(
        kb,
        "Brief summary length is validated.",
        "What is the Brief summary maximum length?",
    )
    fact = next(row["governing_fact"] for row in kb["conflicts"] if row["id"] == "QC-001")
    assert "Maximum 200 characters" in fact


def test_dictionary_serial_lookup_answers_the_gap() -> None:
    kb = load_kb()
    assert kb is not None
    assert answers_gap(
        kb,
        "Device serial number is required.",
        "Is the serial number a lookup to Install Base?",
    )


def test_text_for_story_cites_source() -> None:
    kb = load_kb()
    assert kb is not None
    text = text_for_story(
        kb,
        {
            "id": "116523",
            "title": "Show and hide questionnaire sections",
            "description": "Partner intake questionnaire.",
            "acceptance_criteria": "Section 2 is shown when Case type is not Compliment.",
        },
    )
    assert "Partner intake questionnaire source:" in text
    assert "DRAFT" in text


if __name__ == "__main__":
    tests = [
        test_kb_loads_questions_rules_and_draft_status,
        test_matching_story_attaches_and_lead_story_does_not,
        test_lookup_q10_returns_150_character_rule,
        test_dictionary_conflicts_are_recorded,
        test_dictionary_age_list_answers_the_gap,
        test_dictionary_brief_summary_length_answers_the_gap,
        test_dictionary_serial_lookup_answers_the_gap,
        test_text_for_story_cites_source,
    ]
    failed = 0
    for test in tests:
        try:
            test()
            print(f"PASS {test.__name__}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"FAIL {test.__name__}: {exc}")
    raise SystemExit(1 if failed else 0)
