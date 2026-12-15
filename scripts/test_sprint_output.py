#!/usr/bin/env python3
"""Tests for Sprint output paths and the per-case pack."""
from __future__ import annotations

import csv
import json
import struct
import sys
import tempfile
import unittest
import zlib
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from sprint_output import (  # noqa: E402
    evidence_step_gaps,
    nest_existing,
    pack_cases,
    resolve_feature,
    resolve_story_folder,
    sanitize_feature_name,
    write_evidence,
)


def _write_stories(path: Path, rows: list[tuple[str, str, str, str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["ID", "Work Item Type", "Title 1", "Title 2", "Title 3"])
        writer.writerows(rows)


def _png_bytes() -> bytes:
    def chunk(tag: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(tag + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0)
    raw = b"\x00\xff\x00\x00"
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", zlib.compress(raw))
        + chunk(b"IEND", b"")
    )


class SprintOutputTests(unittest.TestCase):
    def test_sanitize_keeps_readable_stem(self) -> None:
        self.assertEqual(sanitize_feature_name("data (19)"), "data (19)")
        self.assertEqual(sanitize_feature_name('A/B:C*D?'), "A_B_C_D_")

    def test_resolve_uses_feature_title_and_keeps_file_stem(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "Lead_Scoring.csv"
            _write_stories(
                path,
                [
                    ("115273", "Feature", "", "67 - Lead Scoring & Qualification", ""),
                    ("110464", "User Story", "", "", "Capture lead"),
                ],
            )
            result = resolve_feature(input_path=path)
        self.assertTrue(result["ok"])
        self.assertEqual(result["feature"], "67 - Lead Scoring & Qualification")
        self.assertTrue(
            result["feature_dir"].replace("\\", "/").endswith(
                "Sprint_1/67 - Lead Scoring & Qualification"
            )
        )
        self.assertTrue(result["working_dir"].replace("\\", "/").endswith("test_cases/Lead_Scoring"))

    def test_resolve_asks_when_several_feature_titles(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "Lead_Scoring.csv"
            _write_stories(
                path,
                [
                    ("1", "Feature", "", "Feature A", ""),
                    ("2", "Feature", "", "Feature B", ""),
                ],
            )
            result = resolve_feature(input_path=path)
        self.assertFalse(result["ok"])
        self.assertTrue(result["blocking"])
        self.assertEqual(result["condition"], "missing_required_input")
        self.assertIn("Feature A", result["question"])
        self.assertIn("Feature B", result["question"])

    def test_resolve_csv_without_feature_proposes_file_stem(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "Lead_Scoring.csv"
            _write_stories(path, [("110464", "User Story", "", "", "Capture lead")])
            result = resolve_feature(input_path=path)
        self.assertFalse(result["ok"])
        self.assertTrue(result["blocking"])
        self.assertIn("Lead_Scoring", result["question"])
        self.assertIn("Confirm this feature name", result["question"])

    def test_resolve_xlsx_without_feature_proposes_sheet_name(self) -> None:
        from openpyxl import Workbook

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "stories.xlsx"
            book = Workbook()
            sheet = book.active
            sheet.title = "Qualification"
            sheet.append(["ID", "Work Item Type", "Title 1", "Title 2", "Title 3"])
            sheet.append(["110464", "User Story", "", "", "Capture lead"])
            book.save(path)
            book.close()
            result = resolve_feature(input_path=path)
        self.assertFalse(result["ok"])
        self.assertIn("Qualification", result["question"])

    def test_resolve_uses_confirmed_feature_name(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "Lead_Scoring.csv"
            _write_stories(path, [("110464", "User Story", "", "", "Capture lead")])
            result = resolve_feature(input_path=path, feature_name="Confirmed Feature")
        self.assertTrue(result["ok"])
        self.assertEqual(result["feature"], "Confirmed Feature")
        self.assertTrue(result["working_dir"].replace("\\", "/").endswith("test_cases/Lead_Scoring"))

    def test_resolve_asks_for_feature_id(self) -> None:
        result = resolve_feature()
        self.assertFalse(result["ok"])
        self.assertEqual(result["condition"], "missing_required_input")
        self.assertTrue(result["blocking"])
        self.assertEqual(result["question"], "What is the Feature ID?")

    def test_resolve_accepts_feature_id(self) -> None:
        result = resolve_feature(feature_id="116917")
        self.assertTrue(result["ok"])
        self.assertTrue(result["feature_dir"].replace("\\", "/").endswith("Sprint_1/116917"))

    def test_resolve_feature_dir_is_outside_the_factory(self) -> None:
        result = resolve_feature(feature_id="116917")
        feature = Path(result["feature_dir"]).resolve()
        factory = ROOT.resolve()
        self.assertTrue(result["ok"])
        self.assertNotEqual(feature, factory)
        self.assertNotIn(factory, feature.parents)
        self.assertTrue(str(feature).replace("\\", "/").endswith("Sprint_1/116917"))
        self.assertTrue(
            result["process_feature_dir"].replace("\\", "/").endswith("Business_Sub_Process/116917")
        )
        self.assertNotIn(factory, Path(result["process_feature_dir"]).resolve().parents)

    def test_resolve_workbook_reuses_sprint_feature_folder(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            clone = Path(tmp) / "suite"
            workbook = clone / "Sprints" / "Sprint_1" / "data (19)" / "case.xlsx"
            workbook.parent.mkdir(parents=True)
            workbook.write_bytes(b"")
            with patch("sprint_output.content_clone", return_value=clone.resolve()):
                result = resolve_feature(workbook=workbook)
        self.assertTrue(result["ok"])
        self.assertEqual(result["feature"], "data (19)")
        self.assertTrue(result["feature_dir"].replace("\\", "/").endswith("Sprint_1/data (19)"))

    def test_resolve_workbook_in_sprint_root_uses_stem(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            clone = Path(tmp) / "suite"
            workbook = clone / "Sprints" / "Sprint_1" / "loose-case.xlsx"
            workbook.parent.mkdir(parents=True)
            with patch("sprint_output.content_clone", return_value=clone.resolve()):
                result = resolve_feature(workbook=workbook)
            self.assertTrue(result["ok"])
            self.assertEqual(result["feature"], "loose-case")
            self.assertTrue(result["feature_dir"].replace("\\", "/").endswith("Sprint_1/loose-case"))
            self.assertFalse((clone / "Sprints" / "Sprint_1" / "loose-case").exists())

    def test_pack_writes_data_and_checks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cases = root / "cases.json"
            register = root / "open-dq.json"
            cases.write_text(
                json.dumps(
                    {
                        "cases": [
                            {
                                "test_case_id": "TC-116767-001",
                                "user_story_id": "116767",
                                "test_case_title": "116767-AC1 — Verify: open",
                                "test_data": "Topic = HS-TC-1204-OPEN (tester data, not a story fact)",
                                "query_id": "Q-116767-01",
                                "steps": [
                                    {
                                        "step_action": "Open the Opportunities view.",
                                        "step_expected": "All Opportunities is open.",
                                    }
                                ],
                                "comments": "Q-116767-01. The criterion asks for regional variations and does not state them. DQ-TC-APP-001 waived. Operator message: waive.",
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            register.write_text(
                json.dumps(
                    {
                        "items": [
                            {
                                "id": "DQ-TC-DATA-001",
                                "status": "answered",
                                "answer": "Approve",
                                "question": "Approve this PreTest Test Data?\n\nTC-116767-001:\nTopic = HS-TC-1204-OPEN\n\n- Approve\n- Waive",
                            },
                            {
                                "id": "DQ-TC-OOB-001",
                                "status": "open",
                                "scope": "116767",
                                "question": "Which fields are required on the timeline forms? Story 116767 does not name them.",
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            feature = root / "feature"
            pack_cases(cases, register, feature)
            folder = feature / "116767" / "TC-116767-001"
            self.assertFalse((feature / "TC-116767-001").exists())
            self.assertFalse((feature / "116767-AC1 — Verify_ open").exists())
            self.assertFalse((folder / "test-data.md").exists())
            details = (folder / "test-case-details.md").read_text(encoding="utf-8")
            checks = (folder / "manual-checks.md").read_text(encoding="utf-8")
            self.assertIn("# 116767-AC1 — Verify: open", details)
            self.assertIn("Test Case ID: TC-116767-001", details)
            self.assertIn("User Story: 116767", details)
            self.assertIn("2) Test Data: Unique Topic.", details)
            self.assertIn("1. Open the Opportunities view.", details)
            self.assertIn("Expected: All Opportunities is open.", details)
            self.assertNotIn("HS-TC-1204-OPEN", details)
            self.assertNotIn("tester data, not a story fact", details)
            self.assertIn("## Q-116767-01", checks)
            self.assertIn("Question: The criterion asks for regional variations and does not state them.", checks)
            self.assertNotIn("DQ-TC-APP-001 waived", checks)
            self.assertIn("## DQ-TC-DATA-001", checks)
            self.assertIn("Question: Approve this PreTest Test Data?", checks)
            self.assertIn("About this case:\nTopic = HS-TC-1204-OPEN", checks)
            self.assertIn("## DQ-TC-OOB-001", checks)
            self.assertIn("About this case:\nStory 116767", checks)
            self.assertIn("Approve", checks)

    def test_pack_records_absence(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cases = root / "cases.json"
            cases.write_text(
                json.dumps(
                    {"cases": [{"test_case_id": "TC-1-001", "test_case_title": "Quiet case"}]}
                ),
                encoding="utf-8",
            )
            feature = root / "feature"
            pack_cases(cases, None, feature)
            folder = feature / "1" / "TC-1-001"
            checks = (folder / "manual-checks.md").read_text(encoding="utf-8")
            details = (folder / "test-case-details.md").read_text(encoding="utf-8")
            self.assertFalse((folder / "test-data.md").exists())
            self.assertIn("No manual check was recorded.", checks)
            self.assertIn("Not stated in the source.", details)
            self.assertIn("Test Case ID: TC-1-001", details)

    def test_evidence_embeds_and_removes_png(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            image = root / "step-1.png"
            image.write_bytes(_png_bytes())
            manifest = root / "manifest.json"
            manifest.write_text(
                json.dumps(
                    {
                        "cases": [
                            {
                                "test_case_id": "TC-1-001",
                                "title": "Quiet case",
                                "steps": [{"step": 1, "action": "Open the form.", "image": str(image)}],
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            written = write_evidence(manifest, root / "feature")
            self.assertEqual(len(written), 1)
            self.assertTrue(Path(written[0]).is_file())
            case_dir = Path(written[0]).parent
            self.assertEqual(case_dir.name, "TC-1-001")
            self.assertEqual(case_dir.parent.name, "1")
            self.assertFalse(image.exists())
            self.assertTrue((case_dir / "evidence" / "01.png").is_file())

    def test_evidence_requires_one_screenshot_per_executed_step(self) -> None:
        gaps = evidence_step_gaps(
            {"TC-1-001": ["1", "2"]},
            [
                {
                    "test_case_id": "TC-1-001",
                    "steps": [{"step": "1", "action": "Open.", "image": "step-01.png"}],
                }
            ],
        )
        self.assertEqual(gaps, ["TC-1-001: missing screenshot for step 2"])

    def test_evidence_accepts_one_screenshot_per_step_in_order(self) -> None:
        gaps = evidence_step_gaps(
            {"TC-1-001": ["1", "2"]},
            [
                {
                    "test_case_id": "TC-1-001",
                    "steps": [
                        {"step": "1", "action": "Open.", "image": "step-01.png"},
                        {"step": "2", "action": "Save.", "image": "step-02.png"},
                    ],
                }
            ],
        )
        self.assertEqual(gaps, [])

    def test_story_id_that_disagrees_with_the_case_id_is_rejected(self) -> None:
        with self.assertRaises(Exception) as caught:
            resolve_story_folder("TC-116767-001", "999")
        self.assertIn("does not match", str(caught.exception))
        with tempfile.TemporaryDirectory() as tmp:
            feature = Path(tmp)
            cases = feature / "cases.json"
            cases.write_text(
                json.dumps(
                    {
                        "cases": [
                            {
                                "test_case_id": "TC-116767-001",
                                "user_story_id": "999",
                                "test_case_title": "Mismatch",
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            with self.assertRaises(SystemExit) as raised:
                pack_cases(cases, None, feature)
            self.assertIn("does not match", str(raised.exception))
            self.assertFalse((feature / "999" / "TC-116767-001").exists())
            self.assertFalse((feature / "TC-116767-001").exists())

    def test_nest_existing_moves_case_folder_and_rewrites_link(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            feature = root / "Sprint_1" / "US_83027"
            case = feature / "TC-83027-001"
            case.mkdir(parents=True)
            (case / "test-data.md").write_text(
                "Defined in ../prerequisite-test-data.md. This file does not create that record.\n",
                encoding="utf-8",
            )
            (case / "manual-checks.md").write_text("No manual check was recorded.\n", encoding="utf-8")
            (feature / "prerequisite-test-data.md").write_text("# Prerequisite\n", encoding="utf-8")
            (feature / "2026-12-10_TestCases_US_83027.xlsx").write_bytes(b"PK")
            (feature / "~$lock.xlsx").write_bytes(b"lock")
            odd = feature / "TC01-P01"
            odd.mkdir()
            result = nest_existing(root)
            dest = feature / "83027" / "TC-83027-001" / "test-data.md"
            text = dest.read_text(encoding="utf-8")
            self.assertIn(
                "Defined in ../../prerequisite-test-data.md. This file does not create that record.",
                text,
            )
            self.assertNotIn("Defined in ../prerequisite-test-data.md.", text)
            self.assertTrue((feature / "83027" / "TC-83027-001" / "manual-checks.md").is_file())
            self.assertFalse(case.exists())
            self.assertTrue((feature / "prerequisite-test-data.md").is_file())
            self.assertTrue((feature / "2026-12-10_TestCases_US_83027.xlsx").is_file())
            self.assertTrue((feature / "~$lock.xlsx").is_file())
            self.assertTrue(odd.is_dir())
            self.assertEqual(len(result["moved"]), 1)
            self.assertEqual([Path(item).name for item in result["reported"]], ["TC01-P01"])

    def test_nest_existing_refuses_an_existing_destination(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            feature = root / "Sprint_1" / "US_83027"
            case = feature / "TC-83027-001"
            case.mkdir(parents=True)
            (case / "test-data.md").write_text("stay\n", encoding="utf-8")
            (feature / "83027" / "TC-83027-001").mkdir(parents=True)
            with self.assertRaises(SystemExit) as raised:
                nest_existing(root)
            self.assertIn("destination already exists", str(raised.exception))
            self.assertTrue((case / "test-data.md").is_file())


if __name__ == "__main__":
    unittest.main()
