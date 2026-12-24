#!/usr/bin/env python3
"""Resolver tests for CRM feature titles, an unknown feature, a duplicate file, and Dual-write TDD.

Run: python scripts/test_resolve_design_documents.py
"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from cursor_tc_requirement_layer import (  # noqa: E402
    _related_supplements,
    analyze_corpus,
    assert_quotes,
    build_corpus,
)
from resolve_design_documents import main, resolve_stories  # noqa: E402

APPS = {"CRM": ["CRM", "Sales", "Sales Hub"], "FNO": ["Finance and Operations"]}
SDD_NAME = "HeartStream_D365_CRM_SDD.docx"
FNO_SDD_NAME = "HeartStream_D365_F&O_SDD.docx"
LEAD = "67-Lead_Scoring_Qualification_FDD_V 01.docx"
CONTACT = "OOB_BPM_5-Contact_Account_Management_FDD_v1.1.docx"
OPPORTUNITY = "OOB_BPM_14-Opportunity_to_Close_Orchestration_FDD_v1.1.docx"
CRM_TDD = "67-Lead_Scoring_Qualification_TDD_V01.docx"
FNO_TDD = "67-Lead_Scoring_Qualification_FNO_TDD_V01.docx"
CRM_CUST = "67-Lead_Scoring_Qualification_CUST_V01.docx"
FNO_CUST = "67-Lead_Scoring_Qualification_FNO_CUST_V01.docx"
LEAD_FEATURE = "67 - Lead Scoring & Qualification"


def _touch(folder: Path, name: str) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    (folder / name).write_bytes(b"")


def _crm_tree(root: Path, *, extra_fdd: str | None = None, extra_sdd: str | None = None) -> None:
    sdd = root / "CRM" / "SDD"
    fdd = root / "CRM" / "FDD"
    _touch(sdd, SDD_NAME)
    if extra_sdd:
        _touch(sdd, extra_sdd)
    for name in (LEAD, CONTACT, OPPORTUNITY):
        _touch(fdd, name)
    if extra_fdd:
        _touch(fdd, extra_fdd)
    (root / "FNO" / "SDD").mkdir(parents=True, exist_ok=True)
    (root / "FNO" / "FDD").mkdir(parents=True, exist_ok=True)


def _story(locator: str, feature: str, *, area_path: str = "") -> dict:
    return {
        "source_locator": locator,
        "nearest_feature_title": feature,
        "title": feature,
        "description": "",
        "area_path": area_path,
        "source_path": "stories.json",
    }


def _by_locator(index: dict, locator: str) -> dict:
    return next(row for row in index["stories"] if row["source_locator"] == locator)


def test_three_crm_features_resolve_one_sdd_and_one_fdd() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _crm_tree(root)
        index = resolve_stories(
            [
                _story("lead", "67 - Lead Scoring & Qualification"),
                _story("contact", "OOB BPM 5 - Contact & Account Management"),
                _story("opportunity", "Opportunity to Close"),
            ],
            root,
            applications=APPS,
        )
    assert not any(item["blocking"] for item in index["findings"])
    lead = _by_locator(index, "lead")
    contact = _by_locator(index, "contact")
    opportunity = _by_locator(index, "opportunity")
    assert lead["status"] == "matched"
    assert lead["application"] == "CRM"
    assert lead["fdd"].endswith(LEAD)
    assert lead["sdd"].endswith(SDD_NAME)
    assert contact["fdd"].endswith(CONTACT)
    assert contact["sdd"].endswith(SDD_NAME)
    assert opportunity["fdd"].endswith(OPPORTUNITY)
    assert opportunity["sdd"].endswith(SDD_NAME)
    assert lead["fdd"] != contact["fdd"] != opportunity["fdd"]


def test_unknown_feature_stays_unmatched() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _crm_tree(root)
        index = resolve_stories(
            [_story("unknown", "Warehouse Transfer")],
            root,
            applications=APPS,
        )
    row = _by_locator(index, "unknown")
    assert row["status"] == "unmatched"
    assert row["sdd"] is None
    assert row["fdd"] is None
    findings = [item for item in index["findings"] if item["story_locator"] == "unknown"]
    assert len(findings) == 1
    assert findings[0]["blocking"] is False
    assert findings[0]["kind"] == "design_document_unmatched"
    assert "Warehouse Transfer" in findings[0]["question"]


def test_cited_application_without_fdd_keeps_the_sdd() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _crm_tree(root)
        index = resolve_stories(
            [_story("sales", "Warehouse Transfer", area_path="HeartStream\\Sales")],
            root,
            applications=APPS,
        )
    row = _by_locator(index, "sales")
    assert row["fdd"] is None
    assert row["sdd"].endswith(SDD_NAME)
    assert any(item["kind"] == "design_document_unmatched" and item["blocking"] is False for item in index["findings"])


def test_duplicate_fdd_is_blocking_and_not_chosen() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _crm_tree(root, extra_fdd="67-Lead_Scoring_Qualification_FDD_V 02.docx")
        stories_path = root / "stories.json"
        out = root / "index.json"
        stories_path.write_text(
            json.dumps(
                {
                    "stories": [
                        _story("lead", "67 - Lead Scoring & Qualification"),
                        _story("contact", "OOB BPM 5 - Contact & Account Management"),
                    ]
                }
            ),
            encoding="utf-8",
        )
        code = main(["--stories", str(stories_path), "--out", str(out), "--root", str(root)])
        index = json.loads(out.read_text(encoding="utf-8"))
    assert code == 2
    lead = _by_locator(index, "lead")
    contact = _by_locator(index, "contact")
    assert lead["status"] == "ambiguous"
    assert lead["sdd"] is None
    assert lead["fdd"] is None
    assert contact["status"] == "matched"
    assert contact["fdd"].endswith(CONTACT)
    questions = [item["question"] for item in index["findings"] if item["blocking"]]
    assert any("67-Lead_Scoring_Qualification_FDD_V 01.docx" in question for question in questions)
    assert any("67-Lead_Scoring_Qualification_FDD_V 02.docx" in question for question in questions)


def test_repo_design_folder_matches_the_three_crm_features() -> None:
    index = resolve_stories(
        [
            _story("lead", "67 - Lead Scoring & Qualification"),
            _story("contact", "OOB BPM 5 - Contact & Account Management"),
            _story("opportunity", "Opportunity to Close"),
        ],
        ROOT / "inputs" / "design",
        applications=APPS,
    )
    assert _by_locator(index, "lead")["fdd"].endswith(LEAD)
    assert _by_locator(index, "contact")["fdd"].endswith(CONTACT)
    assert _by_locator(index, "opportunity")["fdd"].endswith(OPPORTUNITY)
    assert _by_locator(index, "lead")["sdd"].endswith(SDD_NAME)


def test_repo_design_folder_matches_the_seven_crm_features() -> None:
    index = resolve_stories(
        [
            _story("lead", "67 - Lead Scoring & Qualification"),
            _story("cs", "140 - Unified Customer Service Operations"),
            _story("c360", "142 - Customer 360 & Interaction Timeline"),
            _story("contact", "OOB BPM 5 - Contact & Account Management"),
            _story("handling", "OOB BPM 6 - Case Handling Operating Model"),
            _story("work", "OOB BPM 7 - Case Work Management"),
            _story("opportunity", "OOB BPM 14 - Opportunity to Close Orchestration"),
        ],
        ROOT / "inputs" / "design",
        applications=APPS,
    )
    expected = {
        "lead": "67-Lead_Scoring_Qualification_FDD_V 01.docx",
        "cs": "140-Unified Customer Service Operations FDD_v1.1.docx",
        "c360": "142 - Customer 360 & Interaction Timeline_FDD.docx",
        "contact": "OOB_BPM_5-Contact_Account_Management_FDD_v1.1.docx",
        "handling": "OOB BPM 6 - Case Handling Operating Model_FDD 1.docx",
        "work": "FDD - OOB BPM 7 Case Work Management_V1.2.docx",
        "opportunity": "OOB_BPM_14-Opportunity_to_Close_Orchestration_FDD_v1.1.docx",
    }
    for locator, name in expected.items():
        row = _by_locator(index, locator)
        assert row["status"] == "matched", locator
        assert row["fdd"].endswith(name), (locator, row["fdd"])
        assert row["sdd"].endswith(SDD_NAME)
    assert not any(item["blocking"] for item in index["findings"])


def test_fno_story_attaches_the_fno_sdd() -> None:
    index = resolve_stories(
        [_story("fno", "Warehouse Transfer", area_path="HeartStream\\Finance and Operations")],
        ROOT / "inputs" / "design",
        applications=APPS,
    )
    row = _by_locator(index, "fno")
    assert row["application"] == "FNO"
    assert row["sdd"] and row["sdd"].endswith(FNO_SDD_NAME)
    assert row["fdd"] is None
    assert any(item["kind"] == "design_document_unmatched" and item["blocking"] is False for item in index["findings"])


def test_dual_write_attaches_both_sdds_and_does_not_ask_which_application() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _crm_tree(root)
        _touch(root / "FNO" / "SDD", FNO_SDD_NAME)
        stories_path = root / "stories.json"
        out = root / "index.json"
        stories_path.write_text(
            json.dumps(
                {
                    "stories": [
                        _story(
                            "both",
                            "Warehouse Transfer",
                            area_path="HeartStream\\Sales\\Finance and Operations",
                        )
                    ]
                }
            ),
            encoding="utf-8",
        )
        code = main(
            [
                "--stories",
                str(stories_path),
                "--out",
                str(out),
                "--root",
                str(root),
                "--dual-write",
            ]
        )
        index = json.loads(out.read_text(encoding="utf-8"))
    assert code == 0
    row = _by_locator(index, "both")
    assert row["application"] == "DualWrite"
    assert row["status"] == "matched"
    sdds = row.get("sdds") or []
    assert any(path.endswith(SDD_NAME) for path in sdds)
    assert any(path.endswith(FNO_SDD_NAME) for path in sdds)
    questions = [item["question"] for item in index["findings"] if item["blocking"]]
    assert not any("Which application's solution design" in question for question in questions)
    assert any(
        item["kind"] == "design_document_unmatched" and item["blocking"] is False
        for item in index["findings"]
    )
    assert row.get("tdds") == []
    assert row.get("customizations") == []
    assert row.get("tdd") is None
    assert row.get("customization") is None


def test_dual_write_attaches_tdd_and_customization_from_both_folders() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _crm_tree(root)
        _touch(root / "FNO" / "SDD", FNO_SDD_NAME)
        _touch(root / "CRM" / "TDD", CRM_TDD)
        _touch(root / "FNO" / "TDD", FNO_TDD)
        _touch(root / "CRM" / "CUST", CRM_CUST)
        _touch(root / "FNO" / "CUST", FNO_CUST)
        stories_path = root / "stories.json"
        out = root / "index.json"
        stories_path.write_text(
            json.dumps({"stories": [_story("lead", LEAD_FEATURE)]}),
            encoding="utf-8",
        )
        code = main(
            [
                "--stories",
                str(stories_path),
                "--out",
                str(out),
                "--root",
                str(root),
                "--dual-write",
            ]
        )
        index = json.loads(out.read_text(encoding="utf-8"))
        skipped = resolve_stories(
            [_story("lead", LEAD_FEATURE)],
            root,
            applications=APPS,
            skip_tdd=True,
            skip_customization=True,
            dual_write=True,
        )
    assert code == 0
    row = _by_locator(index, "lead")
    assert row["application"] == "DualWrite"
    assert row["status"] == "matched"
    tdds = row.get("tdds") or []
    customizations = row.get("customizations") or []
    assert any(path.endswith(CRM_TDD) for path in tdds)
    assert any(path.endswith(FNO_TDD) for path in tdds)
    assert any(path.endswith(CRM_CUST) for path in customizations)
    assert any(path.endswith(FNO_CUST) for path in customizations)
    assert not any(item["blocking"] for item in index["findings"])
    skipped_row = _by_locator(skipped, "lead")
    assert skipped_row.get("tdds") == []
    assert skipped_row.get("customizations") == []
    assert skipped_row.get("tdd") is None
    assert skipped_row.get("customization") is None


def test_dual_write_duplicate_tdd_is_blocking_and_not_chosen() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _crm_tree(root)
        _touch(root / "FNO" / "SDD", FNO_SDD_NAME)
        _touch(root / "CRM" / "TDD", CRM_TDD)
        _touch(root / "CRM" / "TDD", "67-Lead_Scoring_Qualification_TDD_V02.docx")
        _touch(root / "FNO" / "TDD", FNO_TDD)
        stories_path = root / "stories.json"
        out = root / "index.json"
        stories_path.write_text(
            json.dumps({"stories": [_story("lead", LEAD_FEATURE)]}),
            encoding="utf-8",
        )
        code = main(
            [
                "--stories",
                str(stories_path),
                "--out",
                str(out),
                "--root",
                str(root),
                "--dual-write",
            ]
        )
        index = json.loads(out.read_text(encoding="utf-8"))
    assert code == 2
    row = _by_locator(index, "lead")
    assert row["status"] == "ambiguous"
    assert row.get("tdd") is None
    assert row.get("tdds") == []
    questions = [item["question"] for item in index["findings"] if item["blocking"]]
    assert any(CRM_TDD in question for question in questions)
    assert any("67-Lead_Scoring_Qualification_TDD_V02.docx" in question for question in questions)


def test_scoped_fdd_does_not_attach_to_another_feature() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        stories_path = root / "stories.json"
        lead = root / "lead.txt"
        contact = root / "contact.txt"
        sdd = root / "sdd.txt"
        lead.write_text("Lead scoring qualification rule.", encoding="utf-8")
        contact.write_text("Contact account management rule.", encoding="utf-8")
        sdd.write_text("Solution design for the application.", encoding="utf-8")
        payload = {
            "stories": [
                {
                    "source_locator": "lead",
                    "id": "1",
                    "title": "Create a contact",
                    "description": "account management",
                    "acceptance_criteria": "",
                    "nearest_feature_title": "67 - Lead Scoring & Qualification",
                },
                {
                    "source_locator": "contact",
                    "id": "2",
                    "title": "Score a lead",
                    "description": "qualification",
                    "acceptance_criteria": "",
                    "nearest_feature_title": "OOB BPM 5 - Contact & Account Management",
                },
            ]
        }
        stories_path.write_text(json.dumps(payload), encoding="utf-8")
        index = {
            "stories": [
                {"source_locator": "lead", "sdd": str(sdd), "fdd": str(lead)},
                {"source_locator": "contact", "sdd": str(sdd), "fdd": str(contact)},
            ],
            "findings": [
                {
                    "kind": "design_document_unmatched",
                    "blocking": False,
                    "description": "No functional design document matches this feature.",
                    "question": 'No functional design document matches feature "67 - Lead Scoring & Qualification".',
                    "evidence_quote": "67 - Lead Scoring & Qualification",
                    "story_locator": "lead",
                    "source_path": str(stories_path),
                }
            ],
        }
        corpus = build_corpus(payload, stories_path=stories_path, design_index=index)
    related = _related_supplements(corpus["stories"][0], corpus["supplements"])
    texts = {item["text"] for item in related}
    assert "Lead scoring qualification rule." in texts
    assert "Solution design for the application." in texts
    assert "Contact account management rule." not in texts
    unscoped = _related_supplements(
        {"source_locator": "lead", "title": "Score a lead", "description": ""},
        [{"source_type": "ATT", "text": "Score a lead in the attachment."}],
    )
    assert unscoped
    analysis = analyze_corpus(corpus)
    design_gaps = [gap for gap in analysis["gaps"] if str(gap["kind"]).startswith("design_document")]
    assert design_gaps
    assert design_gaps[0]["blocking"] is False
    assert design_gaps[0]["withholds_workbook"] is False
    assert assert_quotes(corpus, design_gaps) == []


def main_tests() -> None:
    test_three_crm_features_resolve_one_sdd_and_one_fdd()
    test_unknown_feature_stays_unmatched()
    test_cited_application_without_fdd_keeps_the_sdd()
    test_duplicate_fdd_is_blocking_and_not_chosen()
    test_repo_design_folder_matches_the_three_crm_features()
    test_repo_design_folder_matches_the_seven_crm_features()
    test_fno_story_attaches_the_fno_sdd()
    test_dual_write_attaches_both_sdds_and_does_not_ask_which_application()
    test_dual_write_attaches_tdd_and_customization_from_both_folders()
    test_dual_write_duplicate_tdd_is_blocking_and_not_chosen()
    test_scoped_fdd_does_not_attach_to_another_feature()
    print("test_resolve_design_documents: ok")


if __name__ == "__main__":
    main_tests()
