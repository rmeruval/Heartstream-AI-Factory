# -*- coding: utf-8 -*-
"""Classify Lead Scoring test cases into the create-test-data JSON."""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[4]
NOTE = "tester data, not a story fact"


def req(name: str, value: str) -> dict:
    return {"name": name, "value": value, "role": "required", "note": NOTE}


def asked(name: str, value: str, note: str = NOTE) -> dict:
    return {"name": name, "value": value, "role": "asked", "note": note}


def stated(name: str, value: str) -> dict:
    return {"name": name, "value": value, "role": "asked", "note": ""}


def lead_fields(topic: str, last: str, owner: str, extra: list | None = None) -> list:
    fields = [
        req("Topic", topic),
        req("Last Name", last),
        req("Company", "HSUS"),
        req("Owner", owner),
    ]
    if extra:
        fields.extend(extra)
    return fields


def lead_row(rec_id: str, topic: str, last: str, owner: str, used_by: list, state: str, extra=None) -> dict:
    return {
        "id": rec_id,
        "heading": f"Lead {topic}",
        "entity": "Lead",
        "key_field": "Topic",
        "key_value": topic,
        "share_key": f"Lead|Topic|{topic}|{state}",
        "used_by": used_by,
        "fields": lead_fields(topic, last, owner, extra),
    }


def read_cases(path: Path) -> list[dict]:
    wb = load_workbook(path, data_only=True)
    ws = wb["Test Cases"]
    headers = [cell.value for cell in next(ws.iter_rows(min_row=1, max_row=1))]
    idx = {name: position for position, name in enumerate(headers)}
    cases: list[dict] = []
    current = None
    for row in ws.iter_rows(min_row=2, values_only=True):
        step = row[idx["Test Step"]]
        if row[idx["Work Item Type"]] == "Test Case" and not step:
            description = str(row[idx["Description"]] or "")
            pretest = str(row[idx["PreTest Setup / Test Data / Security Role"]] or "")
            case_id = re.search(r"Test Case ID:\s*(TC-[\w-]+)", description)
            story = re.search(r"User Story:\s*(\d+)", description)
            current = {
                "test_case_id": case_id.group(1) if case_id else "",
                "user_story_id": story.group(1) if story else "",
                "title": str(row[idx["Title"]] or ""),
                "pretest": pretest,
                "blocked": "Execution Status: Blocked - Pending Clarification" in description,
            }
            cases.append(current)
    wb.close()
    return cases


def application_of(pretest: str) -> str:
    if re.search(r"Application:\s*Sales\b", pretest, re.I) or "signed in to Sales" in pretest:
        return "Sales"
    if "ZINFI" in pretest or "signed in to Dynamics 365" in pretest:
        return "Dynamics 365 / ZINFI"
    return ""


def open_lead(rec_id: str, topic: str, used_by: list) -> dict:
    return lead_row(rec_id, topic, "Hale", "Avery Cole", used_by, "open")


def existing_case(case: dict, pre_id: str, topic: str, execution: list) -> dict:
    return {
        "test_case_id": case["test_case_id"],
        "user_story_id": case["user_story_id"],
        "title": case["title"],
        "application": "Sales",
        "use": "existing",
        "blocked": False,
        "record_opened": {
            "entity": "Lead",
            "field": "Topic",
            "value": topic,
            "prerequisite_id": pre_id,
        },
        "creates": None,
        "execution_fields": execution,
    }


def create_case(case: dict, topic: str, fields: list) -> dict:
    return {
        "test_case_id": case["test_case_id"],
        "user_story_id": case["user_story_id"],
        "title": case["title"],
        "application": "Sales",
        "use": "create",
        "blocked": False,
        "record_opened": None,
        "creates": {"entity": "Lead", "key_field": "Topic", "key_value": topic},
        "execution_fields": fields,
    }


def blocked_case(case: dict) -> dict:
    return {
        "test_case_id": case["test_case_id"],
        "user_story_id": case["user_story_id"],
        "title": case["title"],
        "application": application_of(case["pretest"]),
        "use": "blocked",
        "blocked": True,
        "record_opened": None,
        "creates": None,
        "execution_fields": [],
    }


