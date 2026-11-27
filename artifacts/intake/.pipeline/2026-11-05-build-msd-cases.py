"""Build the 2026-11-05 user-story test-case rows from the extracted stories."""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from msd_test_case_coherence import check_cases_coherence  # noqa: E402
from msd_test_case_distinct import check_cases_distinct  # noqa: E402
from msd_test_case_xlsx import load_rulebook  # noqa: E402
from msd_test_case_xlsx_layout import check_acceptance_coverage  # noqa: E402

STORIES = ROOT / "artifacts" / "intake" / "2026-11-05-msd-source-stories.json"
OUT = ROOT / "artifacts" / "intake" / "2026-11-05-msd-test-case-rows.json"
REGISTER = ROOT / "artifacts" / "intake" / "2026-11-05-msd-open-dq.json"
RULEBOOK = ROOT / "docs" / "intake" / "msd-test-case-rulebook.yaml"
SOURCE = "artifacts/intake/2026-10-30-user-stories-from-transcript-v2.xlsx"
OWNER = "accounting controller"
FNO = "Finance and Operations"
EXCEL = "Excel"
SAP = "SAP / Excel"

# story index -> (app, positive bullet indexes, exception bullet indexes, ps, gap)
# ps is a list of (step, expected) or None


def nav(leaf: str, section: str | None, confirms: list[tuple[str, str]]) -> list[tuple[str, str]]:
    rows = [
        ("Expand the navigation pane.", "The navigation pane is expanded."),
        ("Select Expand all on the Fixed assets module flyout.", "The Fixed assets module flyout is expanded."),
    ]
    if section:
        rows.append((f"Click {leaf} under {section}.", f"The {leaf} page is open."))
    else:
        rows.append((f"Open {leaf}.", f"The {leaf} page is open."))
    rows.extend(confirms)
    return rows


def title(page: str) -> tuple[str, str]:
    return (f"Read the browser title {page}.", f"The browser title is {page}.")


LIST = [
    title("Fixed assets"),
    ("Read the view selector Standard view.", "The view selector is Standard view."),
    (
        "Read the column headers Fixed asset number, Name, Fixed asset group, Type, Location, and Responsible.",
        "The column headers are Fixed asset number, Name, Fixed asset group, Type, Location, and Responsible.",
    ),
]

