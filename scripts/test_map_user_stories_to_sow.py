#!/usr/bin/env python3
from __future__ import annotations

import unittest
from importlib.machinery import SourceFileLoader
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
mod = SourceFileLoader(
    "map_sow",
    str(ROOT / "scripts" / "map-user-stories-to-sow-features.py"),
).load_module()

SOW = ROOT / "scripts" / "fixtures" / "feature-bpm-marketing-day03.json"


class SowMappingTests(unittest.TestCase):
    def test_load_sow_feature_shape(self) -> None:
        features = mod.load_sow(SOW)
        self.assertEqual(len(features), 6)
        first = features[0]
        self.assertEqual(first["title"], "70 - External Analytics Data Ingestion & Unification")
        self.assertEqual(first["annexure_minutes"], "70")
        self.assertEqual(first["workshop_code"], "WS-CE-01")

    def test_sow_feature_row_annexure(self) -> None:
        features = mod.load_sow(SOW)
        keys = ["ID", "Work Item Type", "Title 2", "Description", "Annexure ID1"]
        row = mod.sow_feature_row(keys, features[0])
        self.assertEqual(row["ID"], "")
        self.assertEqual(row["Annexure ID1"], "70")

    def test_map_by_prerequisite_ref(self) -> None:
        features = mod.load_sow(SOW)
        csv_rows = [
            {
                "Work Item Type": "Workshop",
                "Title 1": "Marketing WS",
                "Title 3": "",
                "ID": "",
                "Description": "",
            },
            {
                "Work Item Type": "User Story",
                "Title 3": "Connect CRM data",
                "Description": "As a steward, I need to connect CRM, so that audiences align.",
                "Acceptance Criteria": "- One criterion.",
                "ID": "",
            },
        ]
        prereq = {"Connect CRM data": ["OBJ-001"]}
        _, logs = mod.map_stories_to_sow(csv_rows, features, prereq, 62, 8, 3)
        self.assertEqual(logs[0]["status"], "matched")
        self.assertEqual(logs[0]["rationale"], "prerequisite_refs→workshop_code")
        self.assertEqual(logs[0]["sowMatches"][0]["sowWorkshopCode"], "WS-CE-01")

    def test_sow_refs_override_prerequisite_ref(self) -> None:
        features = mod.load_sow(SOW)
        csv_rows = [
            {
                "Work Item Type": "User Story",
                "Title 3": "Configure approved assets",
                "Description": "As a marketer, I need approved assets, so that content stays on brand.",
                "Acceptance Criteria": "- One criterion.",
                "ID": "",
            },
        ]
        prereq = {"Configure approved assets": ["OBJ-001"]}
        sow_refs = {"Configure approved assets": ["WS-CE-03"]}
        _, logs = mod.map_stories_to_sow(
            csv_rows, features, prereq, 62, 8, 3, sow_refs_by_title=sow_refs
        )
        self.assertEqual(logs[0]["rationale"], "sow_refs")
        self.assertEqual(logs[0]["sowMatches"][0]["sowWorkshopCode"], "WS-CE-03")

    def test_json_row_without_annexure_is_kept(self) -> None:
        path = ROOT / "artifacts" / "intake" / ".pipeline" / "_feature-bpm-annexure-test.json"
        path.write_text(
            '{"rows":[{"BPM":"Topic With Id","Workshop":"WS-CE-01","Annexure ID":70},'
            '{"BPM":"Topic Without Id","Workshop":"WS-CE-02"}]}',
            encoding="utf-8",
        )
        try:
            features = mod.load_sow(path)
        finally:
            path.unlink(missing_ok=True)
        self.assertEqual(len(features), 2)
        self.assertEqual(features[1]["title"], "Topic Without Id")
        self.assertEqual(features[1]["annexure_minutes"], "")

    def test_missing_annexure_stays_blank(self) -> None:
        features = mod.parse_feature_bpm_text(
            "\n".join(
                [
                    "BPM: External Analytics Data Ingestion & Unification",
                    "Workshop: WS-CE-01",
                    "Annexure ID: 70",
                    "BPM: Marketing Research Insights Planning",
                    "Workshop: WS-CE-02",
                ]
            )
        )
        self.assertEqual(features[0]["title"], "70 - External Analytics Data Ingestion & Unification")
        self.assertEqual(features[0]["annexure_minutes"], "70")
        self.assertEqual(features[1]["title"], "Marketing Research Insights Planning")
        self.assertEqual(features[1]["annexure_minutes"], "")
        keys = ["ID", "Work Item Type", "Title 2", "Description", "Annexure ID1"]
        blank = mod.sow_feature_row(keys, features[1])
        self.assertEqual(blank["Title 2"], "Marketing Research Insights Planning")
        self.assertEqual(blank["Annexure ID1"], "")
        self.assertEqual(blank["ID"], "")

    def test_pipe_table_and_plain_lines(self) -> None:
        table = mod.parse_feature_bpm_text(
            "\n".join(
                [
                    "BPM | Workshop | Annexure ID",
                    "Content Activation | WS-CE-03 |",
                    "Asset Governance | | 58",
                ]
            )
        )
        self.assertEqual(table[0]["title"], "Content Activation")
        self.assertEqual(table[0]["workshop_code"], "WS-CE-03")
        self.assertEqual(table[0]["annexure_minutes"], "")
        self.assertEqual(table[1]["title"], "58 - Asset Governance")
        self.assertEqual(table[1]["annexure_minutes"], "58")

        plain = mod.parse_feature_bpm_text(
            "\n".join(
                [
                    "Brand Reputation Campaign Management",
                    "Strategy Planning - 60",
                    "Readiness | WS-CE-05",
                    "1)Accrual & Deferral Management",
                    "2) Ledger Allocation",
                ]
            )
        )
        self.assertEqual(plain[0]["title"], "Brand Reputation Campaign Management")
        self.assertEqual(plain[3]["topic"], "Accrual & Deferral Management")
        self.assertEqual(plain[3]["annexure_minutes"], "")
        self.assertEqual(plain[4]["topic"], "Ledger Allocation")
        self.assertEqual(plain[0]["annexure_minutes"], "")
        self.assertEqual(plain[1]["annexure_minutes"], "60")
        self.assertEqual(plain[2]["workshop_code"], "WS-CE-05")
        self.assertEqual(plain[2]["annexure_minutes"], "")

    def test_ledger_topic_matches_feature_bpm_without_annexure(self) -> None:
        features = mod.parse_feature_bpm_text(
            "External Analytics Data Ingestion & Unification\nMarketing Research Insights Planning\n"
        )
        csv_rows = [
            {
                "Work Item Type": "User Story",
                "Title 3": "Account profile with contact drill-down",
                "Description": "As a marketer, I need account data, so that contacts stay.",
                "Acceptance Criteria": "- One criterion.",
                "ID": "",
            }
        ]
        topics = {"Account profile with contact drill-down": "External Analytics Data Ingestion & Unification"}
        _, logs = mod.map_stories_to_sow(
            csv_rows,
            features,
            {"Account profile with contact drill-down": ["OBJ-001"]},
            62,
            8,
            3,
            sow_refs_by_title={"Account profile with contact drill-down": ["WS-CE-01"]},
            topic_by_title=topics,
        )
        self.assertEqual(logs[0]["status"], "matched")
        self.assertEqual(logs[0]["rationale"], "feature_topic")
        self.assertEqual(logs[0]["sowMatches"][0]["sowFeatureTitle"], "External Analytics Data Ingestion & Unification")
        self.assertEqual(logs[0]["sowMatches"][0]["annexureMinutes"], "")

    def test_cli_rejects_missing_feature_bpm_and_sow_json(self) -> None:
        import subprocess
        import sys

        script = ROOT / "scripts" / "map-user-stories-to-sow-features.py"
        missing = subprocess.run(
            [sys.executable, str(script), "--csv", "x.csv", "--out-xlsx", "y.xlsx", "--log-json", "z.json"],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(missing.returncode, 0)
        self.assertIn("--feature-bpm", missing.stderr)
        sow = subprocess.run(
            [
                sys.executable,
                str(script),
                "--feature-bpm",
                "Feature-BPM.txt",
                "--sow-json",
                str(SOW),
                "--csv",
                "x.csv",
                "--out-xlsx",
                "y.xlsx",
                "--log-json",
                "z.json",
            ],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(sow.returncode, 0)
        self.assertIn("unrecognized arguments", sow.stderr)


if __name__ == "__main__":
    unittest.main()
