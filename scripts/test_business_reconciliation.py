#!/usr/bin/env python3
"""Reconciliation finds blocking business decisions before story generation."""
from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_PATH = ROOT / "scripts" / "business_reconciliation.py"
_spec = importlib.util.spec_from_file_location("business_reconciliation", _PATH)
if _spec is None or _spec.loader is None:
    raise RuntimeError(f"cannot load {_PATH}")
recon = importlib.util.module_from_spec(_spec)
sys.modules["business_reconciliation"] = recon
_spec.loader.exec_module(recon)

build_model = recon.build_model
NOTES = ROOT / "artifacts/intake/.pipeline/2026-10-19-pass-v2-ws-ce-05-notes.json"


def _write(directory: Path, name: str, text: str) -> Path:
    path = directory / name
    path.write_text(text, encoding="utf-8")
    return path


def _questions(result: dict) -> str:
    return "\n".join(row["question"] for row in result["primary_questions"])


def test_source_conflict_blocks_generation() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        transcript = _write(folder, "transcript.txt", "Social media already gets messages out today.\n")
        mom = _write(folder, "mom.txt", "Social media will be considered as a future-state capability.\n")
        result = build_model([("transcript", transcript), ("mom", mom)], [], None)
    assert result["act_allowed"] is False
    match = next(row for row in result["blocking_business_clarifications"] if row["category"] == "source_conflict")
    assert match["blocking"] is True
    assert match["condition"] == "transcript_mom_conflict"
    assert len(match["evidence"]) == 2
    roles = {item["source_role"] for item in match["evidence"]}
    assert roles == {"transcript", "mom"}
    assert "social media" in match["question"].lower()
    assert "Which source should govern" in match["question"]
    assert "Which file" not in _questions(result)


def test_approval_authority_conflict_blocks_generation() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        transcript = _write(folder, "transcript.txt", "Manager approval is required before the campaign is sent.\n")
        mom = _write(folder, "mom.txt", "Director approval is required before the campaign is sent.\n")
        result = build_model([("transcript", transcript), ("mom", mom)], [], None)
    assert result["act_allowed"] is False
    match = next(row for row in result["blocking_business_clarifications"] if "approval authority" in row["question"].lower())
    assert match["blocking"] is True
    assert "Manager" in match["question"]
    assert "Director" in match["question"]


def test_approval_gap_blocks_generation() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        transcript = _write(
            folder,
            "transcript.txt",
            "The campaign approval workflow is not defined. Do not invent an approver.\n",
        )
        result = build_model([("transcript", transcript)], [], None)
    match = next(row for row in result["questions"] if row["category"] == "approval_gap")
    assert match["blocking"] is True
    assert "Who is authorized to approve campaigns and in what order?" == match["question"]
    assert result["act_allowed"] is False
    assert match["evidence"][0]["source_role"] == "transcript"


def test_business_rule_gap_blocks() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        transcript = _write(
            folder,
            "transcript.txt",
            "A regional send check was asked and not stated as a rule.\n",
        )
        result = build_model([("transcript", transcript)], [], None)
    match = next(row for row in result["questions"] if row["category"] == "business_rule_gap")
    assert match["blocking"] is True
    assert match["question"] == "What business rule governs regional sending restrictions?"
    assert result["act_allowed"] is False


def test_affirmative_claims_block_without_open_language() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        transcript = _write(
            folder,
            "transcript.txt",
            "Manager approval is required before the campaign is sent.\n"
            "MediaValet is the asset source for approved campaign files.\n"
            "Email-only is in scope for Release 1.\n"
            "Match accounts by tax identifier before a profile is created.\n"
            "Lead assignment is assigned to marketing after the file arrives.\n",
        )
        preread = _write(
            folder,
            "preread.txt",
            "Director approval is required before the campaign is sent.\n"
            "D365 is the asset source for approved campaign files.\n"
            "WhatsApp is in scope for Release 1.\n"
            "Match accounts by customer name before a profile is created.\n"
            "Lead assignment is assigned to sales after the file arrives.\n",
        )
        result = build_model([("transcript", transcript), ("preread", preread)], [], None)
    asked = _questions(result)
    assert result["act_allowed"] is False
    assert "approval authority" in asked.lower()
    assert "MediaValet" in asked and "Dynamics 365" in asked
    assert "first release" in asked.lower()
    assert "customer matching" in asked.lower()
    assert "process ownership" in asked.lower()
    assert "Which transcript should I prioritize" not in asked
    assert "Which attachment should I use" not in asked