PLANS: list[dict] = [
    {
        "app": FNO,
        "positive": [0, 1, 2],
        "exceptions": [3],
        "ps": nav("Fixed assets", None, LIST),
        "gap": "Sitemap not available for the company list.",
        "titles": {3: "No entity-specific deviation is raised"},
        "pre": "The fixed asset register is in Finance and Operations for the legal entities in scope.",
    },
    {
        "app": FNO,
        "positive": [0, 1, 2, 3, 4],
        "exceptions": [5],
        "ps": nav(
            "Fixed assets parameters",
            "Setup",
            [
                title("Fixed assets parameters"),
                (
                    "Read Allow asset acquisition from Purchasing.",
                    "Allow asset acquisition from Purchasing is on the Purchase orders fast tab.",
                ),
                (
                    "Read Create asset during product receipt or invoice posting.",
                    "Create asset during product receipt or invoice posting is on the Purchase orders fast tab.",
                ),
                ("Click Fixed assets not acquired under Fixed assets.", "The Fixed assets not acquired list is open."),
                ("Click Fixed assets acquired under Fixed assets.", "The Fixed assets acquired list is open."),
            ],
        ),
        "gap": "Sitemap not available for purchase orders. Post was left unexplored.",
        "titles": {5: "A journal acquisition proposal is not the acquisition route"},
        "pre": "Fixed assets are acquired from a purchase order that uses a procurement category.",
    },
    {
        "app": FNO,
        "positive": [0, 1, 4],
        "exceptions": [2, 3],
        "ps": nav(
            "Fixed assets parameters",
            "Setup",
            [
                title("Fixed assets parameters"),
                ("Read Consider capitalization threshold.", "Consider capitalization threshold is visible."),
                ("Read Capitalization threshold.", "Capitalization threshold is visible."),
            ],
        ),
        "gap": "",
        "titles": {
            2: "An item below the capitalization threshold can still be capitalized",
            3: "A hard threshold parameter is not the only control",
        },
        "data": {0: "USD 5,000", 1: "USD 5,000", 2: "USD 5,000"},
        "pre": "The capitalization threshold is USD 5,000 and is the rule of thumb across all entities.",
    },
    {
        "app": FNO,
        "positive": [0, 2],
        "exceptions": [1, 3],
        "ps": nav(
            "Fixed asset groups",
            "Setup",
            [
                title("Fixed asset groups"),
                ("Read Autonumber fixed assets.", "Autonumber fixed assets is visible on the group."),
                ("Read Type.", "Type is visible on the group."),
            ],
        ),
        "gap": "New was left unexplored.",
        "titles": {
            1: "The US register still requires one default group",
            3: "The user does not type the asset number",
        },
        "data": {0: "lab equipment, computers, and furniture"},
        "pre": "India fixed assets are grouped, and configuration is built around the group.",
    },
    {
        "app": FNO,
        "positive": [1, 2],
        "exceptions": [0],
        "ps": [
            ("Expand the navigation pane.", "The navigation pane is expanded."),
            ("Select Expand all on the Fixed assets module flyout.", "The module flyout is expanded."),
            ("Open Fixed assets.", "The list is open."),
            ("Read the browser title Fixed assets.", "The browser title matches the list."),
            ("Read the view selector Standard view.", "The view selector is Standard view."),
            (
                "Read the column headers Fixed asset number, Name, Fixed asset group, Type, Location, and Responsible.",
                "The listed column headers are visible.",
            ),
            ("Click Books.", "The book form is open."),
            ("Read Service life.", "The useful-period field is visible."),
            ("Read Placed in service.", "The in-service field is visible."),
        ],
        "expected_override": {
            1: "Defaults come from the higher setup.",
            2: "Defaults can be changed before acquisition and at transaction level.",
        },
        "gap": "Sitemap not available for residual value. Sitemap not available for depreciation rate.",
        "titles": {0: "Service life is not maintained only on the group"},
        "pre": "Group and book values act as defaults on the individual asset.",
    },
    {
        "app": FNO,
        "positive": [0, 1],
        "exceptions": [2, 3],
        "ps": nav("Fixed assets", None, LIST)
        + nav(
            "Fixed asset groups",
            "Setup",
            [title("Fixed asset groups"), ("Read Type.", "Type is visible on the group.")],
        )[2:],
        "gap": "",
        "titles": {
            2: "Asset type does not drive reporting or transaction filters",
            3: "The user does not choose the asset type",
        },
        "data": {0: "tangible and intangible", 1: "plant and machinery, computer hardware, goodwill, patent, and trademark"},
        "pre": "Asset type offers tangible and intangible, and the type defaults from the group.",
    },
    {
        "app": FNO,
        "positive": [0, 1, 2],
        "exceptions": [3],
        "ps": nav("Fixed assets", None, [title("Fixed assets")])
        + [
            ("Click Books.", "Books is open for the asset."),
            ("Read Acquisition date.", "Acquisition date is on the book."),
            ("Read Placed in service.", "Placed in service is on the Depreciation fast tab."),
        ],
        "gap": "",
        "titles": {3: "The placed-in-service date can be changed before the asset is acquired"},
        "data": {1: "one or two months"},
        "pre": "The acquisition date and the placed-in-service date are separate dates on the asset.",
    },
    {
        "app": FNO,
        "positive": [0, 2, 3],
        "exceptions": [1],
        "ps": nav(
            "Fixed asset additions",
            None,
            [
                title("Fixed asset additions"),
                ("Read Addition number.", "Addition number is visible."),
                ("Read Acquisition date.", "Acquisition date is visible."),
                ("Read Unit cost.", "Unit cost is visible."),
                ("Read Quantity.", "Quantity is visible."),
                ("Read Total cost.", "Total cost is visible."),
            ],
        ),
        "gap": "",
        "titles": {1: "The addition is not a spare, a consumable, or a write-off"},
        "pre": "A later addition extends the useful life of an existing asset.",
    },
    {
        "app": FNO,
        "positive": [0, 1, 2, 3, 4],
        "exceptions": [5],
        "ps": nav(
            "Fixed assets parameters",
            "Setup",
            [title("Fixed assets parameters"), ("Read Minimum depreciation amount.", "Minimum depreciation amount is visible.")],
        )
        + [
            ("Click Depreciation profiles under Setup.", "The Depreciation profiles page is open."),
            ("Read the browser title Depreciation profiles.", "The browser title is Depreciation profiles."),
            ("Read Method.", "Method includes Straight line service life."),
            ("Click Create depreciation proposal under Journal entries.", "The Create depreciation proposal dialog is open."),
            ("Read To date.", "To date is on the dialog."),
            ("Read Fixed asset number.", "Fixed asset number is on the dialog."),
            ("Read Fixed asset group.", "Fixed asset group is on the dialog."),
            ("Read Book.", "Book is on the dialog."),
        ],
        "gap": "Lines was left unexplored. Post was left unexplored.",
        "titles": {5: "A workflow approval is not required for the depreciation run"},
        "step_override": {5: "Confirm the depreciation run does not require a separate workflow."},
        "data": {1: "zero"},
        "pre": "Depreciation is calculated monthly on a straight-line basis, and the minimum depreciation amount is zero.",
    },
    {
        "app": EXCEL,
        "positive": [0, 1, 2, 3, 4],
        "exceptions": [],
        "ps": None,
        "gap": "Sitemap not available for Excel.",
        "pre": "Each asset has a physical location that can include a responsible person and a department.",
    },
    {
        "app": EXCEL,
        "positive": [0, 1],
        "exceptions": [2],
        "ps": None,
        "gap": "Sitemap not available for Excel.",
        "titles": {2: "Invoice OCR is not required to create the assets"},
        "data": {0: "20 to 30"},
        "pre": "A user can open the fixed asset list in Excel and upload many assets.",
    },
    {
        "app": FNO,
        "positive": [0, 1, 2, 4, 5, 6],
        "exceptions": [3],
        "ps": [
            ("Expand the navigation pane.", "The navigation pane is expanded."),
            ("Select Expand all on the Fixed assets module flyout.", "The module flyout is expanded."),
            ("Click Books under Setup.", "The setup page is open."),
            ("Read the browser title Books.", "The browser title matches the setup page."),
            ("Read Derived books.", "The derived fast tab is visible."),
        ],
        "expected_override": {
            0: "Holding-company GAAP is stored on that layer.",
            1: "Local GAAP for the region is stored separately. The India tax layer is the one called out.",
            2: "The amount continues through to the local layers.",
            4: "Extra layers can be attached by default at group level so they are created with the asset.",
            5: "Depreciation, adjustments, and the acquisition follow onto the layers that are configured.",
            6: "Whether the local layers are in scope on day 1 is still to be confirmed with BDO.",
        },
        "gap": "Post was left unexplored.",
        "titles": {3: "A secondary-book entry does not flow back to the primary book"},
        "data": {0: "US GAAP", 1: "India tax book"},
        "pre": "A primary book holds the holding-company GAAP, and secondary books hold local GAAP.",
    },
    {
        "app": FNO,
        "positive": [0, 1, 2],
        "exceptions": [],
        "ps": nav("Add reporting currency amounts to fixed asset books", "Setup", []),
        "gap": "Lines was left unexplored.",
        "pre": "An imported asset can be acquired in a transaction currency that differs from the reporting currency.",
    },
    {
        "app": FNO,
        "positive": [0, 1, 2, 3, 4],
        "exceptions": [],
        "ps": nav(
            "Fixed asset posting profiles",
            "Setup",
            [
                title("Fixed asset posting profiles"),
                ("Read Main account.", "Main account is a ledger-account column."),
                ("Read Offset account.", "Offset account is a ledger-account column."),
            ],
        ),
        "gap": "Post was left unexplored.",
        "data": {1: "acquisition, acquisition adjustment, depreciation, depreciation adjustment, and scrap"},
        "pre": "The posting profile defaults the main account and the offset account at book level.",
    },
    {
        "app": FNO,
        "positive": [1, 2, 4],
        "exceptions": [0, 3],
        "ps": nav("Fixed assets sold or scrapped", "Fixed assets", []),
        "gap": "Post was left unexplored.",
        "titles": {
            0: "Assets are scrapped rather than sold",
            3: "Scrapped assets are disposed at zero",
        },
        "pre": "A scrap transaction derecognizes the asset and reverses accumulated depreciation.",
    },
    {
        "app": EXCEL,
        "positive": [0, 1, 2, 3],
        "exceptions": [],
        "ps": None,
        "gap": "Sitemap not available for Excel.",
        "pre": "The roll-forward shows acquisitions, disposals, placed-in-service date, service life, period depreciation, and net book value at disposal.",
    },
    {
        "app": FNO,
        "positive": [0, 1, 2],
        "exceptions": [],
        "ps": nav(
            "Create depreciation proposal",
            "Journal entries",
            [
                ("Read To date.", "To date is on the dialog."),
                ("Read Fixed asset number.", "Fixed asset number is on the dialog."),
                ("Read Fixed asset group.", "Fixed asset group is on the dialog."),
                ("Read Book.", "Book is on the dialog."),
            ],
        ),
        "gap": "",
        "pre": "Assets where depreciation is not running are identified when the depreciation proposal is run.",
    },
    {
        "app": SAP,
        "positive": [0, 1, 3, 4],
        "exceptions": [2],
        "ps": None,
        "gap": "Sitemap not available for SAP. Sitemap not available for Excel.",
        "titles": {2: "Useful life stays the full life"},
        "pre": "Existing SAP assets are loaded by Excel data migration.",
    },
]


