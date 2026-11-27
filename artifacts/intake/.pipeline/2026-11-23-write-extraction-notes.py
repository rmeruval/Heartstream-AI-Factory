"""Write the extraction notes for the 2026-11-23 lead-scoring test cases."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
rows = json.loads(
    (ROOT / "artifacts/intake/test_cases/2026-11-23-msd-test-case-rows.json").read_text(
        encoding="utf-8"
    )
)
stories = json.loads(
    (ROOT / "artifacts/intake/test_cases/2026-11-23-msd-source-stories.json").read_text(
        encoding="utf-8"
    )
)["stories"]
lines = [
    "# User Story Excel to user-story test case extraction",
    "",
    "Intake-safety exit 0. Runtime contract is `docs/intake/msd-test-case-rulebook.yaml`. The bootstrap execution-plan workbook was not opened.",
    "",
    "## Metadata",
    "",
    "| Field | Value |",
    "| --- | --- |",
    "| User Story Excel | `67 - Lead Scoring & Qualification Business Process User Stories.csv` |",
    "| MSD rulebook | `docs/intake/msd-test-case-rulebook.yaml` |",
    "| Source story rulebook | `docs/intake/user-story-csv-rulebook.yaml` |",
    "| Iteration | 1 |",
    "| Date | 2026-11-23 |",
    "",
    "## Source stories",
    "",
    "| Locator | ID | Title | Area Path | Cases | Confidence |",
    "| --- | --- | --- | --- | --- | --- |",
]
for story in stories:
    count = sum(1 for case in rows["cases"] if case["user_story_id"] == story["id"])
    lines.append(
        "| {locator} | {id} | {title} | {area} | {count} | explicit |".format(
            locator=story["source_locator"],
            id=story["id"],
            title=story["title"],
            area=story["area_path"],
            count=count,
        )
    )
lines.extend(
    [
        "",
        "Numbered acceptance criteria were inside one HTML cell. Each stated number is one criterion. No criterion was added.",
        "",
        "## Supplemental inputs",
        "",
        "No consultant workbook, clarification file, workshop knowledge base, transcript, SDD, FDD, or ADO discussion was attached. Secondary text was not used. Recorded as non-blocking `DQ-MSDTC-OPT-001`.",
        "",
        "## Cases",
        "",
        "| Scenario | Test case | Path | Criterion |",
        "| --- | --- | --- | --- | --- |",
    ]
)
for case in rows["cases"]:
    lines.append(
        "| {scenario} | {title} | {path} | {criterion} |".format(
            scenario=case["scenario_id"],
            title=case["test_case_title"],
            path=case["path_type"],
            criterion=case["ac_text"][0],
        )
    )
lines.extend(
    [
        "",
        "## Precondition alignment",
        "",
        "PreTest Setup holds the signed-in Sales Hub session and a record the criterion already assumes. Sign-in is not repeated as a step. Navigation that is the action under test stays a step. Sitemap names used for CRM leads come from the Sales Hub lead, opportunity, quote, sequence, assign, disqualify, reactivate, and duplicate-detection observations. ZINFI has no recorded sitemap control, so those steps use the story words.",
        "",
        "## Application",
        "",
        "CRM area-path stories cite CRM. The two ZINFI stories cite Dynamics 365 and ZINFI. No story was left without a cited application.",
        "",
        "## Workflow status",
        "",
        "`workflow_status: BLOCKED`",
        "",
        "blocking_row_count: 1",
        "",
        "open_blocking_ids: DQ-TC-APPROVAL-001",
        "",
        "gate_reason: open_blocking",
        "",
        "Shape status is PASS. The Azure DevOps push waits for Approve or waive.",
        "",
        "Action Required:",
        "Answer or waive DQ-TC-APPROVAL-001.",
        "",
    ]
)
out = ROOT / "artifacts/intake/test_cases/2026-11-23-msd-test-case-extraction.md"
out.write_text("\n".join(lines), encoding="utf-8")
print(out)