def test_repository_conflict_is_blocking_scope() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        transcript = _write(folder, "transcript.txt", "MediaValet is the repository for approved assets.\n")
        mom = _write(folder, "mom.txt", "Dynamics 365 is the repository for approved assets.\n")
        result = build_model([("transcript", transcript), ("mom", mom)], [], None)
    match = next(row for row in result["blocking_business_clarifications"] if row["category"] == "scope_ambiguity")
    assert match["blocking"] is True
    assert match["question"] == "Should MediaValet or Dynamics 365 be treated as the system of record?"
    assert len(match["evidence"]) == 2
    assert result["act_allowed"] is False


def test_exception_is_surfaced_and_blocks_only_when_the_story_depends_on_it() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        optional = _write(folder, "optional.txt", "An exception path is not described for this process.\n")
        required = _write(
            folder,
            "required.txt",
            "The story would have to invent what happens when campaign validation fails.\n",
        )
        quiet = build_model([("transcript", optional)], [], None)
        loud = build_model([("transcript", required)], [], None)
    quiet_row = next(row for row in quiet["questions"] if row["category"] == "exception_gap")
    loud_row = next(row for row in loud["questions"] if row["category"] == "exception_gap")
    assert quiet_row["blocking"] is False
    assert quiet["act_allowed"] is True
    assert loud_row["blocking"] is True
    assert loud_row["question"] == "What should happen when campaign validation fails?"
    assert loud["act_allowed"] is False


def test_marketing_replay_asks_business_decisions_and_stops_stories() -> None:
    assert NOTES.is_file(), NOTES
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        transcript = _write(folder, "transcript.txt", "Social media already gets messages out today.\n")
        mom = _write(folder, "mom.txt", "Social media will be considered as a future-state capability.\n")
        register = folder / "open-dq.json"
        register.write_text(
            json.dumps(
                {
                    "schema_version": "1.0",
                    "command": "/generate-user-stories-from-transcript",
                    "run_date": "2026-10-27",
                    "register_path": "open-dq.json",
                    "items": [
                        {
                            "id": "DQ-US-OUTPUT-001",
                            "question": "The working CSV already exists. Choose new or overwrite.",
                            "condition": "output_path_conflict",
                            "blocking": True,
                            "status": "open",
                            "source_path": "register.json",
                            "source_locator": "gate",
                        },
                        {
                            "id": "DQ-US-PREREQ-001",
                            "question": "Which workshop prerequisite file should this run use?",
                            "condition": "missing_required_input",
                            "blocking": True,
                            "status": "open",
                            "source_path": "register.json",
                            "source_locator": "inputs",
                        },
                    ],
                }
            ),
            encoding="utf-8",
        )
        before = register.read_text(encoding="utf-8")
        result = build_model(
            [("transcript", transcript), ("mom", mom)],
            [NOTES],
            register,
        )
        assert register.read_text(encoding="utf-8") == before
    primary = _questions(result)
    assert "social media" in primary.lower()
    assert "Which source should govern" in primary
    assert "Who is authorized to approve campaigns and in what order?" in primary
    assert "Should MediaValet or Dynamics 365 be treated as the system of record?" in primary
    assert "What business rule governs regional sending restrictions?" in primary
    assert "Which workshop prerequisite" not in primary
    assert "Choose new" not in primary
    assert "Additional run mechanics exist" in result["message"]
    assert result["act_allowed"] is False
    assert result["fact_model"]["decisions"]
    assert result["fact_model"]["approvals"]
    assert result["fact_model"]["actors"]
    approval = next(row for row in result["questions"] if row["id"] == "DQ-MKT-V2-05-01")
    roles = {item["source_role"] for item in approval["evidence"]}
    assert "transcript" in roles
    assert "mom" in roles
    assert "open_dq_gate" not in _PATH.read_text(encoding="utf-8")
    assert "intake-safety-scan" not in _PATH.read_text(encoding="utf-8")
    assert "output-path-gate" not in _PATH.read_text(encoding="utf-8")
    print("RECONCILIATION REPLAY")
    print(result["message"])


def test_answered_business_question_allows_act() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        transcript = _write(
            folder,
            "transcript.txt",
            "The campaign approval workflow is not defined. Do not invent an approver.\n",
        )
        register = _write(
            folder,
            "open-dq.json",
            json.dumps(
                {
                    "items": [
                        {
                            "id": "DQ-RECON-001",
                            "status": "answered",
                            "question": "Who is authorized to approve campaigns and in what order?",
                            "answer": "Marketing then finance.",
                        }
                    ]
                }
            ),
        )
        result = build_model([("transcript", transcript)], [], register)
    assert result["act_allowed"] is True
    assert result["blocking_business_clarifications"] == []


