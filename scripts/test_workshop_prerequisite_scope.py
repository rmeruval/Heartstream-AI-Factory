#!/usr/bin/env python3
from __future__ import annotations

import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from workshop_prerequisite_scope import (  # noqa: E402
    allowed_scope_ids,
    excerpt_in_source,
    knowledge_base_has_scope,
    validate_module_grain,
    validate_user_story_rows,
)

TRANSCRIPT = (
    "We need to sync the partner record into Customer Engagement before the order is released."
)
MOM = "Decision: sync the partner record into Customer Engagement before order release."
EXCERPT = "sync the partner record into Customer Engagement"

SAMPLE_KB = {
    "scope": {
        "in_scope_objectives": [
            {"id": "OBJ-001", "statement": "Partner lifecycle in CE", "source_path": "x.docx"}
        ],
        "in_scope_modules": [{"id": "MOD-001", "statement": "Sales CE", "source_path": "x.docx"}],
    }
}


class WorkshopPrerequisiteScopeTests(unittest.TestCase):
    def test_allowed_ids(self) -> None:
        self.assertEqual(allowed_scope_ids(SAMPLE_KB), {"OBJ-001", "MOD-001"})

    def test_valid_story(self) -> None:
        rows = [
            {
                "Work Item Type": "User Story",
                "Title 3": "Sync partner",
                "prerequisite_refs": ["OBJ-001"],
                "transcript_locator": "00:12:00",
                "transcript_source_path": "artifacts/intake/t.txt",
            }
        ]
        findings, critical = validate_user_story_rows(rows, SAMPLE_KB)
        self.assertEqual(critical, 0)
        self.assertEqual(findings, [])

    def test_require_mom_fields(self) -> None:
        rows = [
            {
                "Work Item Type": "User Story",
                "Title 3": "Sync partner",
                "prerequisite_refs": ["OBJ-001"],
                "transcript_locator": "00:12:00",
                "transcript_source_path": "artifacts/intake/t.txt",
                "transcript_excerpt": EXCERPT,
            }
        ]
        _, critical = validate_user_story_rows(rows, SAMPLE_KB, require_mom_fields=True)
        self.assertGreater(critical, 0)

        rows[0]["mom_support"] = "corroborated"
        rows[0]["mom_locator"] = "Agenda item 3"
        rows[0]["mom_source_path"] = "artifacts/intake/mom.docx"
        rows[0]["mom_excerpt"] = "sync the partner record into Customer Engagement"
        findings, critical = validate_user_story_rows(
            rows, SAMPLE_KB, require_mom_fields=True
        )
        self.assertEqual(critical, 0, findings)
        self.assertEqual(findings, [])

    def test_silent_mom_keeps_story(self) -> None:
        rows = [
            {
                "Work Item Type": "User Story",
                "Title 3": "Sync partner",
                "prerequisite_refs": ["OBJ-001"],
                "transcript_locator": "00:12:00",
                "transcript_source_path": "artifacts/intake/t.txt",
                "transcript_excerpt": EXCERPT,
                "mom_support": "silent",
                "mom_source_path": "artifacts/intake/mom.docx",
            }
        ]
        findings, critical = validate_user_story_rows(
            rows,
            SAMPLE_KB,
            require_mom_fields=True,
            require_excerpts=True,
            transcript_text=TRANSCRIPT,
            mom_text=MOM,
        )
        self.assertEqual(critical, 0, findings)

    def test_silent_mom_rejects_fake_excerpt(self) -> None:
        rows = [
            {
                "Work Item Type": "User Story",
                "Title 3": "Sync partner",
                "prerequisite_refs": ["OBJ-001"],
                "transcript_locator": "00:12:00",
                "transcript_source_path": "artifacts/intake/t.txt",
                "transcript_excerpt": EXCERPT,
                "mom_support": "silent",
                "mom_source_path": "artifacts/intake/mom.docx",
                "mom_excerpt": "sync the partner record into Customer Engagement",
            }
        ]
        _, critical = validate_user_story_rows(
            rows, SAMPLE_KB, require_mom_fields=True
        )
        self.assertGreater(critical, 0)

    def test_excerpt_must_be_source_span(self) -> None:
        self.assertTrue(excerpt_in_source(EXCERPT, TRANSCRIPT))
        rows = [
            {
                "Work Item Type": "User Story",
                "Title 3": "Sync partner",
                "prerequisite_refs": ["OBJ-001"],
                "transcript_locator": "00:12:00",
                "transcript_source_path": "artifacts/intake/t.txt",
                "transcript_excerpt": "a paraphrased need that never appears in the source",
                "mom_support": "corroborated",
                "mom_locator": "Decision",
                "mom_source_path": "artifacts/intake/mom.docx",
                "mom_excerpt": "Decision: sync the partner record into Customer Engagement",
            }
        ]
        _, critical = validate_user_story_rows(
            rows,
            SAMPLE_KB,
            require_mom_fields=True,
            require_excerpts=True,
            transcript_text=TRANSCRIPT,
            mom_text=MOM,
        )
        self.assertGreater(critical, 0)

    def test_conflict_is_not_a_story_support_value(self) -> None:
        rows = [
            {
                "Work Item Type": "User Story",
                "Title 3": "Sync partner",
                "prerequisite_refs": ["OBJ-001"],
                "transcript_locator": "00:12:00",
                "transcript_source_path": "artifacts/intake/t.txt",
                "transcript_excerpt": EXCERPT,
                "mom_support": "conflict",
                "mom_source_path": "artifacts/intake/mom.docx",
            }
        ]
        _, critical = validate_user_story_rows(
            rows, SAMPLE_KB, require_mom_fields=True
        )
        self.assertGreater(critical, 0)

    def test_reject_bad_ref(self) -> None:
        rows = [
            {
                "Work Item Type": "User Story",
                "prerequisite_refs": ["OBJ-999"],
                "transcript_locator": "00:01:00",
                "transcript_source_path": "t.txt",
            }
        ]
        _, critical = validate_user_story_rows(rows, SAMPLE_KB)
        self.assertGreater(critical, 0)

    def test_kb_must_have_scope(self) -> None:
        self.assertFalse(knowledge_base_has_scope({}))
        self.assertTrue(knowledge_base_has_scope(SAMPLE_KB))

    def test_additional_transcript_excerpts_must_be_spans(self) -> None:
        rows = [
            {
                "Work Item Type": "User Story",
                "Title 3": "Sync partner",
                "prerequisite_refs": ["OBJ-001"],
                "transcript_locator": "00:12:00",
                "transcript_source_path": "artifacts/intake/t.txt",
                "transcript_excerpt": EXCERPT,
                "transcript_excerpts": ["this sentence was never spoken in the workshop"],
            }
        ]
        _, critical = validate_user_story_rows(
            rows, SAMPLE_KB, require_excerpts=True, transcript_text=TRANSCRIPT
        )
        self.assertGreater(critical, 0)

    def test_process_steps_require_modules(self) -> None:
        text = "\n".join(
            [
                "1. Register the source.",
                "2. Map the fields.",
                "3. Load the batch.",
            ]
        )
        objectives_only = {
            "scope": {
                "in_scope_objectives": [{"id": "OBJ-001", "statement": "Ingestion"}],
                "in_scope_modules": [],
            }
        }
        findings, critical = validate_module_grain(objectives_only, text)
        self.assertGreater(critical, 0, findings)
        complete = {
            "scope": {
                "in_scope_objectives": [{"id": "OBJ-001", "statement": "Ingestion"}],
                "in_scope_modules": [
                    {
                        "id": "MOD-001",
                        "statement": "Register the source",
                        "source_path": "x.docx",
                        "source_locator": "slide 2",
                    }
                ],
            }
        }
        findings, critical = validate_module_grain(complete, text)
        self.assertEqual(critical, 0, findings)


if __name__ == "__main__":
    unittest.main()
