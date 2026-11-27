#!/usr/bin/env python3
"""Tests for slide 2 feature extraction."""
from __future__ import annotations

import importlib.util
import json
import sys
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_SPEC = importlib.util.spec_from_file_location(
    "extract_feature_bpm_from_preread",
    ROOT / "scripts" / "extract-feature-bpm-from-preread.py",
)
assert _SPEC and _SPEC.loader
extract = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(extract)

A = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS = f'xmlns:a="{A}"'


def _cell(text: str) -> str:
    return f"<a:tc><a:txBody><a:p><a:r><a:t>{text}</a:t></a:r></a:p></a:txBody></a:tc>"


def _table(rows: list[list[str]]) -> bytes:
    body = "".join("<a:tr>" + "".join(_cell(cell) for cell in row) + "</a:tr>" for row in rows)
    xml = (
        f'<?xml version="1.0" encoding="UTF-8"?>'
        f'<p:sld xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" {NS}>'
        f"<p:cSld><p:spTree><a:graphicFrame><a:graphic><a:graphicData>"
        f"<a:tbl>{body}</a:tbl>"
        f"</a:graphicData></a:graphic></a:graphicFrame></p:spTree></p:cSld></p:sld>"
    )
    return xml.encode("utf-8")


class ExtractFeatureBpmTests(unittest.TestCase):
    def test_slide_2_keeps_blank_workshop_and_ignores_duration(self) -> None:
        rows = extract.rows_from_slide_xml(
            _table(
                [
                    ["Workshop", "Annexure ID", "BPM", "Duration (minutes)"],
                    ["WS-CE-20", "151", "B2B routing", "30"],
                    ["", "454", "B2C orchestration", "40"],
                ]
            )
        )
        self.assertEqual(rows[0]["Workshop"], "WS-CE-20")
        self.assertEqual(rows[0]["Annexure ID"], "151")
        self.assertEqual(rows[1]["Workshop"], "")
        self.assertEqual(rows[1]["Annexure ID"], "454")
        self.assertNotIn("30", rows[0]["Annexure ID"])

    def test_missing_topic_column_is_empty(self) -> None:
        rows = extract.rows_from_slide_xml(_table([["Agenda", "Owner"], ["Intro", "Alex"]]))
        self.assertEqual(rows, [])

    def test_cli_refuses_work_items_and_missing_table(self) -> None:
        refused = extract.main(["deck.pptx", "--out", "artifacts/work-items/SOW.json"])
        self.assertEqual(refused, 2)
        self.assertFalse(extract.pipeline_output(Path("artifacts/work-items/SOW.json")))
        self.assertTrue(
            extract.pipeline_output(Path("artifacts/intake/.pipeline/2026-10-30-feature-bpm.json"))
        )


def _write_pptx(path: Path, slide2: bytes) -> None:
    with zipfile.ZipFile(path, "w") as package:
        package.writestr("ppt/slides/slide2.xml", slide2)


class ExtractCliTests(unittest.TestCase):
    def test_cli_writes_pipeline_json_or_fails(self) -> None:
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            deck = root / "pre.pptx"
            _write_pptx(deck, _table([["Title", "Speaker"], ["Welcome", "Alex"]]))
            out = root / "artifacts" / "intake" / ".pipeline" / "2026-10-30-feature-bpm.json"
            code = extract.main([str(deck), "--out", str(out)])
            self.assertEqual(code, 1)
            self.assertFalse(out.exists())

            _write_pptx(
                deck,
                _table([["Workshop", "Feature"], ["WS-CE-01", "Ingestion"]]),
            )
            code = extract.main([str(deck), "--out", str(out)])
            self.assertEqual(code, 0)
            payload = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(payload["rows"][0]["BPM"], "Ingestion")
            self.assertEqual(payload["rows"][0]["Annexure ID"], "")


if __name__ == "__main__":
    unittest.main()
