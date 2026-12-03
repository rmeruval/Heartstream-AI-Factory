#!/usr/bin/env python3
"""Grouping, step-XML, and approval-gate tests. No network and no token."""
from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys_path = str(ROOT / "scripts")
if sys_path not in sys.path:
    sys.path.insert(0, sys_path)
from test_case_approval import allows_push, prepare, record  # noqa: E402

SPEC = importlib.util.spec_from_file_location(
    "push_test_cases_to_ado",
    ROOT / "scripts" / "push-test-cases-to-ado.py",
)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


class PushTestCasesTest(unittest.TestCase):
    def test_groups_steps_under_one_case(self) -> None:
        rows = [
            {
                "Test Case ID": "TC01-P01",
                "Test Case Title": "Connect CRM",
                "Step #": "2",
                "Detailed Test Step": "Refresh the source",
                "Expected Result": "Accounts appear",
                "Preconditions": "A CRM connection exists",
            },
            {
                "Test Case ID": "TC01-P01",
                "Test Case Title": "Connect CRM",
                "Step #": "1",
                "Detailed Test Step": "Open Customer Insights",
                "Expected Result": "The app opens",
            },
            {
                "Test Case ID": "TC02-N01",
                "Test Case Title": "Reject an unknown source",
                "Step #": "1",
                "Detailed Test Step": "Add an unknown source",
                "Expected Result": "The source is refused",
            },
        ]
        cases = MODULE.group_cases(rows)
        self.assertEqual([case["id"] for case in cases], ["TC01-P01", "TC02-N01"])
        self.assertEqual([step["number"] for step in cases[0]["steps"]], ["1", "2"])

    def test_sorts_ts_steps_and_keeps_description(self) -> None:
        rows = [
            {
                "Test Case ID": "TC01-P01",
                "Step #": "TS02",
                "Detailed Test Step": "Confirm the row",
                "Test Case Description": "Start the process. Hand off the record.",
            },
            {"Test Case ID": "TC01-P01", "Step #": "TS01", "Detailed Test Step": "Open the sitemap"},
        ]
        cases = MODULE.group_cases(rows)
        self.assertEqual([step["number"] for step in cases[0]["steps"]], ["TS01", "TS02"])
        xml = MODULE.steps_xml(cases[0]["steps"])
        self.assertLess(xml.find("TS01."), xml.find("TS02."))
        self.assertIn("TS01. Open the sitemap", xml)
        self.assertIn("Start the process. Hand off the record.", MODULE.case_description(cases[0]))

    def test_steps_xml_escapes_text(self) -> None:
        xml = MODULE.steps_xml(
            [{"action": "Use a <role> & account", "expected": "Saved", "data": ""}]
        )
        self.assertNotIn("Microsoft", xml)
        self.assertIn("&amp;lt;role&amp;gt;", xml)
        self.assertIn("&amp;amp;", xml)
        self.assertIn('type="ActionStep"', xml)

    def test_patch_links_feature_and_user_stories(self) -> None:
        case = {
            "id": "TC01-P01",
            "title": "Record the asset",
            "business_process": "Assets",
            "test_type": "Positive",
            "priority": "High",
            "preconditions": "",
            "application": "",
            "test_case_description": "Record the asset in the book.",
            "steps": [{"number": "TS01", "action": "Open the book", "expected": "The book opens", "data": ""}],
        }
        ops = MODULE.patch_for_case(
            case,
            [
                "https://dev.azure.com/msnazar/Heartstream_agile/_apis/wit/workitems/2297",
                "https://dev.azure.com/msnazar/Heartstream_agile/_apis/wit/workitems/2401",
            ],
        )
        relations = [op for op in ops if op["path"] == "/relations/-"]
        self.assertEqual(len(relations), 2)
        self.assertEqual(
            {op["value"]["url"] for op in relations},
            {
                "https://dev.azure.com/msnazar/Heartstream_agile/_apis/wit/workitems/2297",
                "https://dev.azure.com/msnazar/Heartstream_agile/_apis/wit/workitems/2401",
            },
        )
        self.assertTrue(all(op["value"]["rel"] == "Microsoft.VSTS.Common.TestedBy-Reverse" for op in relations))
        description = next(op["value"] for op in ops if op["path"] == "/fields/System.Description")
        self.assertIn("Record the asset in the book.", description)

    def test_push_exits_before_create_without_approval(self) -> None:
        created: list[object] = []
        original = MODULE.create_test_case
        MODULE.create_test_case = lambda *args, **kwargs: created.append(args)  # type: ignore[method-assign]
        try:
            with tempfile.TemporaryDirectory() as tmp:
                folder = Path(tmp)
                xlsx = folder / "missing.xlsx"
                register = folder / "msd-open-dq.json"
                argv = ["--xlsx", str(xlsx), "--register", str(register)]
                self.assertEqual(MODULE.main(argv), 2)
                self._write_approval(register, "open", None)
                self.assertEqual(MODULE.main(argv), 2)
                self._write_approval(register, "open", "Reject")
                self.assertEqual(MODULE.main(argv), 2)
                self._write_approval(register, "open", "Review First")
                self.assertEqual(MODULE.main(argv), 2)
                self._write_approval(register, "answered", "Approve", item_id="DQ-US-APPROVAL-001")
                self.assertEqual(MODULE.main(argv), 2)
        finally:
            MODULE.create_test_case = original
        self.assertEqual(created, [])

    def test_incomplete_map_opens_link_row_not_approval(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            register = Path(tmp) / "msd-open-dq.json"
            kind = prepare(register, {}, ["TC01-P01"])
            self.assertEqual(kind, "link")
            payload = json.loads(register.read_text(encoding="utf-8"))
            ids = [item["id"] for item in payload["items"]]
            self.assertEqual(ids, ["DQ-TC-LINK-001"])
            self.assertNotIn("DQ-TC-APPROVAL-001", ids)
            allowed, _message = allows_push(register)
            self.assertFalse(allowed)

    def test_complete_map_approval_blocks_until_approve(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            register = Path(tmp) / "msd-open-dq.json"
            links = {"TC01-P01": {"feature_id": 2297, "user_story_ids": [2401]}}
            kind = prepare(register, links, [])
            self.assertEqual(kind, "approval")
            question = json.loads(register.read_text(encoding="utf-8"))["items"][0]["question"]
            self.assertIn("TC01-P01: User Story 2401; Feature 2297", question)
            self.assertIn("Approve", question)
            allowed, _message = allows_push(register)
            self.assertFalse(allowed)
            record(register, "Reject")
            allowed, _message = allows_push(register)
            self.assertFalse(allowed)
            record(register, "Review First")
            allowed, _message = allows_push(register)
            self.assertFalse(allowed)
            record(register, "Approve")
            allowed, decision = allows_push(register)
            self.assertTrue(allowed)
            self.assertEqual(decision, "approved")

    def test_rows_json_uses_import_title_and_pretest_setup(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "rows.json"
            path.write_text(
                json.dumps(
                    {
                        "cases": [
                            {
                                "test_case_id": "83014 AC1.1",
                                "test_case_title": "83014 AC1.1 — Save the lead",
                                "path_type": "Happy",
                                "pretest_setup": "The user is signed in to CRM.",
                                "area_path": "Day 2\\CRM",
                                "test_case_description": "User Story: 83014 — Save the lead\nPath: Happy",
                                "source_story_title": "Save the lead",
                                "steps": [
                                    {
                                        "step_action": "On the left-hand list, under Sales, click Leads.",
                                        "step_expected": "A leads page opens.",
                                    }
                                ],
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            cases = MODULE.cases_from_rows_json(path)
        self.assertEqual(cases[0]["title"], "83014 AC1.1 — Save the lead")
        self.assertTrue(cases[0]["import_title"])
        ops = MODULE.patch_for_case(cases[0], [])
        title = next(op["value"] for op in ops if op["path"] == "/fields/System.Title")
        self.assertEqual(title, "83014 AC1.1 — Save the lead")
        self.assertNotIn("AssignedTo", json.dumps(ops))
        area = next(op["value"] for op in ops if op["path"] == "/fields/System.AreaPath")
        self.assertEqual(area, "Day 2\\CRM")
        description = next(op["value"] for op in ops if op["path"] == "/fields/System.Description")
        self.assertIn("PreTest Setup: The user is signed in to CRM.", description)
        self.assertIn("On the left-hand list, under Sales, click Leads.", MODULE.steps_xml(cases[0]["steps"]))

    def test_test_cases_sheet_loads_as_one_case(self) -> None:
        from openpyxl import Workbook

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "cases.xlsx"
            book = Workbook()
            sheet = book.active
            sheet.title = "Test Cases"
            sheet.append(
                [
                    "ID",
                    "Work Item Type",
                    "Title",
                    "Test Step",
                    "Step Action",
                    "Step Expected",
                    "Area Path",
                    "Assigned To",
                    "State",
                    "Test Category",
                    "Priority Category (P1/P2/P3)",
                    "PreTest Setup / Test Data / Security Role",
                    "Description",
                ]
            )
            description = (
                "User Story: 83027 — Create a contact | Test Case ID: TC-83027-001 | "
                "Requirement: AC1 | Priority: High | Overall Expected Result: The contact is saved. | "
                "Execution Status: Not Executed"
            )
            sheet.append(
                [
                    "",
                    "Test Case",
                    "83027-AC1 — Verify: Save the contact",
                    "",
                    "",
                    "",
                    "Day 2\\CRM",
                    "",
                    "Design",
                    "Core (AC-Mandated)",
                    "P1 (High)",
                    "1) Pretest Setup: signed in\n2) Test Data: Topic = AED\n3) Security Role: Sales",
                    description,
                ]
            )
            sheet.append(["", "", "", "1", "Open the contact form.", "The form opens.", "", "", "", "", "", "", ""])
            sheet.append(["", "", "", "2", "Save the contact.", "The contact is saved.", "", "", "", "", "", "", ""])
            book.save(path)
            book.close()
            cases = MODULE.group_cases(MODULE.load_register_rows(path))
        self.assertEqual(len(cases), 1)
        self.assertEqual(cases[0]["id"], "TC-83027-001")
        self.assertTrue(cases[0]["import_title"])
        self.assertEqual(cases[0]["title"], "83027-AC1 — Verify: Save the contact")
        self.assertEqual(cases[0]["area_path"], "Day 2\\CRM")
        self.assertEqual(cases[0]["business_process"], "Create a contact")
        self.assertEqual([step["number"] for step in cases[0]["steps"]], ["1", "2"])
        ops = MODULE.patch_for_case(cases[0], [])
        title = next(op["value"] for op in ops if op["path"] == "/fields/System.Title")
        self.assertEqual(title, "83027-AC1 — Verify: Save the contact")

    @staticmethod
    def _write_approval(path: Path, status: str, answer: str | None, item_id: str = "DQ-TC-APPROVAL-001") -> None:
        path.write_text(
            json.dumps(
                {
                    "items": [
                        {
                            "id": item_id,
                            "status": status,
                            "answer": answer,
                            "question": "Approve test-case package for ADO push?",
                        }
                    ]
                }
            ),
            encoding="utf-8",
        )


if __name__ == "__main__":
    unittest.main()