def classify(cases: list[dict], sprint: str) -> tuple[dict, list]:
    by_id = {case["test_case_id"]: case for case in cases}
    dqs: list[dict] = []
    if sprint == "Sprint_1":
        prerequisites = [
            open_lead("lead-s1-open", "HS-LEAD-S1-OPEN", ["TC-110464-003", "TC-110467-001", "TC-110467-002"]),
            lead_row("lead-110466-003", "HS-LEAD-110466-003", "Hale", "Avery Cole", ["TC-110466-003"], "ready-to-qualify"),
            lead_row("lead-110466-004", "HS-LEAD-110466-004", "Hale", "Avery Cole", ["TC-110466-004"], "ready-to-qualify"),
        ]
        runnable = {
            "TC-110464-001": create_case(
                by_id["TC-110464-001"],
                "HS-LEAD-110464-001",
                lead_fields("HS-LEAD-110464-001", "Hale", "Avery Cole", [asked("Lead Source", "Web")]),
            ),
            "TC-110464-003": existing_case(by_id["TC-110464-003"], "lead-s1-open", "HS-LEAD-S1-OPEN", []),
            "TC-110466-001": create_case(
                by_id["TC-110466-001"],
                "HS-LEAD-110466-001",
                lead_fields("HS-LEAD-110466-001", "Hale", "Avery Cole"),
            ),
            "TC-110466-003": existing_case(by_id["TC-110466-003"], "lead-110466-003", "HS-LEAD-110466-003", []),
            "TC-110466-004": existing_case(by_id["TC-110466-004"], "lead-110466-004", "HS-LEAD-110466-004", []),
            "TC-110467-001": existing_case(
                by_id["TC-110467-001"],
                "lead-s1-open",
                "HS-LEAD-S1-OPEN",
                [asked("District manager", "Jordan Hale")],
            ),
            "TC-110467-002": existing_case(
                by_id["TC-110467-002"],
                "lead-s1-open",
                "HS-LEAD-S1-OPEN",
                [asked("Strategic Account Manager", "Riley Chen")],
            ),
        }
        dqs.append(user_dq("Sprint_1"))
    else:
        prerequisites = [
            open_lead(
                "lead-s2-open",
                "HS-LEAD-S2-OPEN",
                [
                    "TC-110473-005",
                    "TC-110473-006",
                    "TC-110473-007",
                    "TC-110473-008",
                    "TC-110473-009",
                    "TC-110473-010",
                    "TC-110473-011",
                    "TC-110473-012",
                    "TC-110473-013",
                    "TC-110475-001",
                    "TC-110475-004",
                ],
            ),
            lead_row("lead-110473-003", "HS-LEAD-OWN-DM", "Hale", "Jordan Hale", ["TC-110473-003"], "owned-by-district-manager"),
            lead_row("lead-110473-004", "HS-LEAD-OWN-PAM", "Blake", "Morgan Blake", ["TC-110473-004"], "owned-by-partner-account-manager"),
            lead_row("lead-110475-005", "HS-LEAD-SHARED-DM", "Hale", "Avery Cole", ["TC-110475-005"], "shared-for-edit"),
            lead_row("lead-110476-001", "HS-LEAD-110476-001", "Hale", "Avery Cole", ["TC-110476-001"], "no-opportunity"),
            lead_row("lead-110477-001", "HS-LEAD-110477-001", "Hale", "Avery Cole", ["TC-110477-001"], "disqualified"),
            lead_row(
                "lead-110478-existing",
                "HS-LEAD-110478-EXISTING",
                "Hale",
                "Avery Cole",
                ["TC-110478-001"],
                "same-email",
                [asked("Email", "hs.lead.110478@example.com")],
            ),
            {
                "id": "opportunity-110479",
                "heading": "Opportunity HS-OPP-110479",
                "entity": "Opportunity",
                "key_field": "Topic",
                "key_value": "HS-OPP-110479",
                "share_key": "Opportunity|Topic|HS-OPP-110479|open",
                "used_by": ["TC-110479-001", "TC-110479-003"],
                "fields": [
                    req("Topic", "HS-OPP-110479"),
                    req("Currency", "US Dollar"),
                    req("Company", "HSUS"),
                    req("Owner", "Avery Cole"),
                ],
            },
        ]
        assignee = [asked("Assignee", "Casey Nguyen")]
        share = [asked("Share with", "Casey Nguyen")]
        description = [asked("Description", "Updated qualification notes")]
        runnable = {
            "TC-110473-001": create_case(by_id["TC-110473-001"], "HS-LEAD-110473-001", lead_fields("HS-LEAD-110473-001", "Hale", "Avery Cole")),
            "TC-110473-002": create_case(by_id["TC-110473-002"], "HS-LEAD-110473-002", lead_fields("HS-LEAD-110473-002", "Hale", "Avery Cole")),
            "TC-110473-003": existing_case(by_id["TC-110473-003"], "lead-110473-003", "HS-LEAD-OWN-DM", description),
            "TC-110473-004": existing_case(by_id["TC-110473-004"], "lead-110473-004", "HS-LEAD-OWN-PAM", description),
            "TC-110473-005": existing_case(by_id["TC-110473-005"], "lead-s2-open", "HS-LEAD-S2-OPEN", []),
            "TC-110473-006": existing_case(by_id["TC-110473-006"], "lead-s2-open", "HS-LEAD-S2-OPEN", assignee),
            "TC-110473-007": existing_case(by_id["TC-110473-007"], "lead-s2-open", "HS-LEAD-S2-OPEN", assignee),
            "TC-110473-008": existing_case(by_id["TC-110473-008"], "lead-s2-open", "HS-LEAD-S2-OPEN", assignee),
            "TC-110473-009": existing_case(by_id["TC-110473-009"], "lead-s2-open", "HS-LEAD-S2-OPEN", assignee),
            "TC-110473-010": existing_case(by_id["TC-110473-010"], "lead-s2-open", "HS-LEAD-S2-OPEN", share),
            "TC-110473-011": existing_case(by_id["TC-110473-011"], "lead-s2-open", "HS-LEAD-S2-OPEN", share),
            "TC-110473-012": existing_case(by_id["TC-110473-012"], "lead-s2-open", "HS-LEAD-S2-OPEN", share),
            "TC-110473-013": existing_case(by_id["TC-110473-013"], "lead-s2-open", "HS-LEAD-S2-OPEN", share),
            "TC-110475-001": existing_case(
                by_id["TC-110475-001"],
                "lead-s2-open",
                "HS-LEAD-S2-OPEN",
                [asked("Strategic Account Manager", "Riley Chen")],
            ),
            "TC-110475-004": existing_case(
                by_id["TC-110475-004"],
                "lead-s2-open",
                "HS-LEAD-S2-OPEN",
                [asked("District manager", "Jordan Hale")],
            ),
            "TC-110475-005": existing_case(by_id["TC-110475-005"], "lead-110475-005", "HS-LEAD-SHARED-DM", description),
            "TC-110476-001": existing_case(
                by_id["TC-110476-001"],
                "lead-110476-001",
                "HS-LEAD-110476-001",
                [stated("Status reason", "Lost")],
            ),
            "TC-110477-001": existing_case(by_id["TC-110477-001"], "lead-110477-001", "HS-LEAD-110477-001", []),
            "TC-110478-001": create_case(
                by_id["TC-110478-001"],
                "HS-LEAD-110478-NEW",
                lead_fields(
                    "HS-LEAD-110478-NEW",
                    "Hale",
                    "Avery Cole",
                    [asked("Email", "hs.lead.110478@example.com")],
                ),
            ),
            "TC-110479-001": {
                "test_case_id": "TC-110479-001",
                "user_story_id": by_id["TC-110479-001"]["user_story_id"],
                "title": by_id["TC-110479-001"]["title"],
                "application": "Sales",
                "use": "existing",
                "blocked": False,
                "record_opened": {
                    "entity": "Opportunity",
                    "field": "Topic",
                    "value": "HS-OPP-110479",
                    "prerequisite_id": "opportunity-110479",
                },
                "creates": {"entity": "Note", "key_field": "Note title", "key_value": "Shared note"},
                "execution_fields": [
                    asked("Note title", "Shared note"),
                    asked("Note text", "Team note"),
                ],
            },
            "TC-110479-003": {
                "test_case_id": "TC-110479-003",
                "user_story_id": by_id["TC-110479-003"]["user_story_id"],
                "title": by_id["TC-110479-003"]["title"],
                "application": "Sales",
                "use": "existing",
                "blocked": False,
                "record_opened": {
                    "entity": "Opportunity",
                    "field": "Topic",
                    "value": "HS-OPP-110479",
                    "prerequisite_id": "opportunity-110479",
                },
                "creates": {"entity": "Task", "key_field": "Subject", "key_value": "Collaboration task"},
                "execution_fields": [req("Subject", "Collaboration task")],
            },
            "TC-121020-001": create_case(
                by_id["TC-121020-001"],
                "HS-LEAD-121020-001",
                [
                    req("Topic", "HS-LEAD-121020-001"),
                    req("Last Name", "Hale"),
                    req("Owner", "Avery Cole"),
                ],
            ),
        }
        dqs.append(user_dq("Sprint_2"))
        dqs.append(note_dq())

    ordered = []
    for case in cases:
        if case["blocked"]:
            row = blocked_case(case)
            if not row["application"]:
                raise SystemExit(f"no application on {case['test_case_id']}")
            ordered.append(row)
            continue
        if case["test_case_id"] not in runnable:
            raise SystemExit(f"unclassified {case['test_case_id']}")
        ordered.append(runnable[case["test_case_id"]])
    return {"feature": "Lead_Scoring", "prerequisites": prerequisites, "cases": ordered}, dqs


