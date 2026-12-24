#!/usr/bin/env python3
"""CRM FDD knowledge-base tests: catalog match, story lookup, and no borrowed feature.

Run: python scripts/test_fdd_knowledge_base.py
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from fdd_knowledge_base import (  # noqa: E402
    catalog_is_current,
    load_catalog,
    load_kb_for_feature,
    lookup,
    match_document,
    passages_for_story,
)
from resolve_design_documents import resolve_stories  # noqa: E402

APPS = {"CRM": ["CRM", "Sales", "Sales Hub"], "FNO": ["Finance and Operations"]}

FEATURES = [
    ("lead", "67 - Lead Scoring & Qualification", "67"),
    ("cs", "140 - Unified Customer Service Operations", "140"),
    ("c360", "142 - Customer 360 & Interaction Timeline", "142"),
    ("contact", "OOB BPM 5 - Contact & Account Management", "OOB_BPM_5"),
    ("handling", "OOB BPM 6 - Case Handling Operating Model", "OOB_BPM_6"),
    ("work", "OOB BPM 7 - Case Work Management", "OOB_BPM_7"),
    ("opp", "OOB BPM 14 - Opportunity to Close Orchestration", "OOB_BPM_14"),
]


def test_catalog_covers_seven_crm_features() -> None:
    catalog = load_catalog()
    codes = {row["feature_code"] for row in catalog["documents"]}
    assert codes == {"67", "140", "142", "OOB_BPM_5", "OOB_BPM_6", "OOB_BPM_7", "OOB_BPM_14"}
    assert catalog_is_current()


def test_feature_titles_match_one_knowledge_base() -> None:
    for _locator, title, code in FEATURES:
        row = match_document(title)
        assert row is not None, title
        assert row["feature_code"] == code
        kb = load_kb_for_feature(title)
        assert kb is not None
        assert kb["feature_code"] == code


def test_unknown_feature_does_not_borrow_an_fdd() -> None:
    assert match_document("Warehouse Transfer") is None
    payload = lookup(feature_title="Warehouse Transfer", story={"id": "1", "title": "Transfer stock"})
    assert payload["matched"] is False
    assert payload["passages"] == []


def test_lead_story_lookup_returns_its_own_section() -> None:
    story = {
        "id": "110464",
        "title": "Capture Complete Lead Inquiry Details for Consistent Qualification",
        "description": "create leads with customer location contact product",
        "acceptance_criteria": "Mandatory fields are checked before qualification.",
        "nearest_feature_title": "67 - Lead Scoring & Qualification",
    }
    kb = load_kb_for_feature(story["nearest_feature_title"])
    assert kb is not None
    passages = passages_for_story(kb, story)
    locators = [item["locator"] for item in passages]
    assert any("110464" in locator for locator in locators)
    text = "\n".join(item["text"] for item in passages)
    assert "Mandatory fields are checked before qualification is allowed." in text
    assert "110465" not in "".join(item["heading"] for item in passages)


def test_customer_360_story_uses_traceability_sections() -> None:
    payload = lookup(
        feature_title="142 - Customer 360 & Interaction Timeline",
        story={
            "id": "119093",
            "title": "Customer 360 View on the Customer/Partner",
            "description": "account view related sub grids filters",
            "acceptance_criteria": "",
        },
        query="account view filtered sales service",
    )
    assert payload["matched"] is True
    headings = [item["heading"] for item in payload["passages"]]
    assert any(heading.startswith("4.1") for heading in headings)
    assert payload["question_answers"]
    assert any("CS360-BR-" in item["text"] or "account view" in item["text"].lower() for item in payload["question_answers"])


def test_bpm6_story_finds_queue_routing_rule() -> None:
    payload = lookup(
        feature_title="OOB BPM 6 - Case Handling Operating Model",
        story={
            "id": "69066",
            "title": "Route Case to Support Queue Based on Category",
            "description": "category-based queue routing",
            "acceptance_criteria": "",
        },
        query="queue routing category",
    )
    assert payload["matched"] is True
    text = "\n".join(item["text"] for item in payload["question_answers"])
    assert "routed automatically to queues based on case category" in text.lower() or "Category-Based Routing" in text


def test_story_lookup_does_not_attach_a_sibling_section() -> None:
    payload = lookup(
        feature_title="140 - Unified Customer Service Operations",
        story={
            "id": "116533",
            "title": "Case 360 Form in Customer Service Agent Workspace",
            "description": "complaint product details interactions",
            "acceptance_criteria": "",
        },
    )
    headings = [item["heading"] for item in payload["passages"]]
    assert any("116533" in heading for heading in headings)
    assert not any("116534" in heading for heading in headings)
    assert not any("116827" in heading for heading in headings)


def test_contact_story_keeps_its_own_account_section() -> None:
    payload = lookup(
        feature_title="OOB BPM 5 - Contact & Account Management",
        story={
            "id": "116761",
            "title": "Authorized Customer Master team users can create direct customer accounts in Dynamics 365.",
            "description": "create direct customer accounts required details",
            "acceptance_criteria": "",
        },
    )
    text = "\n".join(item["text"] for item in payload["passages"])
    assert "A successful save creates a unique account ID." in text
    assert "Potential duplicate accounts are identified" not in text


def test_case_work_extract_keeps_the_merge_prompt_sentence() -> None:
    kb = load_kb_for_feature("OOB BPM 7 - Case Work Management")
    assert kb is not None
    assert "When the system prompts that a potential duplicate exists" in str(kb.get("full_text") or "")
    assert not (kb.get("scan_skipped_lines") or [])


def test_resolver_matches_the_seven_crm_fdds() -> None:
    stories = [
        {
            "source_locator": locator,
            "nearest_feature_title": title,
            "title": title,
            "description": "",
            "area_path": "HeartStream\\CRM",
            "source_path": "stories.json",
        }
        for locator, title, _code in FEATURES
    ]
    index = resolve_stories(stories, ROOT / "inputs" / "design", applications=APPS)
    by_locator = {row["source_locator"]: row for row in index["stories"]}
    fdds = []
    for locator, _title, _code in FEATURES:
        row = by_locator[locator]
        assert row["status"] == "matched", locator
        assert row["fdd"], locator
        fdds.append(row["fdd"])
    assert len(set(fdds)) == 7
    assert not any(item["blocking"] for item in index["findings"])


def main() -> None:
    test_catalog_covers_seven_crm_features()
    test_feature_titles_match_one_knowledge_base()
    test_unknown_feature_does_not_borrow_an_fdd()
    test_lead_story_lookup_returns_its_own_section()
    test_customer_360_story_uses_traceability_sections()
    test_bpm6_story_finds_queue_routing_rule()
    test_story_lookup_does_not_attach_a_sibling_section()
    test_contact_story_keeps_its_own_account_section()
    test_case_work_extract_keeps_the_merge_prompt_sentence()
    test_resolver_matches_the_seven_crm_fdds()
    print("PASS")


if __name__ == "__main__":
    main()
