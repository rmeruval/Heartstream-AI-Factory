#!/usr/bin/env python3
"""One-run author for BPM 5 CRM user stories -> MSD test-case rows JSON."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STORIES = ROOT / "artifacts/intake/test_cases/2026-11-17-msd-source-stories.json"
OUT = ROOT / "artifacts/intake/test_cases/2026-11-17-msd-test-case-rows.json"
SOURCE = "OOB BPM 5 - Contact & Account Management (Customer Master) Business Process USs.csv"

APP_SALES = "Sales Hub"
APP_CS = "Customer Service Hub"

PS_CONTACTS = [
    ("PS01", "Open Contacts.", "The Contacts list is open."),
    (
        "PS02",
        "Read the view heading All Contacts.",
        "The view heading is All Contacts.",
    ),
    (
        "PS03",
        "Read the column headers Company, Full Name, Email, Company Name, Business Phone, and Status.",
        "The column headers are Company, Full Name, Email, Company Name, Business Phone, and Status.",
    ),
]

PS_ACCOUNTS = [
    ("PS01", "Open Accounts.", "The Accounts list is open."),
    ("PS02", "Read the view heading All Accounts.", "The view heading is All Accounts."),
    (
        "PS03",
        "Read the column headers Account Name, Company, Account Number, Main Phone, Address 1: City, Primary Contact, Email (Primary Contact), and Status.",
        "The column headers are Account Name, Company, Account Number, Main Phone, Address 1: City, Primary Contact, Email (Primary Contact), and Status.",
    ),
]

PS_LEADS = [
    ("PS01", "Open Leads.", "The Leads list is open."),
    ("PS02", "Read the view heading All Leads.", "The view heading is All Leads."),
    (
        "PS03",
        "Read the column headers Name, Topic, Owner, Status Reason, and Created On.",
        "The column headers are Name, Topic, Owner, Status Reason, and Created On.",
    ),
]

PS_OPPORTUNITIES = [
    ("PS01", "Open Opportunities.", "The Opportunities list is open."),
    ("PS02", "Read the view heading All Opportunities.", "The view heading is All Opportunities."),
    (
        "PS03",
        "Read the column headers Topic, Potential Customer, Est. close date, Est. revenue, Contact, Account, Probability, and Rating.",
        "The column headers are Topic, Potential Customer, Est. close date, Est. revenue, Contact, Account, Probability, and Rating.",
    ),
]

PS_ORDERS = [
    ("PS01", "Open Orders.", "The Orders list is open."),
    ("PS02", "Read the view heading My Orders.", "The view heading is My Orders."),
    (
        "PS03",
        "Read the column headers Name, Customer, Status Reason, and Total Amount.",
        "The column headers are Name, Customer, Status Reason, and Total Amount.",
    ),
]

PS_QUOTES = [
    ("PS01", "Open Quotes.", "The Quotes list is open."),
    ("PS02", "Read the view heading My Project Service Quotes.", "The view heading is My Project Service Quotes."),
    (
        "PS03",
        "Read the column headers Name, Status, Total amount, Potential Customer, and Created On.",
        "The column headers are Name, Status, Total amount, Potential Customer, and Created On.",
    ),
]

PS_PARTIES = [
    ("PS01", "Open Parties.", "The Parties list is open."),
    ("PS02", "Read the view heading All Parties.", "The view heading is All Parties."),
    (
        "PS03",
        "Read the column headers Party Number, Party Type, Name, First Name, Last Name, and Created On.",
        "The column headers are Party Number, Party Type, Name, First Name, Last Name, and Created On.",
    ),
]

PS_CS_CASES = [
    ("PS01", "Open Cases.", "The Cases list is open."),
    (
        "PS02",
        "Read the column headers Case title, Customer, Status Reason, Priority, and Created On.",
        "The column headers are Case title, Customer, Status Reason, Priority, and Created On.",
    ),
]

NEG_PAT = re.compile(
    r"\b(cannot|can't|blocked|unauthorized|prevented|without the required permission|"
    r"do not create|does not create|are blocked|is blocked|are prevented|is prevented)\b",
    re.I,
)


def split_sentences(text: str) -> list[str]:
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p.strip() for p in parts if p.strip()]


def partition_ac(criteria: list[str]) -> tuple[list[str], list[str]]:
    positive: list[str] = []
    negative: list[str] = []
    for crit in criteria:
        for sent in split_sentences(crit):
            if NEG_PAT.search(sent):
                negative.append(sent)
            else:
                positive.append(sent)
    return positive, negative


def strip_html(text: str) -> str:
    text = html.unescape(text or "")
    text = re.sub(r"<br\s*/?>", " ", text, flags=re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def parse_ac(ac_html: str) -> list[str]:
    text = strip_html(ac_html)
    chunks = re.split(r"\s*(?=\d+\.\s)", text)
    out: list[str] = []
    for chunk in chunks:
        chunk = re.sub(r"^\d+\.\s*", "", chunk).strip()
        if chunk:
            out.append(chunk)
    if not out and text:
        out = [text]
    return out


def parse_role(description: str, area_leaf: str) -> str:
    desc = strip_html(description)
    m = re.search(r"As an?\s+([^,<]+)", desc, re.I)
    if m:
        return m.group(1).strip()
    return area_leaf or "sales user"


def ps_for_story(title: str, criteria: list[str]) -> tuple[list[tuple[str, str, str]], str, str]:
    blob = (title + " " + " ".join(criteria)).lower()
    if "service case" in blob or "service history" in blob or "service records" in blob:
        return PS_CS_CASES, APP_CS, ""
    if "order" in blob and "proceed" in blob:
        return PS_ORDERS, APP_SALES, ""
    if "quotation" in blob or "pricing" in blob:
        return PS_QUOTES, APP_SALES, ""
    if "lead" in blob:
        return PS_LEADS, APP_SALES, ""
    if "opportunity" in blob:
        return PS_OPPORTUNITIES, APP_SALES, ""
    if "contact" in blob and "account" not in blob.split("contact")[0][-20:]:
        if blob.count("contact") >= blob.count("account") or "duplicate" in blob and "contact" in blob:
            return PS_CONTACTS, APP_SALES, ""
    if "party" in blob:
        return PS_PARTIES, APP_SALES, ""
    if "account" in blob or "prospect" in blob or "customer" in blob:
        return PS_ACCOUNTS, APP_SALES, ""
    return PS_ACCOUNTS, APP_SALES, ""


def integration_gap(title: str, criteria: list[str]) -> str:
    blob = (title + " " + " ".join(criteria)).lower()
    gaps: list[str] = []
    if any(t in blob for t in ("erp", "downstream", "zinfi", "synchron")):
        gaps.append("Sitemap not available for downstream ERP integration.")
    if "audit" in blob and "audit history" in blob:
        gaps.append("Audit History tab was left unexplored.")
    return " ".join(gaps)


def make_steps(
    criteria: list[str],
    owner: str,
    app: str,
    ps_pack: list[tuple[str, str, str]],
    gap: str,
) -> list[dict]:
    steps: list[dict] = []
    for i, crit in enumerate(criteria, start=1):
        steps.append(
            {
                "step_number": f"BS{i:02d}",
                "detailed_test_step": crit.rstrip("."),
                "step_owner": owner,
                "application_isv": app,
                "test_data": "",
                "expected_result": crit if crit.endswith(".") else crit + ".",
            }
        )
    if ps_pack and not gap:
        for label, action, expected in ps_pack:
            steps.append(
                {
                    "step_number": label,
                    "detailed_test_step": action,
                    "step_owner": owner,
                    "application_isv": app,
                    "test_data": "",
                    "expected_result": expected,
                    "comments": "",
                }
            )
    elif gap and steps:
        last = steps[-1]
        last["comments"] = gap
    return steps


def positive_title(title: str, criteria: list[str]) -> str:
    if criteria:
        short = criteria[0]
        if len(short) > 72:
            short = short[:69] + "..."
        return short.rstrip(".")
    return title[:72]


def negative_from(crit: str, nseq: int) -> dict:
    title = crit[:72].rstrip(".") + ("..." if len(crit) > 72 else "")
    return {
        "test_case_title": title,
        "coverage_focus": crit,
        "criterion": crit,
        "seq": nseq,
    }


def main() -> None:
    payload = json.loads(STORIES.read_text(encoding="utf-8"))
    cases_out: list[dict] = []
    for story in payload["stories"]:
        sid = story["row"] - 1  # scenario_id sequential from stories order
        scenario_id = payload["stories"].index(story) + 1
        title = story["title"]
        locator = story["source_locator"]
        criteria = parse_ac(story.get("acceptance_criteria") or "")
        pos_criteria, neg_criteria = partition_ac(criteria)
        if not pos_criteria:
            pos_criteria = criteria
        owner = parse_role(story.get("description") or "", story.get("area_path_leaf") or "Sales")
        ps_pack, app, _ = ps_for_story(title, pos_criteria or criteria)
        gap = integration_gap(title, criteria)
        if gap:
            ps_pack = []

        pos_id = f"TC{scenario_id:02d}-P01"
        precond_bits = []
        if "approved account" in strip_html(story.get("description") or "").lower():
            precond_bits.append("An active approved account exists in CRM.")
        if "lead" in title.lower():
            precond_bits.append("A lead with the agreed minimum information exists in CRM.")
        if not precond_bits:
            precond_bits.append("The signed-in user has the role cited on the user story in Sales Hub.")
        preconditions = " ".join(precond_bits)

        pos_case = {
            "scenario_id": scenario_id,
            "business_process": story["business_process"],
            "source_locator": locator,
            "source_story_title": title,
            "happy_path_criteria": pos_criteria,
            "test_case_id": pos_id,
            "test_case_title": positive_title(title, pos_criteria),
            "test_type": "Positive",
            "priority": "High",
            "preconditions": preconditions,
            "coverage_focus": "; ".join(pos_criteria),
            "playwright_gap": gap,
            "provenance": {
                "behavior_id": f"TC-{pos_id}",
                "source_path": SOURCE,
                "source_locator": locator,
                "confidence": "explicit",
            },
            "steps": make_steps(pos_criteria, owner, app, ps_pack, gap),
        }
        cases_out.append(pos_case)

        nseq = 1
        for crit in neg_criteria:
            neg_id = f"TC{scenario_id:02d}-N{nseq:02d}"
            neg = negative_from(crit, nseq)
            cases_out.append(
                {
                    "scenario_id": scenario_id,
                    "business_process": story["business_process"],
                    "source_locator": locator,
                    "source_story_title": title,
                    "happy_path_criteria": [],
                    "test_case_id": neg_id,
                    "test_case_title": neg["test_case_title"],
                    "test_type": "Negative / Control",
                    "priority": "High",
                    "preconditions": preconditions,
                    "coverage_focus": crit,
                    "playwright_gap": "",
                    "provenance": {
                        "behavior_id": f"TC-{neg_id}",
                        "source_path": SOURCE,
                        "source_locator": f"{locator}#ac-control-{nseq:02d}",
                        "confidence": "explicit",
                    },
                    "steps": [
                        {
                            "step_number": "BS01",
                            "detailed_test_step": crit.rstrip("."),
                            "step_owner": owner,
                            "application_isv": app,
                            "test_data": "",
                            "expected_result": crit if crit.endswith(".") else crit + ".",
                        }
                    ],
                }
            )
            nseq += 1

    doc = {
        "meta": {
            "source_excel": SOURCE,
            "project_label": "BPM 5 Contact and Account Management",
        },
        "cases": cases_out,
    }
    OUT.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(cases_out)} cases)")


if __name__ == "__main__":
    main()