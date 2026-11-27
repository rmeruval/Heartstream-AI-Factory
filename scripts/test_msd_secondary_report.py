#!/usr/bin/env python3
"""Secondary-source attachment and clarification report. Synthetic text only."""
from __future__ import annotations

import json
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from msd_clarification_report import render_report  # noqa: E402


def load_enrich():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "enrich_msd_source_stories",
        ROOT / "scripts" / "enrich-msd-source-stories.py",
    )
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


def test_sdd_stays_secondary() -> None:
    enrich = load_enrich()

    def main_with_args(argv: list[str]) -> int:
        old = sys.argv
        sys.argv = ["enrich"] + argv
        try:
            return enrich.main()
        finally:
            sys.argv = old

    enrich.main_with_args = main_with_args
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        docx = folder / "sdd.docx"
        document = (
            "<?xml version='1.0' encoding='UTF-8' standalone='yes'?>"
            "<w:document xmlns:w='http://schemas.openxmlformats.org/wordprocessingml/2006/main'>"
            "<w:body><w:p><w:r><w:t>Lead source is required on save.</w:t></w:r></w:p></w:body>"
            "</w:document>"
        )
        with zipfile.ZipFile(docx, "w") as package:
            package.writestr(
                "[Content_Types].xml",
                "<?xml version='1.0'?><Types xmlns='http://schemas.openxmlformats.org/package/2006/content-types'>"
                "<Default Extension='xml' ContentType='application/xml'/></Types>",
            )
            package.writestr("word/document.xml", document)
        stories = folder / "stories.json"
        stories.write_text(
            json.dumps(
                {
                    "stories": [
                        {
                            "title": "Save a lead",
                            "acceptance_criteria": "The lead is saved.",
                            "description": "As a seller, I need to save a lead, so that follow-up can start.",
                        }
                    ]
                }
            ),
            encoding="utf-8",
        )
        out = folder / "enriched.json"
        code = enrich.main_with_args(
            [
                "--in",
                str(stories),
                "--out",
                str(out),
                "--sdd",
                str(docx),
                "--pipeline-dir",
                str(folder / "pipeline"),
            ]
        )
        assert code == 0, code
        payload = json.loads(out.read_text(encoding="utf-8"))
        assert payload["stories"][0]["acceptance_criteria"] == "The lead is saved."
        assert "Lead source is required" not in payload["stories"][0]["description"]
        assert payload["secondary_sources"][0]["role"] == "secondary"
        assert payload["secondary_sources"][0]["not_acceptance_criteria"] is True
        assert "Lead source is required on save." in payload["secondary_sources"][0]["text"]


def test_report_lists_question_and_case() -> None:
    text = render_report(
        [
            {
                "id": "DQ-TC-BRANCH-1",
                "question": "What happens when Topic is blank?",
                "answer": "The save is refused.",
                "status": "answered",
                "source_locator": "stories.xlsx#row-3",
                "resulting_test_case_ids": ["83014 AC1.2 — Refuse a blank topic"],
            }
        ],
        [
            {
                "user_story_id": "83014",
                "source_locator": "stories.xlsx#row-3",
                "ac_ids": ["AC1"],
                "path_type": "Negative",
                "test_case_title": "83014 AC1.2 — Refuse a blank topic",
            }
        ],
    )
    assert "What happens when Topic is blank?" in text
    assert "The save is refused." in text
    assert "83014 AC1.2 — Refuse a blank topic" in text
    assert "| 83014 | AC1 | Negative | 83014 AC1.2 — Refuse a blank topic |" in text


def main() -> int:
    tests = [test_sdd_stays_secondary, test_report_lists_question_and_case]
    failed = 0
    for fn in tests:
        try:
            fn()
            print(f"PASS {fn.__name__}")
        except Exception as exc:  # noqa: BLE001
            failed += 1
            print(f"FAIL {fn.__name__}: {exc}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
