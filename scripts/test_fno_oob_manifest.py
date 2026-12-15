#!/usr/bin/env python3
"""Scope checks for the Finance and Operations OOB manifest. No network.

Run: python scripts/test_fno_oob_manifest.py
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import yaml  # noqa: E402

import build_fno_oob_manifest as manifest_builder  # noqa: E402

SHEETS = {
    "General Ledger",
    "Accounts Payable",
    "Accounts Receivable",
    "Budgeting",
    "Cash and Bank Management",
    "Credit and Collections",
    "Fixed Assets",
    "Project Mgmt and Accounting",
}


def test_skip_rules() -> None:
    url = "https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/tasks/set-up-sales-tax-codes"
    assert manifest_builder._skip("Set up sales tax codes", url) == ""
    assert "Conceptual" in manifest_builder._skip("General ledger home page", url)
    assert "Intercompany" in manifest_builder._skip("Intercompany accounting setup", url)
    assert "Developer" in manifest_builder._skip("Extend the budget planning layout", url)
    assert "localization" in manifest_builder._skip(
        "Set up sales tax codes",
        "https://learn.microsoft.com/en-us/dynamics365/finance/localizations/russia/example",
    )


def test_budgeting_filter_without_network() -> None:
    source = next(item for item in manifest_builder.SOURCES if item["prefix"] == "BUD")
    toc = {
        "items": [
            {
                "toc_title": "Dynamics 365 Finance",
                "children": [
                    {
                        "toc_title": "Budgeting",
                        "children": [
                            {"toc_title": "Budgeting home page", "href": "budgeting/budgeting-overview"},
                            {"toc_title": "Create budget register entries", "href": "budgeting/budget-register-entries"},
                        ],
                    }
                ],
            }
        ]
    }
    rows = manifest_builder._rows_for(source, toc, set())
    by_page = {row["page"]: row for row in rows}
    assert by_page["Budgeting home page"]["include"] is False
    assert by_page["Create budget register entries"]["include"] is True
    assert by_page["Create budget register entries"]["area_path"] == ""
    assert by_page["Create budget register entries"]["fno_sheet"] == "Budgeting"


def test_written_manifest_matches_the_eight_modules() -> None:
    paths = [
        ROOT / tree / "skills" / "d365-fno-oob-recipes" / "manifest.yaml" for tree in (".claude", ".cursor")
    ]
    assert paths[0].read_bytes() == paths[1].read_bytes()
    data = yaml.safe_load(paths[0].read_text(encoding="utf-8"))
    rows = data["rows"]
    assert len(rows) == 597
    assert sum(1 for row in rows if row["include"]) == 469
    assert {row["fno_sheet"] for row in rows} == SHEETS
    assert {row["url"] for row in rows if not row["area_path"]} == {
        row["url"] for row in rows if row["fno_sheet"] == "Budgeting"
    }
    urls = [row["url"] for row in rows]
    assert len(urls) == len(set(urls))
    included = [row for row in rows if row["include"]]
    assert any(row["page"] == "Create legal entities" for row in included)
    assert any(row["page"] == "Set up sales tax codes" for row in included)
    assert any(row["page"] == "Create a purchase order" for row in included)
    assert all("Subscription billing" not in row["module"] or row["include"] is False for row in rows)
    assert all("/localizations/" not in row["url"] for row in included)
    assert all("dev-itpro" not in row["url"] for row in included)
    assert all("intercompany" not in row["page"].lower() for row in included)
    recipes = paths[0].parent / "recipes"
    assert recipes.is_dir()
    assert list(recipes.glob("*.yaml")) == []


def main() -> int:
    test_skip_rules()
    test_budgeting_filter_without_network()
    test_written_manifest_matches_the_eight_modules()
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