def test_fragment_overlap_is_analysis_evidence_not_a_dq() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        transcript = _write(
            folder,
            "transcript.txt",
            "We must capture multiple items within the agenda today before the break.\n"
            "The group agreed the current processes today stay manual.\n"
            "The workflow for this campaign is to define the audience today.\n"
            "Please follow the capture steps we use today.\n"
            "Okay. The journey depends on data that we already collected for another team.\n"
            "You. So this depends on the distributor list upstream of the campaign file.\n",
        )
        mom = _write(
            folder,
            "mom.txt",
            "Teams must review multiple checkpoints within the future-state process.\n"
            "It was agreed that future-state processes should support the work.\n"
            "Define future-state campaign approval workflow for the next release.\n"
            "Capture requirements and follow-up actions for future-state planning work.\n",
        )
        result = build_model([("transcript", transcript), ("mom", mom)], [], None)
    asked = _questions(result).lower()
    assert "must multiple within" not in asked
    assert "agreed processes" not in asked
    assert "workflow campaign define" not in asked
    assert "follow capture" not in asked
    assert "settled for okay" not in asked
    assert "settled for you" not in asked
    topics = " ".join(str(row.get("topic") or "") for row in result["analysis_evidence"]).lower()
    assert "must multiple within" in topics or "agreed processes" in topics
    assert result["analysis_evidence"]
    assert all(row.get("reason") for row in result["analysis_evidence"])


def test_marketing_workshop_replay_keeps_decisions_and_drops_fragments() -> None:
    root = ROOT / "artifacts" / "intake"
    pipeline = root / ".pipeline"
    transcript = pipeline / "2026-10-27-transcript-v2.txt"
    mom = pipeline / "2026-10-27-mom-v2.txt"
    preread = pipeline / "2026-10-27-preread-v2.txt"
    knowledge = root / "2026-10-27-workshop-prerequisite-knowledge-base-v2.json"
    notes = [
        pipeline / "2026-10-27-clarification-notes.json",
        pipeline / "2026-10-19-pass-v2-ws-ce-02-notes.json",
        pipeline / "2026-10-19-pass-v2-ws-ce-03-notes.json",
        pipeline / "2026-10-19-pass-v2-ws-ce-04-notes.json",
        pipeline / "2026-10-19-pass-v2-ws-ce-05-notes.json",
        pipeline / "2026-10-19-pass-v2-ws-ce-06-notes.json",
    ]
    for path in [transcript, mom, preread, knowledge, *notes]:
        assert path.is_file(), path
    result = build_model(
        [("transcript", transcript), ("mom", mom), ("preread", preread), ("knowledge_base", knowledge)],
        notes,
        None,
    )
    ids = {row["id"] for row in result["questions"]}
    asked = _questions(result)
    assert "DQ-US-MOM-SOCIAL" in ids
    assert "Who is authorized to approve campaigns and in what order?" in asked
    assert "Should MediaValet or Dynamics 365 be treated as the system of record?" in asked
    assert "What decision is required for consent rule?" in asked
    assert "What business rule governs regional sending restrictions?" in asked
    lowered = asked.lower()
    for fragment in (
        "must multiple within",
        "agreed processes",
        "workflow campaign define",
        "follow capture",
        "settled for okay",
        "settled for you",
    ):
        assert fragment not in lowered
    removed = {"DQ-RECON-006", "DQ-RECON-008", "DQ-RECON-013", "DQ-RECON-021", "DQ-RECON-029", "DQ-RECON-030"}
    assert removed.isdisjoint(ids)
    blocking_ids = {row["id"] for row in result["blocking_business_clarifications"]}
    assert "DQ-US-MOM-SOCIAL" in blocking_ids
    assert blocking_ids.isdisjoint(removed)


if __name__ == "__main__":
    test_source_conflict_blocks_generation()
    test_approval_authority_conflict_blocks_generation()
    test_approval_gap_blocks_generation()
    test_business_rule_gap_blocks()
    test_affirmative_claims_block_without_open_language()
    test_repository_conflict_is_blocking_scope()
    test_exception_is_surfaced_and_blocks_only_when_the_story_depends_on_it()
    test_answered_business_question_allows_act()
    test_fragment_overlap_is_analysis_evidence_not_a_dq()
    test_marketing_replay_asks_business_decisions_and_stops_stories()
    test_marketing_workshop_replay_keeps_decisions_and_drops_fragments()
    print("OK")
