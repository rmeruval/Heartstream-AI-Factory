"""Write Lead Scoring process cases from stated functional steps."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
FEATURE = "67 - Lead Scoring & Qualification"
OUT = ROOT / "Business_Sub_Process" / FEATURE
FLOW = "PF-SA-009 artifacts/canonical/process-flows/67-lead-scoring-and-qualification.md"
IMAGE = "UpdatedProcesFlowDiagrams/Sales/Process Flow Images_Sales/67_Lead_Scoring_and_Qualification.png"


def load_sources() -> dict[str, Path]:
    found: dict[str, Path] = {}
    for sprint in ("Sprint_1", "Sprint_2"):
        base = ROOT / "Sprints" / sprint / FEATURE
        for path in base.rglob("test-case-details.md"):
            found[path.parent.name] = path
    return found


def parse_steps(path: Path) -> list[tuple[str, str]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    start = next(i for i, line in enumerate(lines) if line.strip() == "## Steps")
    steps: list[tuple[str, str]] = []
    action = ""
    expected = ""
    for line in lines[start + 1 :]:
        if line.startswith("## "):
            break
        match = re.match(r"^(\d+)\. (.*)$", line)
        if match:
            if action:
                steps.append((action, expected.strip()))
            action = match.group(2).strip()
            expected = ""
            continue
        exp = re.match(r"^\s+Expected:\s*(.*)$", line)
        if exp and action:
            expected = (expected + " " + exp.group(1).strip()).strip()
    if action:
        steps.append((action, expected.strip()))
    return steps


def render_steps(groups: list[list[tuple[str, str]]]) -> str:
    lines: list[str] = []
    number = 1
    for group in groups:
        if lines:
            lines.append("")
        for action, expected in group:
            lines.append(f"{number}. {action}")
            lines.append(f"   Expected: {expected}")
            number += 1
    return "\n".join(lines)


def manual_checks(case_ids: list[str], sources: dict[str, Path]) -> str:
    blocks: list[str] = []
    for case_id in case_ids:
        path = sources[case_id].parent / "manual-checks.md"
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        parts = re.split(r"\n(?=## )", text)
        for part in parts[1:]:
            if part.startswith("## DQ-TC-APPROVAL-001"):
                continue
            body = part.strip()
            if body:
                blocks.append(body)
    if not blocks:
        return "No manual check was recorded.\n"
    return "\n\n".join(blocks) + "\n"


def write_case(
    case_id: str,
    title: str,
    kind: str,
    activities: str,
    source_ids: list[str],
    pretest: str,
    test_data_line: str,
    steps: str,
    opened: list[str],
    used: list[str],
    use: str,
    checks: str,
) -> None:
    folder = OUT / case_id
    folder.mkdir(parents=True, exist_ok=True)
    sources = ", ".join(source_ids)
    details = f"""# {kind} — {title}

Process Case ID: {case_id}
Feature: {FEATURE}
Kind: {kind}
Flow: {FLOW}
Image: {IMAGE}
Combined from: {sources}

## Description
Feature: {FEATURE} | Process Case ID: {case_id} | Kind: {kind} | Flow activities: {activities}. | Each segment uses the record named by its functional case. | Execution Status: Not Executed

## PreTest Setup
Application: Sales Hub
1) Pretest Setup: {pretest}
2) Test Data: {test_data_line}
3) Security Role: Not Confirmed

## Steps
{steps}
"""
    (folder / "test-case-details.md").write_text(details, encoding="utf-8")
    (folder / "manual-checks.md").write_text(f"# {case_id}\n\n{checks}", encoding="utf-8")
    opened_text = "\n".join(opened) if opened else "None."
    used_text = "\n".join(f"- {row}" for row in used) if used else "None."
    data = f"""# {kind} — {title}

Process Case ID: {case_id}
Application: Sales
Use: {use}

## Record opened
{opened_text}

