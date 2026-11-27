"""Author the 2026-11-25 data (19) test-case JSON. One-run artifact, not a factory script."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "artifacts" / "intake" / "test_cases" / "2026-11-25-msd-test-case-rows.json"
ABSENT = "Not stated in the source."
FIELDS = (
    "Actual Close Date, Actual Revenue, Est. close date, Est. revenue, Probability, "
    "Potential Customer, Exchange Rate, Topic, Originating Lead, Owner, Price List, "
    "Priority, Sales Stage, Timeline, Total Amount, Total Tax, Currency, Rating, "
    "Selling Partner, ZINFI Opportunity / Deal ID, Market Segment / Vertical"
)
ROLES = (
    "Former Employee, Colleague, Employee, Referral, Referred by, Child, Spouse/Partner, "
    "Parent, Friend, Champion, Decision Maker, End User, Economic Buyer, Stakeholder, "
    "Influencer, Technical Buyer"
)
GLOBAL = (
    "This applies globally and would be followed consistently across all regions. "
    "Please highlight any regional variations or exceptions that should be considered."
)
# Required to save or to continue. Observed on the Sales Hub forms.
# Account: Company, Account Name, Account Number.
# Contact: Last Name.
# Opportunity: Topic, Currency, Company, Owner.
# Develop: Identify Account.
# Close opportunity dialog: Status reason, Actual revenue, Close date.


def opportunity(topic: str, account: str = "", prefix: str = "Opportunity") -> str:
    lines = [
        f"{prefix} Topic = {topic}",
        f"{prefix} Currency = US Dollar",
        f"{prefix} Company = HSUS",
        f"{prefix} Owner = signed-in user",
    ]
    if account:
        identify = "Identify Account" if prefix == "Opportunity" else f"{prefix} Identify Account"
        lines.append(f"{identify} = {account}")
    return "\n".join(lines)


def account(name: str, number: str, prefix: str = "Account") -> str:
    return (
        f"{prefix} Name = {name}\n"
        f"{prefix} Number = {number}\n"
        f"{prefix} Company = Heartstream US"
    )


def contact(last_name: str, label: str = "Contact Last Name") -> str:
    return f"{label} = {last_name}"


def pretest(data: str, role: str) -> str:
    return (
        "Environment:\n"
        "Signed in to Sales Hub. The Opportunity sheet names App: Sales, Customer Insights.\n\n"
        "Feature enablement and dependencies:\n"
        f"{ABSENT}\n\n"
        "Test Data:\n"
        f"{data}\n\n"
        "Security Roles:\n"
        f"{role}"
    )


def make(
    *,
    scenario: int,
    story: str,
    title: str,
    row: int,
    ac_key: str,
    outcome: str,
    path: str,
    test_type: str,
    criteria: list[tuple[str, str]],
    data: str,
    role: str,
    steps: list[tuple[str, str]],
    locator: str,
) -> dict:
    ac_ids = [item[0] for item in criteria]
    texts = [item[1] for item in criteria]
    return {
        "scenario_id": scenario,
        "user_story_id": story,
        "business_process": title,
        "source_story_title": title,
        "source_locator": locator,
        "test_case_id": f"{story} {ac_key}",
        "test_case_title": f"Verify {outcome}",
        "test_type": test_type,
        "path_type": path,
        "ac_ids": ac_ids,
        "ac_text": texts,
        "happy_path_criteria": texts if path == "Happy" else [],
        "test_case_description": " ".join(texts),
        "priority": "High",
        "pretest_setup": pretest(data, role),
        "preconditions": pretest(data, role),
        "area_path": "",
        "sitemap_entity": "Opportunity",
        "steps": [{"step_action": action, "step_expected": expected} for action, expected in steps],
        "traceability": [
            {"source_type": "AC", "source_reference": ac_id, "related_business_rule": None}
            for ac_id in ac_ids
        ],
    }


def gap(gap_id: str, story: str, category: str, description: str, impact: str, question: str, path: str = "") -> dict:
    return {
        "gap_id": gap_id,
        "user_story_id": story,
        "category": category,
        "description": description,
        "impact": impact,
        "information_required": question,
        "question": question if question.endswith("?") else question.rstrip(".") + "?",
        "status": "BLOCKED",
        "path_type": path,
    }


STORIES = {
    "116767": "Sales users can capture deal-specific contact roles for each opportunity.",
    "116917": "Sales users can create opportunities directly for existing customers.",
    "116918": "Opportunities follow one global sales-stage process.",
    "116920": "Closed opportunities capture complete win-loss details.",
    "116937": "Opportunity communication is visible in timeline.",
}


def build() -> dict:
    cases: list[dict] = []
    s1, s2, s3, s4, s5 = (STORIES[k] for k in ("116767", "116917", "116918", "116920", "116937"))

    cases.append(make(
        scenario=1, story="116767", title=s1, row=2, ac_key="AC1.1",
        outcome="several contacts stay on one opportunity",
        path="Happy", test_type="Positive",
        criteria=[("AC-116767-01", "Users can add multiple contacts to an opportunity.")],
        data=opportunity("HS-TC-Open") + "\n" + contact("HS-TC-Contact", "Contact Last Name already on the opportunity") + "\n" + contact("HS-TC-Contact-2", "Contact Last Name to add"),
        role="sales user",
        locator="data (19).csv#row-2#AC1",
        steps=[
            ("Open the Opportunities sitemap item and switch the view to All Opportunities. In Opportunity Filter by keyword, search for the Opportunity Topic value in Test Data.", "All Opportunities shows a row whose Topic matches the Opportunity Topic value in Test Data."),
            ("Open that opportunity row.", "The form opens, and Identify Contact on Develop already shows the Contact Last Name already on the opportunity from Test Data."),
            ("On the Develop stage, select Identify Contact, choose the contact whose last name is the Contact Last Name to add from Test Data, and save.", "The same opportunity still shows the contact that was already there and also shows the contact that was added."),
        ],
    ))
    cases.append(make(
        scenario=1, story="116767", title=s1, row=2, ac_key="AC2.1",
        outcome="the contact stores a deal-specific role",
        path="Happy", test_type="Positive",
        criteria=[("AC-116767-02", f"Each contact has a deal-specific role such as: {ROLES}.")],
        data=opportunity("HS-TC-Open") + "\n" + contact("HS-TC-Contact"),
        role="sales user",
        locator="data (19).csv#row-2#AC2",
        steps=[
            ("Open Opportunities, switch to All Opportunities, and search Opportunity Filter by keyword for the Opportunity Topic value in Test Data.", "All Opportunities shows the opportunity used for the deal-specific role check."),
            ("Open that opportunity and stay on Summary.", "The contact on the form is the Contact Last Name value in Test Data."),
            ("On the Develop stage, select Identify Decision Maker and choose that contact.", f"Identify Decision Maker is available for the Contact Last Name from Test Data. The story role list to store, if that control exists, is {ROLES}."),
        ],
    ))
    cases.append(make(
        scenario=1, story="116767", title=s1, row=2, ac_key="AC3.1",
        outcome="stakeholders and their roles are shown together",
        path="Happy", test_type="Positive",
        criteria=[("AC-116767-03", "The opportunity clearly shows current stakeholders and their roles.")],
        data=opportunity("HS-TC-Open") + "\n" + contact("HS-TC-Contact", "Contact Last Name of the stakeholder") + "\n" + contact("HS-TC-Contact-2", "Contact Last Name of the decision maker"),
        role="sales user",
        locator="data (19).csv#row-2#AC3",
        steps=[
            ("Open Opportunities, switch to All Opportunities, and open the opportunity whose Topic is the Opportunity Topic value in Test Data.", "Summary shows the stakeholder, which is the Contact Last Name of the stakeholder from Test Data."),
            ("On the Develop stage, read Identify Contact and Identify Decision Maker.", "Identify Contact shows the stakeholder and Identify Decision Maker shows the Contact Last Name of the decision maker from Test Data, on the same opportunity."),
        ],
    ))
    cases.append(make(
        scenario=1, story="116767", title=s1, row=2, ac_key="AC4.1",
        outcome="contact roles follow one global pattern",
        path="Happy", test_type="Positive",
        criteria=[("AC-116767-04", GLOBAL)],
        data=opportunity("HS-TC-Open"),
        role="sales user",
        locator="data (19).csv#row-2#AC4",
        steps=[
            ("Open Opportunities and open the opportunity whose Topic is the Opportunity Topic value in Test Data.", "This contact-role form is the form the story says applies in every region."),
            ("On that form, look for a regional variation of the contact-role behavior.", "The story asks for regional variations, and this opportunity has no separate regional contact-role record."),
        ],
    ))

    cases.append(make(
        scenario=2, story="116917", title=s2, row=3, ac_key="AC1.1",
        outcome="an opportunity is created from an existing account",
        path="Happy", test_type="Positive",
        criteria=[("AC-116917-01", "A user can create an opportunity from an existing account.")],
        data=account("HS-TC-Account", "HS-TC-1001") + "\n" + opportunity("HS-TC-Direct", "HS-TC-Account"),
        role="Sales User",
        locator="data (19).csv#row-3#AC1",
        steps=[
            ("Open the Opportunities sitemap item.", "My Open Opportunities loads, and the search box is Opportunity Filter by keyword."),
            ("Select New.", "Create a new Opportunity record opens a blank opportunity form."),
            ("Enter the Opportunity Topic, Opportunity Currency, and Opportunity Company values from Test Data. On Develop, select Identify Account and choose the account whose name is the Account Name value in Test Data.", "The new opportunity is linked to that existing account and does not start from a lead."),
            ("Save the opportunity.", "The saved opportunity keeps the Opportunity Topic value from Test Data, and Originating Lead is empty."),
        ],
    ))
    cases.append(make(
        scenario=2, story="116917", title=s2, row=3, ac_key="AC2.1",
        outcome="the new opportunity points at that account and contact",
        path="Happy", test_type="Positive",
        criteria=[("AC-116917-02", "The opportunity is linked to the correct account and primary contact.")],
        data=account("HS-TC-Account", "HS-TC-1001") + "\n" + contact("HS-TC-Contact") + "\nPrimary Contact = HS-TC-Contact\n" + opportunity("HS-TC-Direct", "HS-TC-Account"),
        role="Sales User",
        locator="data (19).csv#row-3#AC2",
        steps=[
            ("Open the opportunity whose Topic is the Opportunity Topic value in Test Data. On Develop, select Identify Account and choose the account whose name is the Account Name value in Test Data.", "The header Account shows that account."),
            ("Select Identify Contact and choose the contact whose last name is the Contact Last Name value in Test Data. That contact is also the Primary Contact value in Test Data.", "Summary Contact shows the same contact as the account Primary Contact field."),
        ],
    ))
    cases.append(make(
        scenario=2, story="116917", title=s2, row=3, ac_key="AC3.1",
        outcome="dictionary fields are present on the opportunity form",
        path="Happy", test_type="Positive",
        criteria=[(
            "AC-116917-03",
            "Opportunity fields mentioned in attached excel are captured in opportunity form (HS D365CE_Business_Data_Dictionary.xlsx: https://share.philips.com/:x:/r/sites/ITHeartstreamGreenfieldTransformation/Shared%20Documents/General/UST%20Documentation/CRM/HS%20D365CE_Business_Data_Dictionary.xlsx?d=we89282fb99244c019f898462f86ee84c&csf=1&web=1&e=Upmdhc).",
        )],
        data=opportunity("HS-TC-Open"),
        role="Sales User",
        locator="data (19).csv#row-3#AC3",
        steps=[
            ("Open Opportunities and open the opportunity whose Topic is the Opportunity Topic value in Test Data.", "The opportunity form is open for the dictionary field comparison."),
            (f"Compare the form with these Opportunity sheet display names: {FIELDS}.", "The form was saved using only the required Test Data fields Opportunity Topic, Opportunity Currency, Opportunity Company, and Opportunity Owner. Each listed display name is checked for presence on the form."),
        ],
    ))
    cases.append(make(
        scenario=2, story="116917", title=s2, row=3, ac_key="AC4.1",
        outcome="direct opportunity creation follows one global pattern",
        path="Happy", test_type="Positive",
        criteria=[("AC-116917-04", GLOBAL)],
        data=account("HS-TC-Account", "HS-TC-1001") + "\n" + opportunity("HS-TC-Direct", "HS-TC-Account"),
        role="Sales User",
        locator="data (19).csv#row-3#AC4",
        steps=[
            ("Open Opportunities and select New. Enter the Opportunity Topic value from Test Data. On Develop, select Identify Account and choose the Account Name value from Test Data.", "Creating the opportunity from that existing account is the behavior the story says applies across regions."),
            ("On the saved form, look for a regional exception to that create-from-account behavior.", "The story asks for regional variations, and this opportunity has no regional exception record."),
        ],
    ))

    cases.append(make(
        scenario=3, story="116918", title=s3, row=4, ac_key="AC1.1",
        outcome="opportunity stages follow the agreed sequence",
        path="Happy", test_type="Positive",
        criteria=[("AC-116918-01", "The agreed global stages appear in the correct order.")],
        data=opportunity("HS-TC-Open"),
        role="Sales user",
        locator="data (19).csv#row-4#AC1",
        steps=[
            ("Open Opportunities and open the opportunity whose Topic is the Opportunity Topic value in Test Data.", "The opportunity form shows the business process stage bar."),
            ("Read the stage bar from left to right.", "The opportunity stages run Develop, Propose, Decision, Commit, then Negotiate & Close. Identify and Qualify remain lead-level stages."),
        ],
    ))
    cases.append(make(
        scenario=3, story="116918", title=s3, row=4, ac_key="AC2.1",
        outcome="direct and partner opportunities share core stages",
        path="Happy", test_type="Positive",
        criteria=[("AC-116918-02", "Direct and partner opportunities use the same core stages.")],
        data="\n".join([
            account("HS-TC-Account", "HS-TC-1001", "Direct account"),
            opportunity("HS-TC-Open", "HS-TC-Account", "Direct opportunity"),
            account("HS-TC-Partner", "HS-TC-2002", "Partner account"),
            opportunity("HS-TC-Partner-Opp", "HS-TC-Partner", "Partner opportunity"),
        ]),
        role="Sales user",
        locator="data (19).csv#row-4#AC2",
        steps=[
            ("Open Opportunities and open the opportunity whose Topic is the Direct opportunity Topic value in Test Data. Confirm Identify Account is the Direct account Name value in Test Data, then read the stage bar.", "The direct opportunity shows Develop, Propose, Decision, Commit, and Negotiate & Close."),
            ("Open the opportunity whose Topic is the Partner opportunity Topic value in Test Data. Confirm Identify Account is the Partner account Name value in Test Data, then read the stage bar.", "The partner opportunity shows that same core stage sequence."),
        ],
    ))
    cases.append(make(
        scenario=3, story="116918", title=s3, row=4, ac_key="AC3.1",
        outcome="a stage move keeps a date stamp",
        path="Happy", test_type="Positive",
        criteria=[("AC-116918-03", "Every stage change is date-stamped.")],
        data=account("HS-TC-Account", "HS-TC-1001") + "\n" + opportunity("HS-TC-Open", "HS-TC-Account"),
        role="Sales user",
        locator="data (19).csv#row-4#AC3",
        steps=[
            ("Open the opportunity whose Topic is the Opportunity Topic value in Test Data. Confirm Identify Account is the Account Name value in Test Data, then open the stage bar.", "The current stage is Develop and that stage shows a duration."),
            ("Select Move to the next stage.", "The opportunity leaves Develop for Propose, and the stage that was left keeps a date stamp."),
        ],
    ))
    cases.append(make(
        scenario=3, story="116918", title=s3, row=4, ac_key="AC4.1",
        outcome="the stage sequence follows one global pattern",
        path="Happy", test_type="Positive",
        criteria=[("AC-116918-04", GLOBAL)],
        data=opportunity("HS-TC-Open"),
        role="Sales user",
        locator="data (19).csv#row-4#AC4",
        steps=[
            ("Open the opportunity whose Topic is the Opportunity Topic value in Test Data and open the stage bar used for the global process.", "The stage order on that opportunity is the order the story says every region follows."),
            ("Look on the story and on that opportunity for a named regional stage exception.", "The story asks for regional variations, and this opportunity has no regional stage exception."),
        ],
    ))

    cases.append(make(
        scenario=4, story="116920", title=s4, row=5, ac_key="AC1.1",
        outcome="a won close stores the won outcome",
        path="Happy", test_type="Positive",
        criteria=[
            ("AC-116920-01", "Users can close an Opportunity as Won or Lost."),
            ("AC-116920-02", "The system captures the following details during Opportunity closure:"),
            ("AC-116920-03", "Status Reason: Won, Cancelled, or Outsold."),
            ("AC-116920-04", "Actual Revenue: Mandatory for Won opportunities."),
            ("AC-116920-06", "Close Date: Mandatory."),
            ("AC-116920-08", "Description: Captures additional closure details."),
        ],
        data=opportunity("HS-TC-Close") + "\nStatus reason = Won\nActual revenue = 100.00\nClose date = 2026-11-26",
        role="Sales Manager",
        locator="data (19).csv#row-5#AC1-won",
        steps=[
            ("Open Opportunities, switch to All Opportunities, and open the opportunity whose Topic is the Opportunity Topic value in Test Data.", "The won-close opportunity shows the command bar, including Close as won."),
            ("Select Close as won.", "The Close opportunity dialog opens. Its text is Provide the following information about why this opportunity is being closed."),
            ("In that dialog, set Status reason, Actual revenue, and Close date to the values in Test Data for those fields.", "Status reason, Actual revenue, and Close date hold the Test Data values. Actual revenue and Close date are required on the dialog."),
            ("Select OK.", "The opportunity closes as won."),
        ],
    ))
    cases.append(make(
        scenario=4, story="116920", title=s4, row=5, ac_key="AC1.2",
        outcome="a lost close stores the lost outcome",
        path="Happy", test_type="Positive",
        criteria=[
            ("AC-116920-05", "Lost Revenue: Mandatory for Lost opportunities."),
            ("AC-116920-09", "For Lost opportunities, users must provide a Status Reason and Lost Revenue before closure."),
        ],
        data=opportunity("HS-TC-Lost") + "\nStatus reason = Canceled\nActual revenue = 50.00\nClose date = 2026-11-26",
        role="Sales Manager",
        locator="data (19).csv#row-5#AC1-lost",
        steps=[
            ("Open the opportunity whose Topic is the Opportunity Topic value in Test Data.", "Close as lost is on the command overflow for the lost-close opportunity."),
            ("Select Close as lost.", "The Close opportunity dialog opens for the lost close."),
            ("Set Status reason, Actual revenue, and Close date to the values in Test Data for those fields, then select OK.", "The lost close is stored only after Status reason, Actual revenue, and Close date are filled from Test Data. The story calls the money amount Lost Revenue, and the dialog labels that required field Actual revenue."),
        ],
    ))
    cases.append(make(
        scenario=4, story="116920", title=s4, row=5, ac_key="AC2.1",
        outcome="competitor can be entered when one applies",
        path="Conditional", test_type="Negative / Alternate",
        criteria=[("AC-116920-07", "Competitor: Captured where applicable.")],
        data=opportunity("HS-TC-Close") + "\nCompetitor = Stryker Corporation",
        role="Sales Manager",
        locator="data (19).csv#row-5#AC2-competitor",
        steps=[
            ("Open the opportunity whose Topic is the Opportunity Topic value in Test Data and select Close as won.", "The Close opportunity dialog shows the Competitor field."),
            ("When a competitor applies, enter the Competitor value from Test Data.", "The dialog stores that competitor. The story does not state the rule for when a competitor applies."),
        ],
    ))
    cases.append(make(
        scenario=4, story="116920", title=s4, row=5, ac_key="AC4.1",
        outcome="a closed opportunity keeps its closure facts",
        path="Happy", test_type="Positive",
        criteria=[("AC-116920-10", "Closed opportunities retain their final sales stage, closure date, owner, and closure details for reporting and audit purposes.")],
        data=opportunity("HS-TC-Close") + "\nStatus reason = Won\nActual revenue = 100.00\nClose date = 2026-11-26",
        role="Sales Manager",
        locator="data (19).csv#row-5#AC4",
        steps=[
            ("Open All Opportunities and open the closed opportunity whose Topic is the Opportunity Topic value in Test Data.", "The form still shows the final sales stage, and the Close date, Actual revenue, Status reason, and Opportunity Owner values from Test Data."),
            ("Under Related, open Audit History.", "Audit History is available for the retained closure details of that closed opportunity."),
        ],
    ))
    cases.append(make(
        scenario=4, story="116920", title=s4, row=5, ac_key="AC5.1",
        outcome="closure capture follows one global pattern",
        path="Happy", test_type="Positive",
        criteria=[("AC-116920-11", GLOBAL)],
        data=opportunity("HS-TC-Close") + "\nStatus reason = Won\nActual revenue = 100.00\nClose date = 2026-11-26",
        role="Sales Manager",
        locator="data (19).csv#row-5#AC5",
        steps=[
            ("Open the close dialog on the opportunity whose Topic is the Opportunity Topic value in Test Data.", "The won and lost closure fields on that dialog are the fields the story says apply in every region."),
            ("Look for a named regional closure exception on the story and on that opportunity.", "The story asks for regional variations, and this closure has no regional exception."),
        ],
    ))

    cases.append(make(
        scenario=5, story="116937", title=s5, row=6, ac_key="AC1.1",
        outcome="timeline activities stay in time order",
        path="Happy", test_type="Positive",
        criteria=[("AC-116937-01", "Relevant activities appear chronologically on the opportunity.")],
        data=opportunity("HS-TC-Open") + "\nTimeline note 1 = HS-TC note 1\nTimeline note 1 date = 2026-11-25\nTimeline note 2 = HS-TC note 2\nTimeline note 2 date = 2026-11-26",
        role="Sales User",
        locator="data (19).csv#row-6#AC1",
        steps=[
            ("Open Opportunities and open the opportunity whose Topic is the Opportunity Topic value in Test Data.", "Summary shows the Notes pane for the timeline-order check."),
            ("Read the Timeline wall in the Notes pane and compare the notes with Timeline note 1, Timeline note 1 date, Timeline note 2, and Timeline note 2 date in Test Data.", "Timeline note 1 appears before Timeline note 2 because Timeline note 1 date is earlier than Timeline note 2 date."),
        ],
    ))
    cases.append(make(
        scenario=5, story="116937", title=s5, row=6, ac_key="AC2.1",
        outcome="email, call, meeting, note, and task can be added",
        path="Happy", test_type="Positive",
        criteria=[("AC-116937-02", "Users can create emails, calls, meetings, notes, and tasks.")],
        data=opportunity("HS-TC-Open"),
        role="Sales User",
        locator="data (19).csv#row-6#AC2",
        steps=[
            ("Open the opportunity whose Topic is the Opportunity Topic value in Test Data and open the Timeline in the Notes pane.", "The timeline wall is visible on that opportunity."),
            ("Create one email, one call, one meeting, one note, and one task on that timeline.", "Those five activity types appear on the opportunity timeline. The recorded tour did not name the create commands."),
        ],
    ))
    cases.append(make(
        scenario=5, story="116937", title=s5, row=6, ac_key="AC3.1",
        outcome="a Teams workspace link is available",
        path="Happy", test_type="Positive",
        criteria=[("AC-116937-03", "A Teams workspace can be linked for internal collaboration.")],
        data=opportunity("HS-TC-Open"),
        role="Sales User",
        locator="data (19).csv#row-6#AC3",
        steps=[
            ("Open the opportunity whose Topic is the Opportunity Topic value in Test Data.", "The opportunity form is open for the Teams check."),
            ("Select the tab Chat in Teams right here.", "The Teams tab is available so a Teams workspace can be linked. The pane contents were not recorded."),
        ],
    ))
    cases.append(make(
        scenario=5, story="116937", title=s5, row=6, ac_key="AC4.1",
        outcome="the Copilot opportunity summary can be opened",
        path="Happy", test_type="Positive",
        criteria=[("AC-116937-04", "Users can view the standard Copilot-generated Opportunity summary.")],
        data=opportunity("HS-TC-Open"),
        role="Sales User",
        locator="data (19).csv#row-6#AC4",
        steps=[
            ("Open the opportunity whose Topic is the Opportunity Topic value in Test Data.", "This form is the place the story says the Copilot-generated Opportunity summary appears."),
            ("Open the standard Copilot-generated Opportunity summary.", "The summary for that opportunity is visible. The control was not on the recorded form, so no summary text is in Test Data."),
        ],
    ))

    gaps = [
        gap("GAP-116767-01", "116767", "Missing Testability Information", "Story type not identified.", "cannot choose test depth", "Which story type applies: OOB, Configuration, Customization, Integration, Security, Workflow, Report, or Conversion?"),
        gap("GAP-116917-01", "116917", "Missing Testability Information", "Story type not identified.", "cannot choose test depth", "Which story type applies: OOB, Configuration, Customization, Integration, Security, Workflow, Report, or Conversion?"),
        gap("GAP-116918-01", "116918", "Missing Testability Information", "Story type not identified.", "cannot choose test depth", "Which story type applies: OOB, Configuration, Customization, Integration, Security, Workflow, Report, or Conversion?"),
        gap("GAP-116920-01", "116920", "Missing Testability Information", "Story type not identified.", "cannot choose test depth", "Which story type applies: OOB, Configuration, Customization, Integration, Security, Workflow, Report, or Conversion?"),
        gap("GAP-116937-01", "116937", "Missing Testability Information", "Story type not identified.", "cannot choose test depth", "Which story type applies: OOB, Configuration, Customization, Integration, Security, Workflow, Report, or Conversion?"),
        gap("GAP-116767-02", "116767", "Missing Testability Information", "The opportunity form tour did not record a control that stores the deal-specific contact role list.", "the role list cannot be clicked from the recorded sitemap", "Which opportunity control stores the deal-specific contact roles?"),
        gap("GAP-116918-02", "116918", "Missing Business Data", "The story stage order and the dictionary Sales Stage options are different lists.", "a tester cannot treat both lists as the stage bar", "Should the opportunity stage bar use Develop, Propose, Decision, Commit, Negotiate & Close from the story, or Qualify, Develop, Propose, Close from the dictionary?"),
        gap("GAP-116920-02", "116920", "Missing Business Data", "The story names Lost Revenue for a lost close. The recorded Close opportunity dialog names Actual revenue.", "the lost-close money field label is not one cited name", "Is the lost-close amount the dialog field Actual revenue, or a separate field named Lost Revenue?"),
        gap("GAP-116937-02", "116937", "Missing Testability Information", "The opportunity tour recorded the Timeline wall and did not record the commands that create an email, call, meeting, note, or task on that timeline.", "those five creates cannot be pointed at a recorded control", "Which timeline commands create an email, a call, a meeting, a note, and a task on the opportunity?"),
        gap("GAP-116937-03", "116937", "Missing Testability Information", "A Copilot-generated Opportunity summary was not on the recorded opportunity form.", "the summary control was not observed", "Where on the opportunity does the standard Copilot-generated summary appear?"),
    ]
    meta_ac = []
    for case in cases:
        for ac_id, text in zip(case["ac_ids"], case["ac_text"]):
            meta_ac.append({
                "user_story_id": case["user_story_id"],
                "ac_id": ac_id,
                "text": text,
                "source_locator": case["source_locator"],
            })
    return {
        "meta": {
            "source_excel": "data (19).csv",
            "project_label": "User stories",
            "rulebook": "docs/intake/msd-test-case-rulebook.yaml",
            "acceptance_criteria": meta_ac,
        },
        "cases": cases,
        "gaps": gaps,
    }


if __name__ == "__main__":
    payload = build()
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"cases {len(payload['cases'])} gaps {len(payload['gaps'])}")
