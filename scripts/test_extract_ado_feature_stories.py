#!/usr/bin/env python3
"""Network-free tests for the Azure DevOps Feature story extract."""
from __future__ import annotations

import importlib.util
import os
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "extract_ado_feature_stories",
    ROOT / "scripts" / "extract-ado-feature-stories.py",
)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)

HEADERS = [
    "Parent",
    "ID",
    "Work Item Type",
    "Title",
    "State",
    "Description",
    "Acceptance Criteria",
    "Fit Gap Status",
    "GxP Impact1",
    "Fit Gap Justification",
    "User Story Type",
    "Country Impact",
    "Area Path",
    "GxP Impact Notes",
]

FIELDS = {
    "value": [
        {"name": "Fit Gap Status", "referenceName": "Custom.FitGapStatus"},
        {"name": "GxP Impact", "referenceName": "Custom.GxPImpact"},
        {"name": "Fit Gap Justification", "referenceName": "Custom.FitGapJustification"},
        {"name": "User Story Type", "referenceName": "Custom.UserStoryType"},
        {"name": "Country Impact", "referenceName": "Custom.CountryImpact"},
        {"name": "GxP Impact Notes", "referenceName": "Custom.GxPImpactNotes"},
    ]
}


def item(work_id: int, wit: str, title: str, state: str) -> dict:
    return {
        "id": work_id,
        "fields": {
            "System.Id": work_id,
            "System.WorkItemType": wit,
            "System.Title": title,
            "System.State": state,
            "System.Description": f"<div>{title}</div>",
            "Microsoft.VSTS.Common.AcceptanceCriteria": "<div>1. Saved.</div>",
            "System.AreaPath": r"Day 2\CRM\Lead to Opportunity\Sales",
            "Custom.FitGapStatus": "Fit",
            "Custom.GxPImpact": "No",
            "Custom.UserStoryType": "Configuration/OOB",
            "Custom.CountryImpact": "Global",
        },
    }


ITEMS = {
    115273: item(115273, "Feature", '67 - Lead / Scoring: "Q"', "Active"),
    110464: item(110464, "User Story", "Capture lead", "In Review"),
    110465: item(110465, "User Story", "Configure sources", "New"),
    110466: item(110466, "User Story", "Removed story", "Removed"),
}

RELATIONS = {
    "workItemRelations": [
        {"rel": None, "source": None, "target": {"id": 115273}},
        {
            "rel": "System.LinkTypes.Hierarchy-Forward",
            "source": {"id": 115273},
            "target": {"id": 110464},
        },
        {
            "rel": "System.LinkTypes.Related",
            "source": {"id": 115273},
            "target": {"id": 110465},
        },
        {
            "rel": "System.LinkTypes.Hierarchy-Forward",
            "source": {"id": 115273},
            "target": {"id": 110466},
        },
        {
            "rel": "System.LinkTypes.Duplicate",
            "source": {"id": 115273},
            "target": {"id": 110467},
        },
        {
            "rel": "System.LinkTypes.Hierarchy-Reverse",
            "source": {"id": 110468},
            "target": {"id": 115273},
        },
    ]
}


class FakeAdo:
    def __init__(self, feature_query_ids: list[int] | None = None) -> None:
        self.calls: list[tuple[str, str]] = []
        self.feature_query_ids = feature_query_ids

    def __call__(self, method: str, url: str, body: dict | None = None) -> dict:
        MODULE.assert_read_only(method, url)
        self.calls.append((method, url))
        if method == "GET":
            return FIELDS
        if body and "ids" in body:
            return {"value": [ITEMS[item_id] for item_id in body["ids"] if item_id in ITEMS]}
        query = str((body or {}).get("query") or "")
        if "WorkItemLinks" in query:
            return RELATIONS
        if self.feature_query_ids is not None:
            return {"workItems": [{"id": item_id} for item_id in self.feature_query_ids]}
        if "[System.Id] = 115273" in query or "67 - Lead" in query:
            return {"workItems": [{"id": 115273}]}
        return {"workItems": []}


