#!/usr/bin/env python3
"""Question order and note promotion. Does not exercise the Open DQ gate."""
from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_PATH = ROOT / "scripts" / "clarification_priority.py"
_spec = importlib.util.spec_from_file_location("clarification_priority", _PATH)
if _spec is None or _spec.loader is None:
    raise RuntimeError(f"cannot load {_PATH}")
priority = importlib.util.module_from_spec(_spec)
sys.modules["clarification_priority"] = priority
_spec.loader.exec_module(priority)

classify = priority.classify
reconcile = priority.reconcile
Finding = priority.Finding
build_payload = priority.build_payload

NOTES = ROOT / "artifacts/intake/.pipeline/2026-10-19-pass-v2-ws-ce-05-notes.json"
MOM = ROOT / "artifacts/intake/.pipeline/2026-10-19-mom-v3-cited-facts.md"
REGISTER = ROOT / "artifacts/intake/2026-10-27-open-dq.json"


def test_mapping_uses_existing_conditions_and_text() -> None:
    assert classify("The minutes explicitly disagree with the transcript on timing.", "transcript_mom_conflict") == "source_conflict"
    assert classify("Two clarifications contradict each other.", "clarification_conflict") == "requirement_conflict"
    assert classify("The boundary is unsettled.", "scope_boundary") == "scope_ambiguity"
    assert classify("SOW.json is missing.", "missing_catalog") == "catalog_gap"
    assert classify("Attach the redacted PDF. The scan found card-number-shaped hits.", "intake_safety") == "intake_safety"
    assert classify("The working CSV already exists. Choose new or overwrite.", "output_path_conflict") == "output_selection"
    assert classify("Which workshop prerequisite file should this run use?", "missing_required_input") == "input_selection"
    assert classify("Which User Story Excel should this run use?", "missing_required_input") == "input_selection"
    assert classify("The campaign approval workflow is not defined. Do not invent.", "uncited_term") == "approval_gap"
    assert classify("A regional send check was asked and not stated as a rule.", "") == "business_rule_gap"
    assert classify("What happens when validation fails?", "missing_exception_evidence") == "exception_gap"
    assert classify("There is no minutes-versus-transcript disagreement. Neither source picks a winner.", "") == "other"


def test_file_words_stay_operational_even_beside_a_business_word() -> None:
    assert classify("Which file should be used for the approval workflow?", "missing_required_input") == "input_selection"


def test_notes_promote_without_setting_blocking() -> None:
    notes = [
        Finding(
            id="DQ-NOTE-APPROVAL-1",
            text="The campaign approval workflow is not defined. Do not invent.",
            topic="The campaign approval workflow is not defined.",
            origin="notes",
            source_path="notes.json",
        ),
        Finding(
            id="DQ-NOTE-RULE-1",
            text="A regional send check was asked and not stated as a rule.",
            topic="A regional send check was asked and not stated as a rule.",
            origin="notes",
            source_path="notes.json",
        ),
        Finding(
            id="DQ-NOTE-SCOPE-1",
            text="Where an approved marketing asset is stored is undecided. MediaValet versus Dynamics 365 remains undecided.",
            topic="Where an approved marketing asset is stored is undecided.",
            origin="notes",
            source_path="notes.json",
        ),
    ]
    register = [
        Finding(
            id="DQ-OUT-1",
            text="The workbook already exists. Choose new or overwrite.",
            topic="The workbook already exists. Choose new or overwrite.",
            origin="register",
            source_path="register.json",
            condition="output_path_conflict",
            blocking=True,
            question="The workbook already exists. Choose new or overwrite.",
            status="open",
        )
    ]
    result = reconcile(register, notes, [], [])
    assert result["ordered_after_collection"] is True
    assert result["collected_count"] == 4
    by_id = {row["id"]: row for row in result["questions"]}
    assert by_id["DQ-NOTE-APPROVAL-1"]["question"] == "Who is authorized to approve campaigns and in what order?"
    assert by_id["DQ-NOTE-APPROVAL-1"]["blocking"] is None
    assert by_id["DQ-NOTE-APPROVAL-1"]["lane"] == "business"
    assert by_id["DQ-NOTE-APPROVAL-1"]["promoted"] is True
    assert by_id["DQ-NOTE-APPROVAL-1"]["mapped_condition"] == "uncited_term"
    assert by_id["DQ-NOTE-RULE-1"]["question"] == "What business rule governs regional sending restrictions?"
    assert by_id["DQ-NOTE-SCOPE-1"]["question"] == "Should MediaValet or Dynamics 365 be treated as the system of record?"
    assert by_id["DQ-OUT-1"]["blocking"] is True
    assert by_id["DQ-OUT-1"]["lane"] == "operational"
    categories = [row["category"] for row in result["questions"]]
    assert categories.index("approval_gap") < categories.index("output_selection")
    assert categories.index("scope_ambiguity") < categories.index("output_selection")
    assert categories.index("business_rule_gap") < categories.index("output_selection")


