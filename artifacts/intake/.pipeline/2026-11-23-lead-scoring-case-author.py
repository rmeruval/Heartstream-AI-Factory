"""Author MSD test-case rows for the Lead Scoring user-story CSV.

Case text is written here from the extracted stories and the CRM sitemap.
This file is the authoring input. The public workbook is written by
scripts/msd_test_case_xlsx.py.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SOURCE = "67 - Lead Scoring & Qualification Business Process User Stories.csv"
STORIES_JSON = ROOT / "artifacts" / "intake" / "test_cases" / "2026-11-23-msd-source-stories.json"
OUT = ROOT / "artifacts" / "intake" / "test_cases" / "2026-11-23-msd-test-case-rows.json"
CRM = "Day 2\\CRM\\Lead to Opportunity\\Sales"
ZINFI_AREA = "Day 2\\ISV\\Zinfi"
SESSION = "The tester is a signed-in user with Sales Hub access."
NURTURE = "Nurture (40\u201369)"
AC2_SCORE = (
    "Scores place leads into Sales Ready (70+), "
    + NURTURE
    + ", or Low Priority (below 40)."
)


def pretest(*parts: str) -> str:
    return " ".join(part.strip() for part in (SESSION, *parts) if part.strip())


def case(
    story: dict,
    n: int,
    k: int,
    path: str,
    criterion: str,
    outcome: str,
    setup: str,
    steps: list[tuple[str, str]],
) -> dict:
    story_id = story["id"]
    token = f"AC{n}.{k}"
    title = f"{story_id} {token} — {outcome}"
    description = (
        f"User Story: {story_id} — {story['title']}\n"
        f"Acceptance Criteria: AC{n} {criterion}\n"
        f"Path: {path}"
    )
    test_type = {
        "Happy": "Positive",
        "Conditional": "Negative / Alternate",
        "Negative": "Negative / Control",
    }[path]
    return {
        "scenario_id": story["scenario"],
        "user_story_id": story_id,
        "business_process": story["title"],
        "source_locator": story["locator"],
        "source_story_title": story["title"],
        "happy_path_criteria": [criterion] if path == "Happy" else [],
        "test_case_id": f"{story_id} {token}",
        "test_case_title": title,
        "path_type": path,
        "ac_ids": [f"AC{n}"],
        "ac_text": [criterion],
        "area_path": story["area"],
        "application_isv": story["app"],
        "pretest_setup": setup,
        "preconditions": setup,
        "description": description,
        "test_case_description": description,
        "test_type": test_type,
        "priority": "High",
        "coverage_focus": f"AC{n} {criterion}",
        "provenance": {
            "behavior_id": f"TC-{story_id}-{token}",
            "statement": criterion,
            "source_path": SOURCE,
            "source_locator": f"{story['locator']}#{token}",
            "confidence": "explicit",
        },
        "steps": [
            {"step_action": action, "step_expected": expected}
            for action, expected in steps
        ],
    }


def build() -> dict:
    stories = {
        item["id"]: item
        for item in json.loads(STORIES_JSON.read_text(encoding="utf-8"))["stories"]
    }

    def story(story_id: str, scenario: int, app: str, area: str) -> dict:
        row = stories[story_id]
        return {
            "id": story_id,
            "scenario": scenario,
            "title": row["title"],
            "locator": row["source_locator"],
            "area": area,
            "app": app,
        }

    s464 = story("110464", 1, "CRM", CRM)
    s465 = story("110465", 2, "CRM", CRM)
    s466 = story("110466", 3, "CRM", CRM)
    s467 = story("110467", 4, "CRM", CRM)
    s468 = story("110468", 5, "CRM", CRM)
    s469 = story("110469", 6, "Dynamics 365 / ZINFI", ZINFI_AREA)
    s470 = story("110470", 7, "Dynamics 365 / ZINFI", ZINFI_AREA)
    s471 = story("110471", 8, "CRM", CRM)
    s472 = story("110472", 9, "CRM", CRM)
    s473 = story("110473", 10, "CRM", CRM)
    s474 = story("110474", 11, "CRM", CRM)
    s475 = story("110475", 12, "CRM", CRM)
    s476 = story("110476", 13, "CRM", CRM)
    s477 = story("110477", 14, "CRM", CRM)
    s478 = story("110478", 15, "CRM", CRM)
    s479 = story("110479", 16, "CRM", CRM)
    s416 = story("119416", 17, "CRM", CRM)

    lead = "A lead record already exists."
    cases = [
        case(
            s464, 1, 1, "Happy",
            "Required inquiry details can be entered and saved.",
            "Inquiry details are saved",
            pretest(),
            [
                (
                    "On the Sales Hub sitemap, under Sales, open Leads and choose New.",
                    "New Lead opens on the Lead Form so customer, location, contact, product, deal size, source, installed-base, budget, quantity, and timeline can be entered.",
                ),
                (
                    "Enter customer, location, contact, product, deal size, source, installed-base, budget, quantity, and timeline, then choose Save.",
                    "The required inquiry details are entered and saved.",
                ),
            ],
        ),
        case(
            s464, 2, 1, "Happy",
            "Mandatory fields are checked before qualification.",
            "Mandatory fields are checked before qualification",
            pretest(lead),
            [
                (
                    "Open the saved lead from All Leads.",
                    "The saved lead is open before qualification.",
                ),
                (
                    "Review the mandatory inquiry fields on the lead before choosing Qualify.",
                    "Mandatory fields are checked before qualification.",
                ),
            ],
        ),
        case(
            s464, 3, 1, "Happy",
            "Authorized users can view the saved information.",
            "Authorized user views saved inquiry information",
            pretest("A saved lead already contains the inquiry details."),
            [
                (
                    "Open All Leads and select the saved lead.",
                    "The authorized user can open the saved lead.",
                ),
                (
                    "Read the saved customer, location, contact, product, deal size, source, installed-base, budget, quantity, and timeline on the lead.",
                    "The authorized user can view the saved inquiry information.",
                ),
            ],
        ),
        case(
            s465, 1, 1, "Happy",
            "Users select a source from an agreed list.",
            "A source is selected from the agreed list",
            pretest(lead),
            [
                (
                    "Open the lead and open Lead Source.",
                    "Lead Source is available for the agreed list of web, trade show, external referral, partner, and district manager.",
                ),
                (
                    "Select a source from that agreed list.",
                    "The user selects a source from the agreed list.",
                ),
            ],
        ),
        case(
            s465, 2, 1, "Conditional",
            "A source is required before the lead is qualified.",
            "Qualification waits for a source",
            pretest("A lead already exists with no source selected."),
            [
                (
                    "Open the lead and confirm Lead Source is empty.",
                    "The lead is open with no source selected.",
                ),
                (
                    "Choose Qualify before a source is selected.",
                    "A source is required before the lead is qualified.",
                ),
            ],
        ),
        case(
            s465, 3, 1, "Happy",
            "Leads can be filtered and reported by source.",
            "Leads are filtered and reported by source",
            pretest("A lead already exists with a source selected."),
            [
                (
                    "Open the lead and read the selected Lead Source.",
                    "The selected source is available for filtering and reporting.",
                ),
                (
                    "Filter and report the leads by that source.",
                    "Leads can be filtered and reported by source.",
                ),
            ],
        ),
        case(
            s466, 1, 1, "Happy",
            "Qualification criteria are visible on the lead.",
            "Qualification criteria are visible",
            pretest(lead),
            [
                (
                    "Open the lead.",
                    "The lead is open for a review of budget, timeframe, buyer, quantity, and purchase intent.",
                ),
                (
                    "Review budget, timeframe, buyer, quantity, and purchase intent on the lead.",
                    "The qualification criteria are visible on the lead.",
                ),
            ],
        ),
        case(
            s466, 2, 1, "Negative",
            "Qualification is blocked when required criteria are missing.",
            "Qualification is blocked when criteria are missing",
            pretest("A lead already exists and is missing budget, timeframe, buyer, quantity, or purchase intent."),
            [
                (
                    "Open the incomplete lead.",
                    "The incomplete record is on screen.",
                ),
                (
                    "Choose Qualify.",
                    "Qualify does not finish while a required value is absent.",
                ),
            ],
        ),
        case(
            s466, 3, 1, "Happy",
            "A qualified lead creates or links the relevant sales records.",
            "Qualified lead creates or links sales records",
            pretest("A lead already exists with budget, timeframe, buyer, quantity, and purchase intent."),
            [
                (
                    "Open the lead that has the qualification criteria.",
                    "The lead with budget, timeframe, buyer, quantity, and purchase intent is open.",
                ),
                (
                    "Choose Qualify.",
                    "The qualified lead creates or links the relevant sales records.",
                ),
            ],
        ),
        case(
            s467, 1, 1, "Happy",
            "Inside sales team assigns leads to District manager basis geography and coverage rules.",
            "Lead is assigned to the district manager",
            pretest(lead),
            [
                (
                    "Open the lead and choose Assign.",
                    "Assign Lead opens for the geography and coverage assignment.",
                ),
                (
                    "Under User or team, assign the lead to the district manager for that geography and coverage.",
                    "The Inside Sales team assigns the lead to the district manager on the basis of geography and coverage rules.",
                ),
            ],
        ),
        case(
            s468, 1, 1, "Happy",
            "Eligible partners can be reviewed against agreed selection factors.",
            "Eligible partners are reviewed",
            pretest(lead),
            [
                (
                    "Open the lead that needs a distributor partner.",
                    "The lead is open for partner review.",
                ),
                (
                    "Review eligible partners against geography, expertise, capacity, and the existing customer channel.",
                    "Eligible partners can be reviewed against the agreed selection factors.",
                ),
            ],
        ),
        case(
            s468, 2, 1, "Happy",
            "The district manager can select a partner.",
            "District manager selects a partner",
            pretest(lead),
            [
                (
                    "Open the lead as the district manager.",
                    "The lead is open for the district manager to select a partner.",
                ),
                (
                    "Select the distributor partner.",
                    "The district manager can select a partner.",
                ),
            ],
        ),
        case(
            s468, 3, 1, "Happy",
            "The chosen partner remains visible on the lead.",
            "Chosen partner stays visible",
            pretest("A lead already exists with a partner selected."),
            [
                (
                    "Reopen the lead after the partner is selected.",
                    "The lead opens again after partner selection.",
                ),
                (
                    "Read the chosen partner on the lead.",
                    "The chosen partner remains visible on the lead.",
                ),
            ],
        ),
        case(
            s469, 1, 1, "Conditional",
            "Only approved partner assignments are sent to ZINFI.",
            "Only approved partner assignments are sent",
            pretest("A lead already exists with an approved partner assignment. A separate lead has a partner assignment that is not approved."),
            [
                (
                    "Send the approved partner assignment from Dynamics 365 to ZINFI.",
                    "The approved partner assignment is sent to ZINFI.",
                ),
                (
                    "Confirm the partner assignment that is not approved is left out of that send.",
                    "Only approved partner assignments are sent to ZINFI.",
                ),
            ],
        ),
        case(
            s469, 2, 1, "Happy",
            "The agreed lead and handoff fields are transferred once.",
            "Handoff fields transfer once",
            pretest("A lead already exists with an approved partner assignment and the agreed handoff details."),
            [
                (
                    "Send the agreed lead and handoff fields from Dynamics 365 to ZINFI.",
                    "The agreed lead and handoff fields leave Dynamics 365 for ZINFI.",
                ),
                (
                    "Check whether those same fields are sent a second time.",
                    "The agreed lead and handoff fields are transferred once.",
                ),
            ],
        ),
        case(
            s469, 3, 1, "Happy",
            "Success and failure are logged.",
            "A successful ZINFI send is logged",
            pretest("A lead already exists with an approved partner assignment."),
            [
                (
                    "Complete a successful send of the partner lead from Dynamics 365 to ZINFI.",
                    "The completed handoff records a success entry.",
                ),
            ],
        ),
        case(
            s469, 3, 2, "Negative",
            "Success and failure are logged.",
            "A failed ZINFI send is logged",
            pretest("A lead already exists with an approved partner assignment."),
            [
                (
                    "Complete a failed send of the partner lead from Dynamics 365 to ZINFI.",
                    "The unsuccessful attempt remains available for failure review.",
                ),
            ],
        ),
        case(
            s470, 1, 1, "Happy",
            "Agreed ZINFI statuses map to D365 statuses.",
            "ZINFI status maps to a D365 status",
            pretest("A ZINFI status update already exists for a partner lead."),
            [
                (
                    "Receive an agreed ZINFI status into Dynamics 365 for the partner lead.",
                    "The agreed ZINFI status maps to the D365 status.",
                ),
            ],
        ),
        case(
            s470, 2, 1, "Happy",
            "Updates show the source and last-sync time.",
            "Update shows source and last-sync time",
            pretest("A partner lead already has a ZINFI update."),
            [
                (
                    "Open the partner lead that received the ZINFI update.",
                    "The partner lead with the ZINFI update is open.",
                ),
                (
                    "Read the source and the last-sync time on that update.",
                    "The update shows the source and the last-sync time.",
                ),
            ],
        ),
        case(
            s470, 3, 1, "Negative",
            "Failed or unmatched updates are logged for review.",
            "Failed or unmatched update is logged",
            pretest("A failed or unmatched ZINFI update already exists."),
            [
                (
                    "Receive the failed or unmatched ZINFI update into Dynamics 365.",
                    "The failed or unmatched update is logged for review.",
                ),
            ],
        ),
        case(
            s471, 1, 1, "Happy",
            "Each lead receives a score from the approved criteria and weights.",
            "Lead receives a score from approved criteria",
            pretest("A lead already has timeframe, budget, urgency, installed base, account relationship, deal volume, region, segment, and portfolio values."),
            [
                (
                    "Open the lead that has those scoring values.",
                    "The lead is open with timeframe, budget, urgency, installed base, account relationship, deal volume, region, segment, and portfolio.",
                ),
                (
                    "Read the score calculated from the approved criteria and weights.",
                    "The lead receives a score from the approved criteria and weights.",
                ),
            ],
        ),
        case(
            s471, 2, 1, "Conditional",
            AC2_SCORE,
            "Score of 70 or higher is Sales Ready",
            pretest("A lead already has a score of 70 or higher."),
            [
                (
                    "Open the lead whose score is 70 or higher.",
                    "The open lead has a score of 70 or higher.",
                ),
                (
                    "Read the priority band for that score.",
                    "The score places the lead into Sales Ready (70+).",
                ),
            ],
        ),
        case(
            s471, 2, 2, "Conditional",
            AC2_SCORE,
            "Score from 40 through 69 is Nurture",
            pretest("A lead already has a score from 40 through 69."),
            [
                (
                    "Open the lead whose score is from 40 through 69.",
                    "The open lead has a score from 40 through 69.",
                ),
                (
                    "Read the priority band for that score.",
                    f"The score places the lead into {NURTURE}.",
                ),
            ],
        ),
        case(
            s471, 2, 3, "Conditional",
            AC2_SCORE,
            "Score below 40 is Low Priority",
            pretest("A lead already has a score below 40."),
            [
                (
                    "Open the lead whose score is below 40.",
                    "The open lead has a score below 40.",
                ),
                (
                    "Read the priority band for that score.",
                    "The score places the lead into Low Priority (below 40).",
                ),
            ],
        ),
        case(
            s471, 3, 1, "Conditional",
            "The score recalculates when relevant data changes and users can see the main factors.",
            "Score recalculates when relevant data changes",
            pretest("A lead already has a score and the scoring values."),
            [
                (
                    "Change a scoring value on the lead, such as budget or timeframe.",
                    "A relevant scoring value on the lead has been edited.",
                ),
                (
                    "Read the score after that edit.",
                    "The score recalculates when the relevant data changes.",
                ),
            ],
        ),
        case(
            s471, 3, 2, "Happy",
            "The score recalculates when relevant data changes and users can see the main factors.",
            "User can see the main scoring factors",
            pretest("A lead already has a score."),
            [
                (
                    "Open the lead score.",
                    "The lead score is visible.",
                ),
                (
                    "Read the main factors that produced the score.",
                    "The user can see the main factors.",
                ),
            ],
        ),
        case(
            s472, 1, 1, "Happy",
            "Approved sequence templates can include emails, calls, meetings, tasks, and waits.",
            "Sequence template includes the approved step types",
            pretest(lead),
            [
                (
                    "On the lead, choose Sequences.",
                    "Connect lead to sequence opens for an approved template.",
                ),
                (
                    "Review an approved sequence template for emails, calls, meetings, tasks, and waits.",
                    "The approved sequence template can include emails, calls, meetings, tasks, and waits.",
                ),
            ],
        ),
        case(
            s472, 2, 1, "Happy",
            "Steps are created with owners and due dates.",
            "Sequence steps have owners and due dates",
            pretest("A lead already exists and an approved sequence template is available."),
            [
                (
                    "Connect the lead to the approved sequence template.",
                    "The lead is connected to the approved sequence template.",
                ),
                (
                    "Read the created sequence steps.",
                    "The steps are created with owners and due dates.",
                ),
            ],
        ),
        case(
            s472, 3, 1, "Conditional",
            "A response, qualification, disqualification, or opt-out pauses or stops the sequence as defined.",
            "Response pauses or stops the sequence",
            pretest("A lead is already connected to a sequence."),
            [
                (
                    "Record a response, qualification, disqualification, or opt-out on the connected lead.",
                    "The connected lead shows a response, qualification, disqualification, or opt-out.",
                ),
                (
                    "Read the sequence after that event.",
                    "The sequence pauses or stops as defined for that response, qualification, disqualification, or opt-out.",
                ),
            ],
        ),
        case(
            s473, 1, 1, "Conditional",
            "Users can view and edit only the leads allowed by their role and region.",
            "User views and edits only allowed leads",
            pretest("Leads already exist inside and outside the tester role and region."),
            [
                (
                    "Open Leads as a user limited to one role and region.",
                    "Leads opens for that role and region.",
                ),
                (
                    "View and edit a lead allowed for that role and region, and attempt the same on a lead outside it.",
                    "The user can view and edit only the leads allowed by that role and region.",
                ),
            ],
        ),
        case(
            s473, 2, 1, "Happy",
            "Authorized account and operations roles retain broader access.",
            "Account and operations roles keep broader access",
            pretest("Leads already exist across more than one region."),
            [
                (
                    "Open Leads as an authorized account or operations user.",
                    "Leads opens for the authorized account or operations user.",
                ),
                (
                    "View and edit leads beyond a single region.",
                    "The authorized account and operations roles retain broader access.",
                ),
            ],
        ),
        case(
            s473, 3, 1, "Negative",
            "Unauthorized access is denied.",
            "Unauthorized lead access is denied",
            pretest("A lead already exists outside the tester authorization."),
            [
                (
                    "Attempt to open a lead the user is not allowed to view.",
                    "The unauthorized lead does not open for viewing.",
                ),
                (
                    "Attempt to edit that lead.",
                    "Unauthorized access is denied.",
                ),
            ],
        ),
        case(
            s474, 1, 1, "Happy",
            "An eligible direct lead can be qualified into an opportunity by Inside sales user.",
            "Eligible direct lead qualifies into an opportunity",
            pretest("An eligible direct lead already exists."),
            [
                (
                    "Open the eligible direct lead.",
                    "The eligible direct lead is open for Inside Sales.",
                ),
                (
                    "Qualify the eligible direct lead into an opportunity.",
                    "The Inside Sales user qualifies the eligible direct lead into an opportunity.",
                ),
            ],
        ),
        case(
            s474, 2, 1, "Happy",
            "A quotation can be created and tracked from the opportunity.",
            "Quotation is created and tracked",
            pretest("An opportunity already exists from an eligible direct lead."),
            [
                (
                    "Open the opportunity and open the Quotes tab.",
                    "The opportunity Quotes tab is open.",
                ),
                (
                    "Choose New Quote and keep the quotation available to track.",
                    "A quotation can be created and tracked from the opportunity.",
                ),
            ],
        ),
        case(
            s474, 3, 1, "Happy",
            "Order can be initiated.",
            "Order is initiated",
            pretest("An opportunity already exists from an eligible direct lead."),
            [
                (
                    "From the opportunity for the eligible direct lead, initiate the order.",
                    "The order can be initiated.",
                ),
            ],
        ),
        case(
            s475, 1, 1, "Happy",
            "A corporate account manager can own and classify complex leads.",
            "Corporate account manager owns and classifies the lead",
            pretest("An enterprise, multi-site, multi-state, or global lead already exists."),
            [
                (
                    "Open the complex lead and choose Assign.",
                    "Assign Lead opens for the corporate account manager.",
                ),
                (
                    "Assign the lead to the corporate account manager and classify it.",
                    "The corporate account manager owns and classifies the complex lead.",
                ),
            ],
        ),
        case(
            s475, 2, 1, "Happy",
            "District managers and partners can be assigned with clear responsibilities.",
            "District managers and partners have clear responsibilities",
            pretest("A complex lead already exists."),
            [
                (
                    "On the complex lead, assign the district manager and the partner.",
                    "The district manager and the partner are assigned on the complex lead.",
                ),
                (
                    "Record the responsibility of the district manager and the responsibility of the partner.",
                    "District managers and partners are assigned with clear responsibilities.",
                ),
            ],
        ),
        case(
            s475, 3, 1, "Happy",
            "Notes, activities, and ownership changes are visible to the authorized team.",
            "Notes, activities, and ownership changes stay visible",
            pretest("A complex lead already exists for the authorized team."),
            [
                (
                    "On the lead timeline, enter a note and create an activity.",
                    "The note and the activity are on the lead timeline.",
                ),
                (
                    "Choose Assign, give the lead to another authorized owner, then read the note, the activity, and the ownership change.",
                    "Notes, activities, and ownership changes are visible to the authorized team.",
                ),
            ],
        ),
        case(
            s476, 1, 1, "Happy",
            "Users select a reason from the approved list.",
            "Disqualification reason is selected",
            pretest(lead),
            [
                (
                    "Open the lead and choose Disqualify.",
                    "Disqualify lists Lost, Cannot Contact, No Longer Interested, and Canceled.",
                ),
                (
                    "Select one reason from that approved list.",
                    "The user selects a reason from the approved list.",
                ),
            ],
        ),
        case(
            s476, 2, 1, "Conditional",
            "A reason is required when a lead is disqualified.",
            "Disqualification requires a reason",
            pretest(lead),
            [
                (
                    "Open the lead and choose Disqualify without choosing Lost, Cannot Contact, No Longer Interested, or Canceled.",
                    "Disqualify is open and no reason is selected.",
                ),
                (
                    "Try to disqualify the lead with no reason.",
                    "A reason is required when the lead is disqualified.",
                ),
            ],
        ),
        case(
            s476, 3, 1, "Happy",
            "Disqualified leads can be reported by reason, owner, source, and region.",
            "Disqualified leads are reported by reason, owner, source, and region",
            pretest("A disqualified lead already exists with a reason, owner, source, and region."),
            [
                (
                    "Open the disqualified lead and read its reason, owner, source, and region.",
                    "The disqualified lead shows reason, owner, source, and region.",
                ),
                (
                    "Report disqualified leads by reason, owner, source, and region.",
                    "Disqualified leads can be reported by reason, owner, source, and region.",
                ),
            ],
        ),
        case(
            s477, 1, 1, "Happy",
            "An authorized user can reactivate a disqualified lead.",
            "Authorized user reactivates a disqualified lead",
            pretest("A disqualified lead already exists."),
            [
                (
                    "Open the disqualified lead and choose Reactivate Lead.",
                    "Reactivate Lead is available on the disqualified lead.",
                ),
                (
                    "Reactivate the disqualified lead.",
                    "An authorized user can reactivate the disqualified lead.",
                ),
            ],
        ),
        case(
            s477, 2, 1, "Happy",
            "Previous status, reason, notes, and activities are retained.",
            "Previous status, reason, notes, and activities remain",
            pretest("A disqualified lead already has a previous status, reason, notes, and activities, and it has been reactivated."),
            [
                (
                    "Open the reactivated lead.",
                    "The reactivated lead is open.",
                ),
                (
                    "Read the previous status, reason, notes, and activities.",
                    "Previous status, reason, notes, and activities are retained.",
                ),
            ],
        ),
        case(
            s478, 1, 1, "Conditional",
            "A warning appears when email, phone, contact, customer details match an existing record.",
            "Matching details raise a warning",
            pretest("A lead already exists with email, phone, contact, or customer details."),
            [
                (
                    "Create another lead whose email, phone, contact, or customer details match that record, then save.",
                    "A warning appears when the email, phone, contact, or customer details match an existing record.",
                ),
            ],
        ),
        case(
            s478, 2, 1, "Happy",
            "Users can review the possible match before saving.",
            "User reviews the possible match before saving",
            pretest("Duplicate records found is already open for a possible lead match."),
            [
                (
                    "On Duplicate records found, review the matched lead before saving.",
                    "The user can review the possible match before saving.",
                ),
            ],
        ),
        case(
            s478, 3, 1, "Conditional",
            "Users can continue when the lead is genuinely unique.",
            "User continues when the lead is unique",
            pretest("Duplicate records found is already open and the new lead is genuinely unique."),
            [
                (
                    "On Duplicate records found, choose Ignore and save.",
                    "The user can continue when the lead is genuinely unique.",
                ),
            ],
        ),
        case(
            s479, 1, 1, "Happy",
            "Authorized opportunity team members can add and update shared notes and activities.",
            "Team members add and update shared notes and activities",
            pretest("An opportunity already exists, and the tester is an authorized opportunity team member."),
            [
                (
                    "Open the opportunity and enter a shared note.",
                    "The authorized opportunity team member can add a shared note.",
                ),
                (
                    "Update that shared note and add an activity.",
                    "Authorized opportunity team members can add and update shared notes and activities.",
                ),
            ],
        ),
        case(
            s479, 2, 1, "Conditional",
            "Only one person is identified as the forecast owner.",
            "Only one forecast owner is identified",
            pretest("An opportunity already exists."),
            [
                (
                    "Open the opportunity and read the forecast owner.",
                    "One person is identified as the forecast owner.",
                ),
                (
                    "Check whether any other person is identified as the forecast owner.",
                    "Only one person is identified as the forecast owner.",
                ),
            ],
        ),
        case(
            s479, 3, 1, "Happy",
            "Ownership transfer preserves the collaboration history.",
            "Ownership transfer keeps the collaboration history",
            pretest("An opportunity already exists with shared notes and activities."),
            [
                (
                    "Transfer ownership of the opportunity to another person.",
                    "Ownership of the opportunity moves to the other person.",
                ),
                (
                    "Read the notes and activities that were on the opportunity before the transfer.",
                    "The ownership transfer preserves the collaboration history.",
                ),
            ],
        ),
        case(
            s416, 1, 1, "Happy",
            "Inside sales team assigns leads to corporate account manager",
            "Lead is assigned to the corporate account manager",
            pretest("A validated lead for a large enterprise, multi-state, multi-site, or global customer already exists."),
            [
                (
                    "Open that validated lead and choose Assign.",
                    "Assign Lead opens for the corporate account manager.",
                ),
                (
                    "Under User or team, assign the lead to the corporate account manager.",
                    "The Inside Sales team assigns the lead to the corporate account manager.",
                ),
            ],
        ),
    ]

    criteria = []
    for item in cases:
        ac_id = item["ac_ids"][0]
        text = item["ac_text"][0]
        key = (item["user_story_id"], ac_id, text)
        if key not in {(row["user_story_id"], row["ac_id"], row["text"]) for row in criteria}:
            criteria.append(
                {
                    "user_story_id": item["user_story_id"],
                    "ac_id": ac_id,
                    "text": text,
                    "source_locator": item["source_locator"],
                }
            )
    return {
        "meta": {
            "source_excel": SOURCE,
            "project_label": "User stories",
            "rulebook": "docs/intake/msd-test-case-rulebook.yaml",
            "acceptance_criteria": criteria,
        },
        "cases": cases,
    }


def main() -> None:
    payload = build()
    OUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"cases {len(payload['cases'])} criteria {len(payload['meta']['acceptance_criteria'])}")


if __name__ == "__main__":
    main()