class ExtractAdoFeatureStoriesTest(unittest.TestCase):
    def test_workbook_skips_azure_devops_even_when_a_feature_is_named(self) -> None:
        def explode(method: str, url: str, body: dict | None = None) -> dict:
            raise AssertionError(method + url)

        result = MODULE.resolve_user_story_excel(
            user_story_excel="stories.xlsx",
            feature_id="115273",
            feature_name="67 - Lead",
            request=explode,
        )
        self.assertEqual(result["branch"], "workbook")
        self.assertFalse(result["ado"])
        self.assertEqual(result["user_story_excel"], "stories.xlsx")

    def test_feature_id_builds_a_read_and_writes_the_workbook(self) -> None:
        fake = FakeAdo()
        with tempfile.TemporaryDirectory() as tmp:
            result = MODULE.resolve_user_story_excel(
                feature_id="115273",
                feature_name="ignored when id is set",
                project="Program",
                out_dir=Path(tmp),
                headers=HEADERS,
                request=fake,
            )
            path = Path(result["user_story_excel"])
            self.assertTrue(path.is_file())
            self.assertEqual(path.parent.name, '67 - Lead _ Scoring_ _Q_')
            self.assertEqual(result["story_count"], 2)
            from openpyxl import load_workbook

            workbook = load_workbook(path, read_only=True, data_only=True)
            rows = list(workbook.active.iter_rows(values_only=True))
            workbook.close()
        self.assertEqual(list(rows[0]), HEADERS)
        self.assertIsNone(rows[1][0])
        self.assertEqual(rows[1][2], "Feature")
        self.assertEqual(str(rows[2][0]), "115273")
        self.assertEqual(str(rows[2][1]), "110464")
        self.assertEqual(str(rows[3][1]), "110465")
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[2][5], "<div>Capture lead</div>")
        self.assertEqual(rows[2][8], "No")
        self.assertTrue(any("/_apis/wit/wiql" in url for _, url in fake.calls))
        self.assertTrue(all(method in {"GET", "POST"} for method, _ in fake.calls))

    def test_feature_name_builds_a_read(self) -> None:
        fake = FakeAdo()
        with tempfile.TemporaryDirectory() as tmp:
            result = MODULE.resolve_user_story_excel(
                feature_name='67 - Lead / Scoring: "Q"',
                project="Program",
                out_dir=Path(tmp),
                headers=HEADERS,
                request=fake,
            )
        self.assertEqual(result["feature_id"], 115273)
        self.assertGreaterEqual(len(fake.calls), 1)

    def test_missing_input_stops(self) -> None:
        with self.assertRaises(SystemExit) as raised:
            MODULE.select_source(None, None, None)
        self.assertIn("missing_required_input", str(raised.exception))

    def test_several_name_matches_list_ids(self) -> None:
        with self.assertRaises(SystemExit) as raised:
            MODULE.resolve_feature_ids(
                {"workItems": [{"id": 10}, {"id": 11}]},
                "",
                "Shared Title",
            )
        self.assertIn("10, 11", str(raised.exception))

    def test_unknown_feature_stops(self) -> None:
        with self.assertRaises(SystemExit) as raised:
            MODULE.resolve_feature_ids({"workItems": []}, "404", "")
        self.assertIn("404", str(raised.exception))

    def test_project_is_required_for_a_feature(self) -> None:
        with self.assertRaises(SystemExit) as raised:
            MODULE.resolve_user_story_excel(
                feature_id="115273",
                project="",
                headers=HEADERS,
                request=FakeAdo(),
            )
        self.assertIn("--project", str(raised.exception))

    def test_removed_and_other_link_types_are_dropped(self) -> None:
        ids = MODULE.relation_story_ids(RELATIONS, 115273)
        self.assertEqual(ids, [110464, 110465, 110466])
        kept = [item for item in ITEMS.values() if MODULE.keep_story(item)]
        self.assertEqual([item["id"] for item in kept], [110464, 110465])

    def test_path_sanitization(self) -> None:
        self.assertEqual(MODULE.sanitize_feature_name('A/B:C*D?'), "A_B_C_D_")
        self.assertEqual(MODULE.sanitize_feature_name("   ...  "), "feature")

    def test_write_urls_are_refused_before_transport(self) -> None:
        called: list[str] = []

        def transport(method: str, url: str, body: dict | None = None) -> dict:
            called.append(url)
            return {}

        with self.assertRaises(SystemExit):
            MODULE.guarded_request(
                "PATCH",
                "https://dev.azure.com/Heartstream/Program/_apis/wit/workitems/1",
                transport,
            )
        with self.assertRaises(SystemExit):
            MODULE.guarded_request(
                "POST",
                "https://dev.azure.com/Heartstream/Program/_apis/wit/workitems/$User%20Story",
                transport,
            )
        with self.assertRaises(SystemExit):
            MODULE.guarded_request("DELETE", "https://dev.azure.com/Heartstream/Program/_apis/wit/wiql", transport)
        self.assertEqual(called, [])
        MODULE.guarded_request(
            "POST",
            "https://dev.azure.com/Heartstream/Program/_apis/wit/wiql?api-version=7.1",
            transport,
            {"query": "SELECT [System.Id] FROM WorkItems"},
        )
        MODULE.guarded_request(
            "GET",
            "https://dev.azure.com/Heartstream/Program/_apis/wit/fields?api-version=7.1",
            transport,
        )
        self.assertEqual(len(called), 2)

    def test_token_key_is_ado_token1_only(self) -> None:
        previous = {key: os.environ.get(key) for key in ("ADO_Token", "ADO_Token1")}
        os.environ["ADO_Token"] = "write-secret"
        os.environ.pop("ADO_Token1", None)
        try:
            with tempfile.TemporaryDirectory() as tmp:
                env_path = Path(tmp) / ".env"
                env_path.write_text("ADO_Token=write-secret\n", encoding="utf-8")
                with self.assertRaises(SystemExit) as raised:
                    MODULE.load_token(env_path)
                self.assertNotIn("write-secret", str(raised.exception))
                env_path.write_text(
                    "ADO_Token=write-secret\nADO_Token1=read-secret\n",
                    encoding="utf-8",
                )
                self.assertEqual(MODULE.load_token(env_path), "read-secret")
        finally:
            for key, value in previous.items():
                if value is None:
                    os.environ.pop(key, None)
                else:
                    os.environ[key] = value

    def test_sample_header_is_the_workbook_header(self) -> None:
        headers = MODULE.load_headers(MODULE.SAMPLE_HEADER_CSV)
        self.assertEqual(headers[0], "Parent")
        self.assertIn("GxP Impact1", headers)
        self.assertIn("Title", headers)

    def test_error_text_redacts_a_token(self) -> None:
        text = MODULE._safe_error("HTTP 401 token=read-secret authorization: Basic abc")
        self.assertNotIn("read-secret", text)
        self.assertIn("<redacted>", text)


if __name__ == "__main__":
    unittest.main()