def test_marketing_replay_puts_business_questions_first() -> None:
    assert NOTES.is_file(), NOTES
    assert MOM.is_file(), MOM
    assert REGISTER.is_file(), REGISTER
    payload = json.loads(REGISTER.read_text(encoding="utf-8"))
    for item in payload["items"]:
        item["status"] = "open"
        item["answer"] = None
        item["resolved_at"] = None
    payload["items"].extend(
        [
            {
                "id": "DQ-US-PREREQ-001",
                "command": "/generate-user-stories-from-transcript",
                "condition": "missing_required_input",
                "blocking": True,
                "owner": "Operator",
                "status": "open",
                "question": "Which workshop prerequisite file should this run use?",
                "answer": None,
                "created_at": "2026-10-26T10:00:00+05:30",
                "resolved_at": None,
                "scope": "prerequisite_paths",
                "source_path": ".cursor/commands/generate-user-stories-from-transcript.md",
                "source_locator": "Runtime Inputs",
                "raised_by": "orchestrator-agent",
            },
            {
                "id": "DQ-MSDTC-EXCEL-001",
                "command": "/generate-test-cases-from-user-stories",
                "condition": "missing_required_input",
                "blocking": True,
                "owner": "Operator",
                "status": "open",
                "question": "Which User Story Excel should this Marketing 1 test-case run use?",
                "answer": None,
                "created_at": "2026-10-26T10:00:00+05:30",
                "resolved_at": None,
                "scope": "user_story_excel",
                "source_path": ".cursor/commands/generate-test-cases-from-user-stories.md",
                "source_locator": "Runtime Inputs",
                "raised_by": "orchestrator-agent",
            },
        ]
    )
    with tempfile.TemporaryDirectory() as tmp:
        register_path = Path(tmp) / "open-dq.json"
        register_path.write_text(json.dumps(payload), encoding="utf-8")
        result = build_payload(
            register_path=register_path,
            note_paths_in=[NOTES, MOM],
            extraction_paths=[],
            knowledge_base_paths=[],
            blocked=True,
        )
    questions = result["questions"]
    primary = result["primary_questions"]
    categories = [row["category"] for row in questions]
    text = "\n".join(row["question"] for row in questions)
    primary_text = result["message"]
    assert "Who is authorized to approve campaigns and in what order?" in text
    assert "Should MediaValet or Dynamics 365 be treated as the system of record?" in text
    assert "What business rule governs regional sending restrictions?" in text
    assert "social media rollout" in text.lower()
    assert "Which source should govern the first release scope?" in text
    assert categories.index("source_conflict") < categories.index("intake_safety")
    assert categories.index("approval_gap") < categories.index("output_selection")
    assert categories.index("scope_ambiguity") < categories.index("output_selection")
    assert categories.index("business_rule_gap") < categories.index("input_selection")
    assert categories.index("intake_safety") < categories.index("output_selection")
    assert categories.index("output_selection") < categories.index("input_selection")
    primary_ids = {row["id"] for row in primary}
    assert "DQ-US-OUTPUT-001" not in primary_ids
    assert "DQ-US-INTAKE-001" not in primary_ids
    assert "DQ-US-PREREQ-001" not in primary_ids
    assert "DQ-MSDTC-EXCEL-001" not in primary_ids
    assert "Which workshop prerequisite" not in primary_text
    assert "Which User Story Excel" not in primary_text
    assert "Choose new" not in primary_text
    assert "Additional run mechanics exist and will be presented after business clarification is resolved." in primary_text
    assert result["metrics"]["business_question_ratio"] >= 0.8
    assert result["metrics"]["target_met"] is True
    assert result["metrics"]["tracked"]["source_conflict"] >= 1
    assert result["metrics"]["tracked"]["approval_gap"] >= 1
    assert result["metrics"]["tracked"]["scope_ambiguity"] >= 1
    assert result["metrics"]["tracked"]["business_rule_gap"] >= 1
    assert result["message"].startswith("BLOCKED\n")
    assert "Answer or waive the listed DQs." in result["message"]
    promoted = [row for row in questions if row["promoted"]]
    assert promoted
    assert all(row["blocking"] is None for row in promoted)
    assert "open_dq_gate" not in _PATH.read_text(encoding="utf-8")
    assert "intake-safety-scan" not in _PATH.read_text(encoding="utf-8")
    assert "output-path-gate" not in _PATH.read_text(encoding="utf-8")
    print("MARKETING REPLAY")
    print(result["message"])
    print(json.dumps(result["metrics"], indent=2))