def answer_application() -> None:
    payload = json.loads(REGISTER.read_text(encoding="utf-8"))
    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    for item in payload["items"]:
        if item.get("id") == "DQ-TC-APP-001" and item.get("status") == "open":
            item["status"] = "answered"
            item["answer"] = "Finance and Operations"
            item["resolved_at"] = now
    REGISTER.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def step(number: str, text: str, expected: str, app: str, test_data: str = "") -> dict:
    return {
        "step_number": number,
        "detailed_test_step": text,
        "step_owner": OWNER,
        "application_isv": app,
        "test_data": test_data,
        "expected_result": expected,
    }


def imperative(bullet: str) -> str:
    text = bullet.strip().rstrip(".")
    if len(text) > 1:
        text = text[0].upper() + text[1:]
    return text + "."


def build() -> dict:
    payload = json.loads(STORIES.read_text(encoding="utf-8"))
    stories = payload["stories"]
    if len(stories) != len(PLANS):
        raise SystemExit(f"story count {len(stories)} != plans {len(PLANS)}")
    cases: list[dict] = []
    missing_exception: list[dict] = []
    for index, story in enumerate(stories):
        plan = PLANS[index]
        bullets = story["acceptance_criteria_bullets"]
        scenario = index + 1
        app = plan["app"]
        locator = story["source_locator"]
        title_text = story["title"]
        data = plan.get("data") or {}
        positive_steps = []
        for offset, bullet_index in enumerate(plan["positive"], start=1):
            bullet = bullets[bullet_index]
            positive_steps.append(
                step(
                    f"BS{offset:02d}",
                    plan.get("step_override", {}).get(bullet_index, imperative(bullet)),
                    plan.get("expected_override", {}).get(bullet_index, bullet),
                    app,
                    data.get(bullet_index, ""),
                )
            )
        if plan["ps"]:
            for offset, (text, expected) in enumerate(plan["ps"], start=1):
                positive_steps.append(step(f"PS{offset:02d}", text, expected, app))
        positive_criteria = [bullets[i] for i in plan["positive"]]
        cid = f"TC{scenario:02d}-P01"
        cases.append(
            {
                "scenario_id": scenario,
                "business_process": title_text,
                "source_locator": locator,
                "source_story_title": title_text,
                "happy_path_criteria": positive_criteria,
                "test_case_id": cid,
                "test_case_title": title_text,
                "test_type": "Positive",
                "priority": "High",
                "preconditions": plan["pre"],
                "coverage_focus": "; ".join(positive_criteria),
                "playwright_gap": plan["gap"],
                "provenance": {
                    "behavior_id": f"TC-{cid}",
                    "source_path": SOURCE,
                    "source_locator": locator,
                    "confidence": "explicit",
                },
                "steps": positive_steps,
            }
        )
        if not plan["exceptions"]:
            missing_exception.append(story)
        for seq, bullet_index in enumerate(plan["exceptions"], start=1):
            bullet = bullets[bullet_index]
            nid = f"TC{scenario:02d}-N{seq:02d}"
            cases.append(
                {
                    "scenario_id": scenario,
                    "business_process": title_text,
                    "source_locator": locator,
                    "source_story_title": title_text,
                    "happy_path_criteria": [],
                    "test_case_id": nid,
                    "test_case_title": plan["titles"][bullet_index],
                    "test_type": "Negative / Control",
                    "priority": "High",
                    "preconditions": plan["pre"],
                    "coverage_focus": bullet,
                    "playwright_gap": "",
                    "provenance": {
                        "behavior_id": f"TC-{nid}",
                        "source_path": SOURCE,
                        "source_locator": f"{locator}#ac-{bullet_index + 1}",
                        "confidence": "explicit",
                    },
                    "steps": [
                        step(
                            "BS01",
                            plan.get("step_override", {}).get(bullet_index, imperative(bullet)),
                            bullet,
                            app,
                            data.get(bullet_index, ""),
                        )
                    ],
                }
            )
    return {"stories": stories, "cases": cases, "missing_exception": missing_exception}


