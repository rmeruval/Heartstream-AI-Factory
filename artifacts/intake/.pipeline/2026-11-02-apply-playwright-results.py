"""Apply the built-in browser observations through the register writer."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))

from playwright_register_results import apply_bs_status, apply_ps_result  # noqa: E402

P = "Pass"
F = "Fail / Blocked"
SESSION = [
    ("PS01", P, "The header shows Current company is HSUS."),
    ("PS02", P, "The navigation pane is expanded."),
    ("PS03", P, "Expand all is selected on the Fixed assets module flyout."),
]
CASES = {
    "TC01-P01": [
        ("PS01", P, "The header shows Current company is HSUS."),
        ("PS02", P, "The navigation pane is expanded."),
        ("PS03", P, "Expand all is selected on the Fixed assets module flyout."),
        ("PS04", P, "The page title is Fixed assets -- Finance and Operations."),
        ("PS05", P, "The page title is Fixed assets -- Finance and Operations."),
        ("PS06", P, "The view selector is Standard view."),
        ("PS07", P, "Column headers: Fixed asset number, Name, Fixed asset group, Type, Location, Responsible."),
    ],
    "TC01-P02": SESSION
    + [
        ("PS04", P, "The page title is Fixed assets parameters -- Finance and Operations."),
        ("PS05", P, "The Purchase orders fast tab is open."),
        ("PS06", P, "Fixed assets parameters shows Allow asset acquisition from Purchasing and Create asset during product receipt or invoice posting."),
        ("PS07", P, "The page title is Fixed assets acquired -- Finance and Operations."),
        ("PS08", P, "The view selector is Standard view."),
        ("PS09", P, "Books is open. The page title is Books -- Finance and Operations."),
        ("PS10", P, "The asset book shows Acquisition date."),
        ("PS11", P, "The Depreciation fast tab shows Placed in service."),
    ],
    "TC01-P03": SESSION
    + [
        ("PS04", P, "The page title is Fixed asset groups -- Finance and Operations."),
        ("PS05", P, "The browser title is Fixed asset groups."),
        ("PS06", P, "The view selector is Standard view."),
        ("PS07", P, "Fixed asset groups shows Fixed asset group, Name, Type, and Capitalization threshold."),
    ],
    "TC01-P04": SESSION
    + [
        ("PS04", P, "The page title is Fixed assets -- Finance and Operations."),
        ("PS05", P, "Books is open."),
        ("PS06", P, "The Depreciation fast tab is open."),
        ("PS07", P, "The asset book shows Service life, Depreciation periods, and Expected scrap value."),
    ],
    "TC01-P05": SESSION
    + [
        ("PS04", P, "The page title is Fixed asset posting profiles -- Finance and Operations."),
        ("PS05", P, "The browser title is Fixed asset posting profiles."),
        ("PS06", P, "Column headers: Book, Groupings, Account relation, Main account, Offset account."),
    ],
    "TC01-P06": SESSION
    + [
        ("PS04", P, "The page title is Depreciation profiles -- Finance and Operations."),
        ("PS05", P, "The browser title is Depreciation profiles."),
        ("PS06", P, "The view selector is Standard view."),
        ("PS07", P, "Depreciation profiles shows Method, Straight line service life, and Period frequency."),
        ("PS08", P, "The depreciation proposal dialog is open."),
        ("PS09", P, "The depreciation proposal shows To date, Summarize depreciation, Post journals, Fixed asset group, and Book."),
        ("PS10", P, "Create journal shows Date is not in an open fiscal period."),
        ("PS11", P, "Cancel closed the depreciation proposal dialog."),
        ("PS12", P, "Expand all is selected on the Fixed assets module flyout."),
        ("PS13", P, "The page title is Fixed assets parameters -- Finance and Operations."),
        ("PS14", P, "Fixed assets parameters shows Minimum depreciation amount."),
    ],
    "TC01-P07": SESSION
    + [
        ("PS04", P, "The page title is Fixed assets -- Finance and Operations."),
        ("PS05", F, "Apply filter was not available. Show filters opened a Filter control, then the apply action was not on the page."),
        ("PS06", P, "Column headers include Location."),
        ("PS07", P, "The page title is Fixed assets locations -- Finance and Operations."),
        ("PS08", P, "The browser title is Fixed assets locations."),
        ("PS09", P, "Fixed assets locations shows Location, Name, and Address."),
    ],
    "TC01-P08": SESSION
    + [
        ("PS04", P, "The page title is Fixed assets sold or scrapped -- Finance and Operations."),
        ("PS05", P, "The view selector is Standard view."),
        ("PS06", P, "Books is open from the sold or scrapped action pane."),
        ("PS07", P, "The asset book shows Disposal date and Sales value."),
    ],
    "TC01-P09": SESSION
    + [
        ("PS04", P, "The Fixed asset roll forward dialog is open."),
        ("PS05", P, "The Fixed asset roll forward dialog shows From date, To date, and Currency."),
    ],
    "TC01-P11": [
        ("PS01", P, "The header shows Current company is HSUS."),
        ("PS02", P, "The page title is Data management -- Finance and Operations."),
        ("PS03", P, "Data management shows Import, Export, Data entities, Copy into legal entity, and All projects."),
    ],
    "TC01-P12": SESSION
    + [
        ("PS04", P, "The page title is Fixed assets -- Finance and Operations."),
        ("PS05", P, "Open in Microsoft Office stayed on the Fixed assets list."),
    ],
    "TC01-N01": SESSION
    + [
        ("PS04", P, "The page title is Inventory to fixed assets journal -- Finance and Operations."),
        ("PS05", P, "Column headers: Journal, Name, Journal type, Description, Lines, Posted, In use."),
        ("PS06", P, "The page title is Fixed assets parameters -- Finance and Operations."),
        ("PS07", P, "Fixed assets parameters shows Inventory journal."),
    ],
    "TC01-N02": SESSION
    + [
        ("PS04", P, "The page title is Fixed assets workflows -- Finance and Operations."),
        ("PS05", P, "The browser title is Fixed assets workflows."),
        ("PS06", P, "The view selector is Standard view."),
        ("PS07", P, "Column headers: Status, Default, ID, Name, Association, Type, Instances, Active version."),
    ],
    "TC01-N03": SESSION
    + [
        ("PS04", P, "The page title is Fixed assets -- Finance and Operations."),
        ("PS05", P, "Books is open."),
        ("PS06", P, "The Depreciation fast tab is open."),
        ("PS07", P, "The Depreciation fast tab shows Placed in service."),
    ],
    "TC01-N04": SESSION
    + [
        ("PS04", P, "The page title is Fixed assets parameters -- Finance and Operations."),
        ("PS05", P, "The browser title is Fixed assets parameters."),
        ("PS06", P, "Fixed assets parameters shows Consider capitalization threshold and Capitalization threshold."),
    ],
}


def main() -> int:
    flat = []
    for case_id, steps in CASES.items():
        for step, status, actual in steps:
            flat.append(
                {
                    "test_case_id": case_id,
                    "step": step,
                    "status": status,
                    "actual_result": actual,
                }
            )
    log = ROOT / "artifacts" / "intake" / ".pipeline" / "2026-11-02-playwright-run-log.json"
    log.write_text(
        json.dumps({"signin": False, "browser": "cursor-ide-browser", "results": flat}, indent=2) + "\n",
        encoding="utf-8",
    )
    workbook = ROOT / "artifacts" / "intake" / "2026-11-02-msd-e2e-test-cases.xlsx"
    try:
        for case_id, steps in CASES.items():
            for step, status, actual in steps:
                apply_ps_result(workbook, case_id, step, status, actual)
            apply_bs_status(workbook, case_id)
            print("closed", case_id)
    except PermissionError:
        print("LOCKED")
        return 3
    print("done", len(flat))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