def test_answered_register_rows_are_not_reasked() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "open-dq.json"
        path.write_text(
            json.dumps(
                {
                    "schema_version": "1.0",
                    "command": "/generate-user-stories-from-transcript",
                    "run_date": "2026-10-27",
                    "register_path": "register.json",
                    "items": [
                        {
                            "id": "DQ-US-OUTPUT-001",
                            "question": "Choose new or overwrite.",
                            "condition": "output_path_conflict",
                            "blocking": True,
                            "status": "answered",
                            "answer": "new",
                            "source_path": "register.json",
                            "source_locator": "gate",
                        }
                    ],
                }
            ),
            encoding="utf-8",
        )
        result = build_payload(
            register_path=path,
            note_paths_in=[],
            extraction_paths=[],
            knowledge_base_paths=[],
            blocked=False,
        )
    assert result["questions"] == []


def test_scenarios_transform_observations_into_decisions() -> None:
    social = Finding(
        id="DQ-SCENE-A",
        text="The transcript says social media is current. The minutes say social media is future-state. The disagreement is social media rollout.",
        topic="Social media timing versus email-first rollout.",
        origin="notes",
        source_path="mom.md",
    )
    approval = Finding(
        id="DQ-SCENE-B",
        text="The campaign approval process was discussed. The approver is not identified. Do not invent.",
        topic="The campaign approval process was discussed.",
        origin="notes",
        source_path="notes.json",
    )
    rule = Finding(
        id="DQ-SCENE-C",
        text="A regional sending restriction was referenced. The rule is not defined.",
        topic="A regional sending restriction was referenced.",
        origin="notes",
        source_path="notes.json",
    )
    failure = Finding(
        id="DQ-SCENE-FAIL",
        text="Campaign failure behavior is missing. Nothing states what happens when campaign validation fails.",
        topic="Campaign failure behavior is missing.",
        origin="notes",
        source_path="notes.json",
    )
    output = Finding(
        id="DQ-SCENE-D",
        text="The output path already exists. Choose new or overwrite.",
        topic="The output path already exists. Choose new or overwrite.",
        origin="register",
        source_path="register.json",
        condition="output_path_conflict",
        blocking=True,
        question="Should the output be overwritten?",
        status="open",
    )
    conflict = Finding(
        id="DQ-SCENE-D-BIZ",
        text="The transcript and the minutes disagree on release scope.",
        topic="release scope",
        origin="notes",
        source_path="mom.md",
    )
    markets = Finding(
        id="DQ-SCENE-MARKETS",
        text="Which markets are in scope is not defined.",
        topic="markets",
        origin="notes",
        source_path="notes.json",
    )
    result = reconcile([output], [social, approval, rule, failure, conflict, markets], [], [])
    by_id = {row["id"]: row for row in result["questions"]}
    assert "social media rollout" in by_id["DQ-SCENE-A"]["question"].lower()
    assert "Which source should govern" in by_id["DQ-SCENE-A"]["question"]
    assert by_id["DQ-SCENE-B"]["question"] == "Who is authorized to approve campaigns and in what order?"
    assert by_id["DQ-SCENE-C"]["question"] == "What business rule governs regional sending restrictions?"
    assert by_id["DQ-SCENE-FAIL"]["question"] == "What should happen when campaign validation fails?"
    assert by_id["DQ-SCENE-MARKETS"]["question"] == "Which markets are in scope?"
    assert result["primary_questions"][0]["lane"] == "business"
    assert all(row["lane"] == "business" for row in result["primary_questions"])
    assert any(row["id"] == "DQ-SCENE-D" for row in result["deferred_questions"])
    assert "Should the output be overwritten?" not in "\n".join(
        row["question"] for row in result["primary_questions"]
    )
    only_ops = reconcile([output], [], [], [])
    assert only_ops["primary_questions"][0]["id"] == "DQ-SCENE-D"
    assert only_ops["deferred_questions"] == []
    assert only_ops["metrics"]["target_met"] is False


def test_generic_and_prioritization_questions_are_rejected() -> None:
    rejected = [
        "Which transcript should I prioritize?",
        "Which attachment should I use?",
        "Which requirement should I take?",
        "What should I prioritize?",
    ]
    register = [
        Finding(
            id=f"DQ-REJ-{index}",
            text=text,
            topic=text,
            origin="register",
            source_path="register.json",
            condition="missing_required_input",
            question=text,
        )
        for index, text in enumerate(rejected, start=1)
    ]
    result = reconcile(register, [], [], [])
    assert result["questions"] == []
    assert result["primary_questions"] == []
    assert result["deferred_questions"] == []