def user_dq(sprint: str) -> dict:
    return {
        "id": f"DQ-TD-USER-{sprint}",
        "command": "/create-test-data",
        "condition": "required_field_uncited",
        "blocking": False,
        "owner": "Operator",
        "status": "open",
        "question": "The Sales sitemap does not mark required fields for a system user. Cases that name a district manager, strategic account manager, assignee, or share target keep that name on the case file and do not add a user record to the feature file.",
        "answer": None,
        "created_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "resolved_at": None,
        "scope": sprint,
        "source_path": ".cursor/skills/crm-sitemap-map/SKILL.md",
        "source_locator": "system user",
        "raised_by": "test-data-classifier",
    }


def note_dq() -> dict:
    return {
        "id": "DQ-TD-NOTE-110479",
        "command": "/create-test-data",
        "condition": "required_field_uncited",
        "blocking": False,
        "owner": "Operator",
        "status": "open",
        "question": "TC-110479-001: the Sales sitemap does not mark required fields on a Timeline note. The case names Note title and Note text, and those stay on the case file.",
        "answer": None,
        "created_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "resolved_at": None,
        "scope": "TC-110479-001",
        "source_path": ".cursor/skills/crm-sitemap-map/SKILL.md",
        "source_locator": "Timeline note",
        "raised_by": "test-data-classifier",
    }