## Used during execution
{used_text}
"""
    (folder / "test-data.md").write_text(data, encoding="utf-8")


def main() -> None:
    sources = load_sources()
    needed = [
        "TC-110464-001",
        "TC-110467-001",
        "TC-110466-003",
        "TC-110479-003",
        "TC-110478-001",
        "TC-110476-001",
        "TC-110477-001",
        "TC-121020-001",
    ]
    missing = [case_id for case_id in needed if case_id not in sources]
    if missing:
        raise SystemExit(f"missing functional cases: {missing}")
    parsed = {case_id: parse_steps(sources[case_id]) for case_id in needed}
    for case_id, steps in parsed.items():
        if not steps:
            raise SystemExit(f"no steps in {case_id}")

    owner = "# Santhosh Madhavan Andarpillai Krishnakumari (required, tester data, not a story fact; existing Sales user used in place of Avery Cole)"
    write_case(
        "PTC-lead-scoring-001",
        "Capture a lead, assign a district manager, qualify a lead, and add a follow-up task",
        "Core",
        "Lead created, Assign owner, Qualify lead, Opportunity created, Complete sequence of follow-up tasks",
        ["TC-110464-001", "TC-110467-001", "TC-110466-003", "TC-110479-003"],
        "The tester is signed in to Sales. The assignment lead, the qualification lead, and the opportunity already exist. The inquiry lead does not exist yet.",
        "Topic = HS-LEAD-110464-001. Last Name = Hale. Company = HSUS. Owner = # Santhosh Madhavan Andarpillai Krishnakumari. Lead Source = Web. District manager = # Anil Kumar Meda. Subject = Collaboration task.",
        render_steps(
            [
                parsed["TC-110464-001"],
                parsed["TC-110467-001"],
                parsed["TC-110466-003"],
                parsed["TC-110479-003"],
            ]
        ),
        [
            "Lead Topic = HS-LEAD-S1-OPEN",
            "Defined in ../prerequisite-test-data.md. This file does not create that record.",
            "Lead Topic = HS-LEAD-110466-003",
            "Defined in ../prerequisite-test-data.md. This file does not create that record.",
            "Opportunity Topic = HS-OPP-110479",
            "Defined in ../prerequisite-test-data.md. This file does not create that record.",
        ],
        [
            "Topic = HS-LEAD-110464-001 (required, tester data, not a story fact)",
            "Last Name = Hale (required, tester data, not a story fact)",
            f"Company = HSUS (required, tester data, not a story fact)",
            f"Owner = {owner}",
            "Lead Source = Web (asked by this case, tester data, not a story fact)",
            "District manager = # Anil Kumar Meda (asked by this case, tester data, not a story fact; existing Sales user used in place of Jordan Hale)",
            "Subject = Collaboration task (required, tester data, not a story fact)",
        ],
        "existing",
        manual_checks(
            ["TC-110464-001", "TC-110467-001", "TC-110466-003", "TC-110479-003"],
            sources,
        ),
    )
    write_case(
        "PTC-lead-scoring-002",
        "A matching lead shows a duplicate warning and can still be saved",
        "Edge",
        "Duplicate check on email, phone and contact warning shown; representative continues if unique",
        ["TC-110478-001"],
        "The tester is signed in to Sales. A lead with the same email already exists. The new lead does not exist yet.",
        "Topic = HS-LEAD-110478-NEW. Last Name = Hale. Company = HSUS. Owner = # Santhosh Madhavan Andarpillai Krishnakumari. Email = hs.lead.110478@example.com.",
        render_steps([parsed["TC-110478-001"]]),
        [
            "Lead Topic = HS-LEAD-110478-EXISTING",
            "Defined in ../prerequisite-test-data.md. This file does not create that record.",
        ],
        [
            "Topic = HS-LEAD-110478-NEW (required, tester data, not a story fact)",
            "Last Name = Hale (required, tester data, not a story fact)",
            "Company = HSUS (required, tester data, not a story fact)",
            f"Owner = {owner}",
            "Email = hs.lead.110478@example.com (asked by this case, tester data, not a story fact)",
        ],
        "existing",
        manual_checks(["TC-110478-001"], sources),
    )
    write_case(
        "PTC-lead-scoring-003",
        "Disqualify a lead with a reason from the list",
        "Conditional",
        "Lead still viable?, Disqualify lead, Disqualified",
        ["TC-110476-001"],
        "The tester is signed in to Sales. A lead exists that can be disqualified.",
        "Status reason = Lost.",
        render_steps([parsed["TC-110476-001"]]),
        [
            "Lead Topic = HS-LEAD-110476-001",
            "Defined in ../prerequisite-test-data.md. This file does not create that record.",
        ],
        ["Status reason = Lost (asked by this case)"],
        "existing",
        manual_checks(["TC-110476-001"], sources),
    )
    write_case(
        "PTC-lead-scoring-004",
        "Reactivate a disqualified lead and keep its history",
        "Edge",
        "Authorized user reactivates lead; returns to nurture; status, reason, notes and activities retained",
        ["TC-110477-001"],
        "The tester is signed in to Sales. A disqualified lead exists in Closed Leads.",
        "Lead",
        render_steps([parsed["TC-110477-001"]]),
        [
            "Lead Topic = HS-LEAD-110477-001",
            "Defined in ../prerequisite-test-data.md. This file does not create that record.",
        ],
        [],
        "existing",
        manual_checks(["TC-110477-001"], sources),
    )
    write_case(
        "PTC-lead-scoring-005",
        "Qualify a B2C lead without an account",
        "Conditional",
        "Customer type? B2C / B2B, no Account created",
        ["TC-121020-001"],
        "The tester is signed in to Sales. The B2C lead does not exist yet. Company is left empty.",
        "Topic = HS-LEAD-121020-001. Last Name = Hale. Owner = # Santhosh Madhavan Andarpillai Krishnakumari.",
        render_steps([parsed["TC-121020-001"]]),
        [],
        [
            "Topic = HS-LEAD-121020-001 (required, tester data, not a story fact)",
            "Last Name = Hale (required, tester data, not a story fact)",
            f"Owner = {owner}",
        ],
        "create",
        manual_checks(["TC-121020-001"], sources),
    )

    prerequisite = f"""# Prerequisite test data