def add_exception_rows(stories: list[dict]) -> None:
    payload = json.loads(REGISTER.read_text(encoding="utf-8"))
    existing = {item.get("id") for item in payload["items"]}
    now = datetime.now(timezone.utc).replace(microsecond=0).isoformat()
    for story in stories:
        item_id = f"DQ-TC-EXC-{int(story['row']):03d}"
        if item_id in existing:
            continue
        payload["items"].append(
            {
                "id": item_id,
                "command": "/generate-test-cases-from-user-stories",
                "condition": "missing_exception_evidence",
                "blocking": False,
                "owner": "Operator",
                "status": "open",
                "question": (
                    f"{story['title']} states no constraint, negative, or boundary. "
                    "What does the business do when that step fails?"
                ),
                "answer": None,
                "created_at": now,
                "resolved_at": None,
                "scope": story["source_locator"],
                "source_path": SOURCE,
                "source_locator": story["source_locator"],
                "raised_by": "msd-test-case-extractor",
            }
        )
    REGISTER.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    answer_application()
    built = build()
    rulebook = load_rulebook(RULEBOOK)
    cases = built["cases"]
    coverage, _ = check_acceptance_coverage(cases, rulebook)
    coherence, _ = check_cases_coherence(cases, rulebook)
    distinct = check_cases_distinct(cases, rulebook)
    problems = coverage + coherence + distinct
    if problems:
        print("\n".join(problems))
        return 1
    add_exception_rows(built["missing_exception"])
    document = {
        "meta": {
            "source_excel": SOURCE,
            "project_label": "User stories",
            "application_answer": "Finance and Operations",
            "application_dq": "DQ-TC-APP-001",
        },
        "cases": cases,
    }
    OUT.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUT} cases={len(cases)} missing_exception={len(built['missing_exception'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