def main() -> None:
    pairs = [
        (
            "Sprint_1",
            ROOT / "Sprints/Sprint_1/67 - Lead Scoring & Qualification/2026-12-12_TestCases_67 - Lead Scoring & Qualification.xlsx",
            ROOT / "artifacts/intake/test_data/Lead_Scoring",
        ),
        (
            "Sprint_2",
            ROOT / "Sprints/Sprint_2/67 - Lead Scoring & Qualification/2026-12-12_TestCases_67 - Lead Scoring & Qualification.xlsx",
            ROOT / "artifacts/intake/test_data/Lead_Scoring_Sprint_2",
        ),
    ]
    for sprint, workbook, folder in pairs:
        folder.mkdir(parents=True, exist_ok=True)
        cases = read_cases(workbook)
        payload, dqs = classify(cases, sprint)
        (folder / "2026-12-12-test-data-source-cases.json").write_text(
            json.dumps(cases, indent=2) + "\n", encoding="utf-8"
        )
        (folder / "2026-12-12-test-data.json").write_text(
            json.dumps(payload, indent=2) + "\n", encoding="utf-8"
        )
        register = {
            "schema_version": "1.0",
            "command": "/create-test-data",
            "run_date": "2026-12-12",
            "items": dqs,
        }
        (folder / "2026-12-12-open-dq.json").write_text(
            json.dumps(register, indent=2) + "\n", encoding="utf-8"
        )
        print(sprint, "cases", len(payload["cases"]), "prerequisites", len(payload["prerequisites"]))


if __name__ == "__main__":
    main()
