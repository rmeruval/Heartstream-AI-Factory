#!/usr/bin/env python3
from __future__ import annotations

import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from sow_coverage import validate_sow_coverage  # noqa: E402

SOW = [
    {"BPM": "Content Activation", "Workshop": "WS-CE-03", "Annexure ID": 54},
    {"BPM": "Asset Governance", "Workshop": "WS-CE-05", "Annexure ID": 58},
]


def _story(title: str, workshop: str, description: str = "") -> dict:
    return {
        "Work Item Type": "User Story",
        "Title 3": title,
        "Description": description,
        "sow_refs": [workshop],
    }


def _stories_entry(workshop: str, titles: list[str], **extra: object) -> dict:
    entry = {
        "workshop": workshop,
        "disposition": "stories",
        "story_titles": titles,
        "candidates": [
            {"statement": title, "disposition": "story", "story_title": title} for title in titles
        ],
    }
    entry.update(extra)
    return entry


class SowCoverageTests(unittest.TestCase):
    def test_stories_and_exclusion_cover_every_topic(self) -> None:
        ledger = [
            _stories_entry(
                "WS-CE-03",
                ["Configure approved assets"],
                annexure_id=54,
                bpm="Content Activation",
            ),
            {
                "workshop": "WS-CE-05",
                "annexure_id": "58",
                "bpm": "Asset Governance",
                "disposition": "excluded",
                "story_titles": [],
                "exclusion_reason": "not discussed",
                "source_locator": "00:40:00",
                "source_path": "transcript.docx",
            },
        ]
        findings, critical = validate_sow_coverage(
            SOW, ledger, [_story("Configure approved assets", "WS-CE-03")]
        )
        self.assertEqual(critical, 0, findings)

    def test_blank_workshop_uses_annexure_id_as_the_coverage_key(self) -> None:
        catalog = [{"BPM": "B2C orchestration", "Workshop": "", "Annexure ID": "454"}]
        ledger = [
            _stories_entry(
                "454",
                ["Create a case"],
                annexure_id="454",
                bpm="B2C orchestration",
            )
        ]
        findings, critical = validate_sow_coverage(
            catalog, ledger, [_story("Create a case", "454", "Create a case from feedback")]
        )
        self.assertEqual(critical, 0, findings)
        self.assertFalse(any("WS-CE" in item for item in findings))

    def test_missing_topic_fails(self) -> None:
        ledger = [_stories_entry("WS-CE-03", ["Configure approved assets"])]
        _, critical = validate_sow_coverage(
            SOW, ledger, [_story("Configure approved assets", "WS-CE-03")]
        )
        self.assertGreater(critical, 0)

    def test_excluded_topic_cannot_keep_a_story(self) -> None:
        ledger = [
            _stories_entry("WS-CE-03", ["Configure approved assets"]),
            {
                "workshop": "WS-CE-05",
                "disposition": "excluded",
                "exclusion_reason": "not discussed",
                "source_locator": "00:40:00",
                "source_path": "transcript.docx",
            },
        ]
        _, critical = validate_sow_coverage(
            SOW,
            ledger,
            [
                _story("Configure approved assets", "WS-CE-03"),
                _story("Readiness dashboard", "WS-CE-05"),
            ],
        )
        self.assertGreater(critical, 0)

    def test_story_title_must_match_sow_ref(self) -> None:
        ledger = [
            _stories_entry("WS-CE-03", ["Configure approved assets"]),
            {
                "workshop": "WS-CE-05",
                "disposition": "excluded",
                "exclusion_reason": "out of scope",
                "source_locator": "OOS-001",
                "source_path": "prereq.docx",
            },
        ]
        story = _story("Configure approved assets", "WS-CE-03")
        story["sow_refs"] = []
        _, critical = validate_sow_coverage(SOW, ledger, [story])
        self.assertGreater(critical, 0)

    def test_missing_candidate_inventory_fails(self) -> None:
        ledger = [
            {
                "workshop": "WS-CE-03",
                "disposition": "stories",
                "story_titles": ["Configure approved assets"],
            },
            {
                "workshop": "WS-CE-05",
                "disposition": "excluded",
                "exclusion_reason": "not discussed",
                "source_locator": "00:40:00",
                "source_path": "transcript.docx",
            },
        ]
        findings, critical = validate_sow_coverage(
            SOW, ledger, [_story("Configure approved assets", "WS-CE-03")]
        )
        self.assertGreater(critical, 0)
        self.assertTrue(any("candidate inventory" in item for item in findings))

    def test_unauthored_candidate_must_have_a_reason(self) -> None:
        entry = _stories_entry("WS-CE-03", ["Configure approved assets"])
        entry["candidates"].append(
            {
                "statement": "Measure activation performance",
                "disposition": "unauthored",
                "reason": "not_in_transcript",
                "source_locator": "00:22:00",
                "source_path": "transcript.docx",
            }
        )
        ledger = [
            entry,
            {
                "workshop": "WS-CE-05",
                "disposition": "excluded",
                "exclusion_reason": "not discussed",
                "source_locator": "00:40:00",
                "source_path": "transcript.docx",
            },
        ]
        findings, critical = validate_sow_coverage(
            SOW, ledger, [_story("Configure approved assets", "WS-CE-03")]
        )
        self.assertEqual(critical, 0, findings)

    def test_story_filed_under_the_wrong_sow_topic_fails(self) -> None:
        ledger = [
            _stories_entry("WS-CE-03", ["Prepare asset governance readiness"]),
            {
                "workshop": "WS-CE-05",
                "disposition": "excluded",
                "exclusion_reason": "not discussed",
                "source_locator": "00:40:00",
                "source_path": "transcript.docx",
            },
        ]
        story = _story(
            "Prepare asset governance readiness",
            "WS-CE-03",
            "As a marketer, I need to prepare asset governance readiness, so that activation waits for approval.",
        )
        findings, critical = validate_sow_coverage(SOW, ledger, [story])
        self.assertGreater(critical, 0)
        self.assertTrue(any("matches" in item and "WS-CE-05" in item for item in findings))

    def test_fit_gap_section_does_not_change_sow_affinity(self) -> None:
        ledger = [
            _stories_entry("WS-CE-03", ["Send the note"]),
            {
                "workshop": "WS-CE-05",
                "disposition": "excluded",
                "exclusion_reason": "not discussed",
                "source_locator": "00:40:00",
                "source_path": "transcript.docx",
            },
        ]
        story = _story(
            "Send the note",
            "WS-CE-03",
            "As a marketer, I need to send the note, so that the list is current.\n\n"
            "Fit-Gap Assessment\n"
            "------------------\n\n"
            "Potential Classification: Gap\n\n"
            "Reasoning:\n"
            "Support is not confirmed. Asset governance is not a cited capability for this need.\n\n"
            "Feasibility: Low\n\n"
            "Clarification Required: Yes\n\n"
            "Clarification Questions:\n"
            "- Which cited capability covers this need?\n\n"
            "Reviewer Guidance\n"
            "-----------------\n\n"
            "Review Priority:\n"
            "High\n\n"
            "Areas Requiring Attention:\n"
            "- Asset governance readiness is not a cited point for this note.\n\n"
            "Human Validation Required:\n"
            "- Confirm the note does not depend on asset governance.\n\n"
            "Approval Recommendation:\n"
            "Review Required Before Approval\n",
        )
        findings, critical = validate_sow_coverage(SOW, ledger, [story])
        self.assertEqual(critical, 0, findings)

    def test_repeated_workshop_code_is_keyed_by_annexure_id(self) -> None:
        catalog = [
            {"BPM": "Product Release Readiness & Launch Governance", "Workshop": "WS-CE-24", "Annexure ID": "43"},
            {"BPM": "Service Contract Lifecycle Management", "Workshop": "WS-CE-26", "Annexure ID": "447"},
            {
                "BPM": "Service Catalog, Lines, Types & Policy Management",
                "Workshop": "WS-CE-26",
                "Annexure ID": "OOB BPM 8",
            },
        ]
        ledger = [
            _stories_entry(
                "WS-CE-24",
                ["Receive a new product"],
                annexure_id="43",
                bpm="Product Release Readiness & Launch Governance",
            ),
            _stories_entry(
                "447",
                ["Add a product by appendix"],
                annexure_id="447",
                bpm="Service Contract Lifecycle Management",
            ),
            {
                "workshop": "OOB BPM 8",
                "annexure_id": "OOB BPM 8",
                "bpm": "Service Catalog, Lines, Types & Policy Management",
                "disposition": "excluded",
                "exclusion_reason": "not discussed",
                "source_locator": "48:12",
                "source_path": "transcript.txt",
            },
        ]
        findings, critical = validate_sow_coverage(
            catalog,
            ledger,
            [
                _story("Receive a new product", "WS-CE-24"),
                _story("Add a product by appendix", "447"),
            ],
        )
        self.assertEqual(critical, 0, findings)
        self.assertFalse(any("duplicated" in item for item in findings))


if __name__ == "__main__":
    unittest.main()