def test_role_and_domain_is_asked_ahead_of_business_questions() -> None:
    role = Finding(
        id="DQ-US-ROLE-001",
        text="Specify the Role and the Domain for this run.",
        topic="Specify the Role and the Domain for this run.",
        origin="register",
        source_path="register.json",
        condition="missing_required_input",
        blocking=True,
        question="Specify the Role and the Domain for this run.",
        scope="both",
    )
    business = Finding(
        id="DQ-BIZ-001",
        text="Who is authorized to approve fixed asset purchase orders and in what order?",
        topic="Who is authorized to approve fixed asset purchase orders and in what order?",
        origin="register",
        source_path="register.json",
        condition="uncited_term",
        blocking=True,
        question="Who is authorized to approve fixed asset purchase orders and in what order?",
    )
    overwrite = Finding(
        id="DQ-US-OUTPUT-001",
        text="The public outputs already exist. Choose new or overwrite.",
        topic="The public outputs already exist. Choose new or overwrite.",
        origin="register",
        source_path="register.json",
        condition="output_path_conflict",
        blocking=True,
        question="The public outputs already exist. Choose new or overwrite.",
    )
    result = reconcile([business, overwrite, role], [], [], [])
    primary_ids = [row["id"] for row in result["primary_questions"]]
    assert primary_ids[0] == "DQ-US-ROLE-001"
    assert "DQ-BIZ-001" in primary_ids
    assert result["primary_questions"][0]["operator_viewpoint"] is True
    assert result["primary_questions"][0]["blocking"] is True
    assert priority.is_operator_viewpoint("missing_required_input", "role") is True
    assert priority.is_operator_viewpoint("missing_required_input", "domain") is True
    assert priority.is_operator_viewpoint("missing_required_input", "both") is True
    assert priority.is_operator_viewpoint("missing_required_input", "") is False
    deferred_ids = [row["id"] for row in result["deferred_questions"]]
    assert deferred_ids == ["DQ-US-OUTPUT-001"]
    message = priority.render_message(
        result["primary_questions"],
        result["deferred_questions"],
        True,
    )
    assert "DQ-US-ROLE-001 Specify the Role and the Domain for this run." in message
    assert "DQ-BIZ-001" in message
    assert "DQ-US-OUTPUT-001" not in message
    assert "Additional run mechanics exist" in message
    assert result["metrics"]["business_question_ratio"] >= 0.8
    assert result["metrics"]["target_met"] is True


def test_fit_gap_questions_stay_off_the_operator_message() -> None:
    gap = Finding(
        id="DQ-FIT-001",
        text="Which cited capability covers this need?",
        topic="capture the record",
        origin="register",
        source_path="rows.json",
        condition="fit_gap_clarification",
        blocking=False,
        question="Which cited capability covers this need?",
    )
    result = reconcile([gap], [], [], [])
    assert result["primary_questions"] == []
    assert result["deferred_questions"] == []
    assert result["questions"][0]["condition"] == "fit_gap_clarification"


def test_gxp_questions_stay_off_the_clarification_message() -> None:
    gxp = Finding(
        id="DQ-GXP-001",
        text="Route the case\n\nAs a service agent, I need to route the case, so that the right team receives it.\n\nWhat is the GxP impact for this user story? Yes or No.",
        topic="route the case",
        origin="register",
        source_path="rows.json",
        condition="gxp_impact_decision",
        blocking=True,
        question="Route the case\n\nAs a service agent, I need to route the case, so that the right team receives it.\n\nWhat is the GxP impact for this user story? Yes or No.",
    )
    business = Finding(
        id="DQ-BIZ-001",
        text="Which approval rule applies before the quote is sent?",
        topic="quote",
        origin="register",
        source_path="notes.md",
        condition="uncited_term",
        blocking=True,
        question="Which approval rule applies before the quote is sent?",
    )
    result = reconcile([gxp, business], [], [], [])
    primary_ids = [row["id"] for row in result["primary_questions"]]
    deferred_ids = [row["id"] for row in result["deferred_questions"]]
    assert "DQ-GXP-001" not in primary_ids
    assert "DQ-GXP-001" not in deferred_ids
    assert primary_ids == ["DQ-BIZ-001"]
    message = priority.render_message(result["primary_questions"], result["deferred_questions"], True)
    assert "DQ-GXP-001" not in message
    assert "DQ-BIZ-001" in message


if __name__ == "__main__":
    test_mapping_uses_existing_conditions_and_text()
    test_file_words_stay_operational_even_beside_a_business_word()
    test_notes_promote_without_setting_blocking()
    test_answered_register_rows_are_not_reasked()
    test_scenarios_transform_observations_into_decisions()
    test_marketing_replay_puts_business_questions_first()
    test_generic_and_prioritization_questions_are_rejected()
    test_role_and_domain_is_asked_ahead_of_business_questions()
    test_fit_gap_questions_stay_off_the_operator_message()
    test_gxp_questions_stay_off_the_clarification_message()
    print("OK")