Feature: {FEATURE}

At execution, search for each key. Use the record when it is found. Create it from the fields below when it is not found. Create each shared record once for this feature. The inquiry lead, the duplicate new lead, and the B2C lead are not created here.

## Lead HS-LEAD-S1-OPEN
Used by: PTC-lead-scoring-001
- Topic = HS-LEAD-S1-OPEN (required, tester data, not a story fact)
- Last Name = Hale (required, tester data, not a story fact)
- Company = HSUS (required, tester data, not a story fact)
- Owner = # Santhosh Madhavan Andarpillai Krishnakumari (required, tester data, not a story fact; existing Sales user used in place of Avery Cole)

## Lead HS-LEAD-110466-003
Used by: PTC-lead-scoring-001
- Topic = HS-LEAD-110466-003 (required, tester data, not a story fact)
- Last Name = Hale (required, tester data, not a story fact)
- Company = HSUS (required, tester data, not a story fact)
- Owner = # Santhosh Madhavan Andarpillai Krishnakumari (required, tester data, not a story fact; existing Sales user used in place of Avery Cole)

## Opportunity HS-OPP-110479
Used by: PTC-lead-scoring-001
- Topic = HS-OPP-110479 (required, tester data, not a story fact)
- Currency = US Dollar (required, tester data, not a story fact)
- Company = HSUS (required, tester data, not a story fact)
- Owner = # Santhosh Madhavan Andarpillai Krishnakumari (required, tester data, not a story fact; existing Sales user used in place of Avery Cole)

## Lead HS-LEAD-110478-EXISTING
Used by: PTC-lead-scoring-002
- Topic = HS-LEAD-110478-EXISTING (required, tester data, not a story fact)
- Last Name = Hale (required, tester data, not a story fact)
- Company = HSUS (required, tester data, not a story fact)
- Owner = # Santhosh Madhavan Andarpillai Krishnakumari (required, tester data, not a story fact; existing Sales user used in place of Avery Cole)
- Email = hs.lead.110478@example.com (asked by this case, tester data, not a story fact)

## Lead HS-LEAD-110476-001
Used by: PTC-lead-scoring-003
- Topic = HS-LEAD-110476-001 (required, tester data, not a story fact)
- Last Name = Hale (required, tester data, not a story fact)
- Company = HSUS (required, tester data, not a story fact)
- Owner = # Santhosh Madhavan Andarpillai Krishnakumari (required, tester data, not a story fact; existing Sales user used in place of Avery Cole)

## Lead HS-LEAD-110477-001
Used by: PTC-lead-scoring-004
- Topic = HS-LEAD-110477-001 (required, tester data, not a story fact)
- Last Name = Hale (required, tester data, not a story fact)
- Company = HSUS (required, tester data, not a story fact)
- Owner = # Santhosh Madhavan Andarpillai Krishnakumari (required, tester data, not a story fact; existing Sales user used in place of Avery Cole)
"""
    (OUT / "prerequisite-test-data.md").write_text(prerequisite, encoding="utf-8")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
