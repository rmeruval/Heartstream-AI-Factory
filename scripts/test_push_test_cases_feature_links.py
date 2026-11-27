#!/usr/bin/env python3
"""Feature-link map for a new MSD test-case upload. Does not call Azure DevOps."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_SPEC = importlib.util.spec_from_file_location(
    "push_test_cases_to_ado",
    ROOT / "scripts" / "push-test-cases-to-ado.py",
)
assert _SPEC and _SPEC.loader
_PUSH = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_PUSH)

STORIES = ROOT / "artifacts" / "intake" / "2026-10-20-msd-source-stories.json"
PUSH = ROOT / "artifacts" / "intake" / "2026-10-20-ado-push-result.json"
EXPECTED = {
    "70 - External Analytics Data Ingestion & Unification": 1718,
    "61 - Marketing Research Insights Planning": 1735,
    "54 - Global Marketing Content Activation": 1744,
    "38 - Brand Reputation Campaign Management": 1754,
    "58 - Marketing Asset Governance & Campaign Readiness": 1759,
    "60 - Marketing Strategy & Activation Planning": 1766,
}


def test_positive_and_control_share_the_story() -> None:
    stories = {
        "stories": [
            {
                "title": "Connect the source",
                "business_process": "Connect the source",
                "source_locator": "stories.xlsx#row-3",
                "nearest_feature_title": "70 - External Analytics Data Ingestion & Unification",
            }
        ]
    }
    cases = [
        {"id": "TC01-P01", "business_process": "Connect the source", "source_story_title": "Connect the source"},
        {"id": "TC01-N01", "business_process": "Connect the source", "source_locator": "stories.xlsx#row-3"},
    ]
    push = {
        "created": [
            {"id": 1718, "type": "Feature", "title": "70 - External Analytics Data Ingestion & Unification"},
            {"id": 1801, "type": "User Story", "title": "Connect the source"},
        ]
    }
    links, unlinked = _PUSH.build_feature_links(stories, cases, push)
    expected = {"feature_id": 1718, "user_story_ids": [1801]}
    assert links == {"TC01-P01": expected, "TC01-N01": expected}
    assert unlinked == []


def test_missing_feature_still_links_the_user_story() -> None:
    stories = {
        "stories": [
            {
                "title": "Record the asset",
                "business_process": "Record the asset",
                "nearest_feature_title": "No Feature row",
            }
        ]
    }
    cases = [{"id": "TC03-P01", "source_story_title": "Record the asset"}]
    push = {"created": [{"id": 50, "type": "User Story", "title": "Record the asset"}]}
    links, unlinked = _PUSH.build_feature_links(stories, cases, push)
    assert links == {"TC03-P01": {"feature_id": None, "user_story_ids": [50]}}
    assert unlinked == []


def test_duplicate_story_title_stays_unlinked() -> None:
    stories = {
        "stories": [
            {"title": "Shared", "nearest_feature_title": "Feature A"},
            {"title": "Shared", "nearest_feature_title": "Feature B"},
        ]
    }
    cases = [{"id": "TC02-P01", "source_story_title": "Shared"}]
    push = {
        "created": [
            {"id": 1, "type": "Feature", "title": "Feature A"},
            {"id": 2, "type": "Feature", "title": "Feature B"},
            {"id": 11, "type": "User Story", "title": "Shared"},
            {"id": 12, "type": "User Story", "title": "Shared"},
        ]
    }
    links, unlinked = _PUSH.build_feature_links(stories, cases, push)
    assert links == {}
    assert unlinked == ["TC02-P01"]


def test_reused_feature_is_linked() -> None:
    stories = {
        "stories": [
            {
                "title": "Record the asset",
                "business_process": "Record the asset",
                "nearest_feature_title": "171 - Asset Transaction Management",
            }
        ]
    }
    cases = [{"id": "TC01-P01", "source_story_title": "Record the asset"}]
    push = {
        "created": [
            {"id": 1, "type": "Feature", "title": "171 - Asset Transaction Management"},
            {"id": 50, "type": "User Story", "title": "Record the asset"},
        ],
        "reused": [
            {"id": 2297, "type": "Feature", "title": "171 - Asset Transaction Management"},
            {"id": 2301, "type": "User Story", "title": "Record the asset"},
        ],
    }
    links, unlinked = _PUSH.build_feature_links(stories, cases, push)
    assert links == {"TC01-P01": {"feature_id": 2297, "user_story_ids": [2301]}}
    assert unlinked == []


def test_skipped_story_is_linked() -> None:
    stories = {
        "stories": [
            {
                "title": "Group assets",
                "business_process": "Group assets",
                "nearest_feature_title": "171 - Asset",
            }
        ]
    }
    cases = [{"id": "TC01-P01", "source_story_title": "Group assets"}]
    push = {
        "reused": [{"id": 20, "type": "Feature", "title": "171 - Asset"}],
        "skipped": [{"id": 30, "type": "User Story", "title": "Group assets"}],
        "created": [],
    }
    links, unlinked = _PUSH.build_feature_links(stories, cases, push)
    assert links == {"TC01-P01": {"feature_id": 20, "user_story_ids": [30]}}
    assert unlinked == []


def test_duplicate_title_stays_unlinked() -> None:
    stories = {
        "stories": [
            {
                "title": "Group assets",
                "business_process": "Group assets",
                "nearest_feature_title": "171 - Asset",
            }
        ]
    }
    cases = [{"id": "TC01-P01", "source_story_title": "Group assets"}]
    push = {
        "created": [
            {"id": 21, "type": "Feature", "title": "171 - Asset"},
            {"id": 22, "type": "Feature", "title": "171 - Asset"},
            {"id": 31, "type": "User Story", "title": "Group assets"},
            {"id": 32, "type": "User Story", "title": "Group assets"},
        ]
    }
    links, unlinked = _PUSH.build_feature_links(stories, cases, push)
    assert links == {}
    assert unlinked == ["TC01-P01"]


def test_sibling_stories_are_not_linked_together() -> None:
    stories = {
        "stories": [
            {
                "title": "Record the location",
                "business_process": "Record the location",
                "nearest_feature_title": "171 - Asset Transaction Management",
            },
            {
                "title": "Set the service life",
                "business_process": "Set the service life",
                "nearest_feature_title": "171 - Asset Transaction Management",
            },
        ]
    }
    cases = [
        {"id": "TC01-P01", "source_story_title": "Record the location"},
        {"id": "TC02-P01", "source_story_title": "Set the service life"},
    ]
    push = {
        "created": [
            {"id": 2297, "type": "Feature", "title": "171 - Asset Transaction Management"},
            {"id": 2401, "type": "User Story", "title": "Record the location"},
            {"id": 2402, "type": "User Story", "title": "Set the service life"},
        ]
    }
    links, unlinked = _PUSH.build_feature_links(stories, cases, push)
    assert unlinked == []
    assert links["TC01-P01"] == {"feature_id": 2297, "user_story_ids": [2401]}
    assert links["TC02-P01"] == {"feature_id": 2297, "user_story_ids": [2402]}


def test_one_case_does_not_attach_the_sibling() -> None:
    stories = {
        "stories": [
            {
                "title": "Acquire fixed assets from purchase orders",
                "nearest_feature_title": "171 - Asset Transaction Management",
            },
            {
                "title": "Use one fixed asset process for every entity",
                "nearest_feature_title": "171 - Asset Transaction Management",
            },
        ]
    }
    cases = [{"id": "TC01-P13", "source_story_title": "Acquire fixed assets from purchase orders"}]
    push = {
        "reused": [{"id": 2297, "type": "Feature", "title": "171 - Asset Transaction Management"}],
        "skipped": [{"id": 2299, "type": "User Story", "title": "Acquire fixed assets from purchase orders"}],
        "created": [{"id": 2390, "type": "User Story", "title": "Use one fixed asset process for every entity"}],
    }
    links, unlinked = _PUSH.build_feature_links(stories, cases, push)
    assert unlinked == []
    assert links["TC01-P13"]["feature_id"] == 2297
    assert links["TC01-P13"]["user_story_ids"] == [2299]


def test_recorded_story_titles() -> None:
    if not STORIES.is_file() or not PUSH.is_file():
        return
    stories = json.loads(STORIES.read_text(encoding="utf-8"))
    push = json.loads(PUSH.read_text(encoding="utf-8"))
    cases = []
    for index, story in enumerate(stories.get("stories") or [], start=1):
        title = str(story.get("title") or "").strip()
        if not title:
            continue
        cases.append(
            {
                "id": f"TC{index:02d}-P01",
                "source_story_title": title,
                "source_locator": story.get("source_locator") or "",
            }
        )
    links, unlinked = _PUSH.build_feature_links(stories, cases, push)
    assert len(links) + len(unlinked) == len(cases)
    for case in cases:
        link = links.get(case["id"])
        if link is None:
            continue
        assert len(link["user_story_ids"]) == 1
        feature_title = ""
        for story in stories["stories"]:
            if story.get("title") == case["source_story_title"]:
                feature_title = story.get("nearest_feature_title") or ""
                break
        if feature_title in EXPECTED and link["feature_id"] is not None:
            assert link["feature_id"] == EXPECTED[feature_title]


def main() -> None:
    test_positive_and_control_share_the_story()
    test_missing_feature_still_links_the_user_story()
    test_duplicate_story_title_stays_unlinked()
    test_reused_feature_is_linked()
    test_skipped_story_is_linked()
    test_duplicate_title_stays_unlinked()
    test_sibling_stories_are_not_linked_together()
    test_one_case_does_not_attach_the_sibling()
    test_recorded_story_titles()
    print("OK")


if __name__ == "__main__":
    main()
