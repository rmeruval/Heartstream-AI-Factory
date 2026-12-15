#!/usr/bin/env python3
"""Build the Finance and Operations OOB coverage manifest from Microsoft Learn.

The manifest is the scope a later batch reviews before any recipe is written.
It does not write recipes.

Modules are the eight sheet names in FNO.xlsx. Area Paths.xlsx (Details sheet,
Day2 > Finance) decides which of those processes are workshop processes, and
which Learn pages outside a Finance module TOC those sheets still require
(sales tax, purchase orders, sales orders, and one legal-entity task).

Usage:
    python scripts/build_fno_oob_manifest.py            # fetch Learn TOCs, write manifest
    python scripts/build_fno_oob_manifest.py --report   # coverage vs recipes
    python scripts/build_fno_oob_manifest.py --report --list-open

Learn text is data. This script only reads titles and hrefs from toc.json.
Do not pass --force after a recipe batch has started: --force renumbers ids.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path
from typing import Any
from urllib.parse import urljoin, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import oob_recipes  # noqa: E402

SKILL = "d365-fno-oob-recipes"
MANIFESTS = [ROOT / tree / "skills" / SKILL / "manifest.yaml" for tree in (".claude", ".cursor")]
MANIFEST = MANIFESTS[0]
RECIPE_DIR = ROOT / ".claude" / "skills" / SKILL / "recipes"
FINANCE_TOC = "https://learn.microsoft.com/en-us/dynamics365/finance/toc.json"
SCM_TOC = "https://learn.microsoft.com/en-us/dynamics365/supply-chain/toc.json"
PMA_TOC = "https://learn.microsoft.com/en-us/dynamics365/project-operations/toc.json"
RETRIEVED = "2026-12-11"

# Sheet names are the FNO.xlsx workbook tabs. Area-path text is Node3 > Node4
# from sources/workbooks/Area Paths.xlsx, Details sheet, domain Finance.
GL_PATH = "Hire to Retire > General Ledger; Record to Report > General Ledger"
AP_PATH = "Procure to Pay > Accounts Payable"
AR_PATH = "Order to Cash > Accounts Receivable"
CC_PATH = "Order to Cash > Credit and Collections"
CBM_PATH = "Record to Report > Cash and Bank Management"
FA_PATH = "Acquire to Retire > Fixed Assets"
PMA_PATH = "Record to Report > Project Management and Accounting"
NOT_A_MODULE = (
    "Out of scope: Area Paths.xlsx lists this outside the eight FNO.xlsx modules"
)

# (prefix, fno sheet, area path, toc, root title, parent title or "", filters)
# parent "" means the first TOC node with that exact title.
SOURCES: list[dict[str, Any]] = [
    {
        "prefix": "GL",
        "fno_sheet": "General Ledger",
        "area_path": GL_PATH,
        "toc": FINANCE_TOC,
        "root": "General ledger",
        "parent": "Dynamics 365 Finance",
        "drop_children": ["Consolidations and eliminations", "Audit workbench"],
        "drop_reason": NOT_A_MODULE,
    },
    {
        # FNO.xlsx General Ledger TC001 opens Organization administration > Legal entities.
        # The rest of that TOC is not one of the eight modules.
        "prefix": "GL",
        "fno_sheet": "General Ledger",
        "area_path": GL_PATH,
        "toc": FINANCE_TOC,
        "root": "Organizations and organizational hierarchies",
        "parent": "Organization administration",
        "page_titles": ["Create legal entities"],
    },
    {
        # Area Paths: Record to Report > Tax Management, and Order to Cash >
        # Payment, Tax and Regulatory Compliance. The pages sit under
        # Globalization Studio > Tax > Sales tax. Country packs stay out.
        "prefix": "TAX",
        "fno_sheet": "General Ledger",
        "area_path": (
            "Record to Report > Tax Management; "
            "Order to Cash > Payment, Tax and Regulatory Compliance"
        ),
        "toc": FINANCE_TOC,
        "root": "Sales tax",
        "parent": "Tax",
    },
    {
        "prefix": "AP",
        "fno_sheet": "Accounts Payable",
        "area_path": AP_PATH,
        "toc": FINANCE_TOC,
        "root": "Accounts payable",
        "parent": "Dynamics 365 Finance",
    },
    {
        # FNO.xlsx Accounts Payable TC002 confirms a purchase order.
        # Area Paths also lists Procure to Pay > Procurement and Sourcing.
        # Only the purchase-order branches. Not catalogs, RFQs, or vendor collaboration.
        "prefix": "PO",
        "fno_sheet": "Accounts Payable",
        "area_path": AP_PATH + "; Procure to Pay > Procurement and Sourcing",
        "toc": SCM_TOC,
        "root": "Procurement and sourcing",
        "parent": "Dynamics 365 Supply Chain Management",
        "only_children": [
            "Purchase orders",
            "Purchase order creation",
            "Procurement and sourcing workflows",
        ],
    },
    {
        "prefix": "AR",
        "fno_sheet": "Accounts Receivable",
        "area_path": AR_PATH,
        "toc": FINANCE_TOC,
        "root": "Accounts receivable",
        "parent": "Dynamics 365 Finance",
        "hand_off_children": ["Credit and collections"],
        "drop_children": ["Subscription billing"],
        "drop_reason": NOT_A_MODULE,
    },
    {
        "prefix": "CC",
        "fno_sheet": "Credit and Collections",
        "area_path": CC_PATH,
        "toc": FINANCE_TOC,
        "root": "Credit and collections",
        "parent": "Accounts receivable",
    },
    {
        # FNO.xlsx Accounts Receivable TC002 confirms, picks, packs, and invoices a sales order.
        # Area Paths also lists Order to Cash > Sales and Order Management.
        "prefix": "SO",
        "fno_sheet": "Accounts Receivable",
        "area_path": AR_PATH + "; Order to Cash > Sales and Order Management",
        "toc": SCM_TOC,
        "root": "Sales orders",
        "parent": "Sales and marketing",
    },
    {
        # FNO.xlsx has this sheet. Area Paths.xlsx Finance has no Budgeting node.
        "prefix": "BUD",
        "fno_sheet": "Budgeting",
        "area_path": "",
        "toc": FINANCE_TOC,
        "root": "Budgeting",
        "parent": "Dynamics 365 Finance",
    },
    {
        "prefix": "CBM",
        "fno_sheet": "Cash and Bank Management",
        "area_path": CBM_PATH,
        "toc": FINANCE_TOC,
        "root": "Cash and bank management",
        "parent": "Dynamics 365 Finance",
    },
    {
        "prefix": "FA",
        "fno_sheet": "Fixed Assets",
        "area_path": FA_PATH,
        "toc": FINANCE_TOC,
        "root": "Fixed assets",
        "parent": "Dynamics 365 Finance",
    },
    {
        # The F&O module menu is Project management and accounting.
        # Learn documents that menu under Project Operations for manufacturing.
        # Project Operations Core and the dual-write ERP deployment stay out.
        "prefix": "PMA",
        "fno_sheet": "Project Mgmt and Accounting",
        "area_path": PMA_PATH,
        "toc": PMA_TOC,
        "root": "Project Operations for manufacturing",
        "parent": "",
        "only_children": [
            "Project accounting",
            "Project sales process",
            "Project management",
            "Resource management",
            "Project budgets and forecasts",
            "Time",
            "Project invoicing",
        ],
    },
]

ENTITY_RULES: list[tuple[str, str]] = [
    ("Legal entity", r"legal entit"),
    ("Sales tax", r"sales tax|tax settlement|tax code|tax group|tax authorit"),
    ("Collection letter", r"collection letter"),
    ("Write-off", r"write-off|write off"),
    ("Credit limit", r"credit limit|credit hold|credit group|credit management"),
    ("Vendor invoice", r"vendor invoice|invoice match"),
    ("Vendor", r"\bvendor"),
    ("Free text invoice", r"free text invoice"),
    ("Customer", r"\bcustomer"),
    ("Purchase order", r"purchase order"),
    ("Sales order", r"sales order"),
    ("Payment", r"\bpayment|settlement|positive pay"),
    ("Bank reconciliation", r"reconcil"),
    ("Bank account", r"bank account|bank group"),
    ("Budget register", r"budget register"),
    ("Budget plan", r"budget plan"),
    ("Budget control", r"budget control"),
    ("Fixed asset", r"fixed asset|depreciat"),
    ("Project quotation", r"project quotation"),
    ("Project contract", r"project contract"),
    ("Project invoice", r"project invoic|invoice proposal"),
    ("Journal", r"\bjournal"),
    ("Main account", r"main account|chart of account"),
    ("Financial dimension", r"financial dimension|account structure"),
    ("Currency", r"exchange rate|currenc"),
    ("Project", r"\bproject"),
]

SKIP_RULES: list[tuple[str, str]] = [
    (r"\bFAQ\b", "FAQ page, not a user action"),
    (
        r"overview|home page|\bunderstand\b|what's new|known issues|troubleshoot|"
        r"key concepts|terminology|best practices|welcome to|responsible ai|deprecated",
        "Conceptual or reference page, no user action sequence",
    ),
    (r"\bmobile\b", "Mobile app page, not the Finance and Operations desktop client"),
    (r"\bcopilot\b|\bagent\b", "Copilot or agent page, not a desktop user action sequence"),
    (r"\bdeveloper\b|\bextend the\b|dev-itpro", "Developer page, not a user action sequence"),
    (
        r"\bintercompany\b",
        "Intercompany Accounting is an Area Paths node and is not one of the eight FNO.xlsx modules",
    ),
]


def _fetch(url: str) -> dict[str, Any]:
    request = urllib.request.Request(url, headers={"User-Agent": "HeartStream-factory"})
    with urllib.request.urlopen(request, timeout=90) as response:  # noqa: S310 - fixed Learn host
        return json.loads(response.read().decode("utf-8"))


def _clean(url: str) -> str:
    parts = urlsplit(url)
    path = parts.path.rstrip("/") if parts.path != "/" else "/"
    return urlunsplit((parts.scheme, parts.netloc, path, "", ""))


def _walk(items: list[dict[str, Any]], trail: list[str], out: list[tuple[list[str], str, str]], base: str) -> None:
    for item in items:
        title = str(item.get("toc_title") or "").strip()
        href = str(item.get("href") or "").strip()
        if href and not href.startswith("http") and not href.startswith("/"):
            absolute = urljoin(base, href)
        elif href.startswith("/"):
            absolute = urljoin("https://learn.microsoft.com/en-us", href)
        else:
            absolute = href
        children = item.get("children") or []
        if absolute and title:
            out.append((trail, title, _clean(absolute)))
        _walk(children, trail + ([title] if title else []), out, base)


def _find(nodes: list[dict[str, Any]], title: str, parent: str) -> dict[str, Any] | None:
    for node in nodes or []:
        node_title = str(node.get("toc_title") or "")
        if node_title == title and not parent:
            return node
        for child in node.get("children") or []:
            if str(child.get("toc_title") or "") == title and (not parent or node_title == parent):
                return child
        found = _find(node.get("children") or [], title, parent)
        if found:
            return found
    return None


def _named(trail: list[str], title: str, names: list[str] | None) -> bool:
    if not names:
        return False
    wanted = set(names)
    return title in wanted or any(part in wanted for part in trail)


def _entity(title: str, module: str, sheet: str) -> str:
    # The page title names the topic. The module is only a fallback.
    for text in (title, module.split(" > ")[-1] if module else "", module):
        for entity, pattern in ENTITY_RULES:
            if re.search(pattern, text, flags=re.IGNORECASE):
                return entity
    return sheet


def _skip(title: str, url: str) -> str:
    if "/localizations/" in url:
        return "Country or region localization, not one of the eight FNO.xlsx modules"
    haystack = f"{title} {url}"
    for pattern, reason in SKIP_RULES:
        if re.search(pattern, haystack, flags=re.IGNORECASE):
            return reason
    return ""


def _rows_for(source: dict[str, Any], toc: dict[str, Any], seen: set[str]) -> list[dict[str, Any]]:
    root = _find(toc.get("items") or [], source["root"], source.get("parent") or "")
    if root is None:
        raise SystemExit(f"Learn TOC has no {source['root']!r} under {source.get('parent')!r}")
    base = source["toc"].rsplit("/", 1)[0] + "/"
    pages: list[tuple[list[str], str, str]] = []
    _walk(root.get("children") or [], [str(root.get("toc_title") or "")], pages, base)
    href = str(root.get("href") or "").strip()
    if href:
        absolute = href if href.startswith("http") else urljoin(base, href)
        pages.insert(0, ([], str(root.get("toc_title") or ""), _clean(absolute)))
    rows: list[dict[str, Any]] = []
    only = source.get("only_children")
    titles = source.get("page_titles")
    for trail, title, url in pages:
        if "learn.microsoft.com" not in url or url in seen:
            continue
        if titles and title not in titles:
            continue
        if only and not _named(trail, title, only):
            continue
        if _named(trail, title, source.get("hand_off_children")):
            continue
        seen.add(url)
        module = " > ".join(trail[1:]) if len(trail) > 1 else (trail[0] if trail else source["root"])
        reason = ""
        if _named(trail, title, source.get("drop_children")):
            reason = str(source.get("drop_reason") or NOT_A_MODULE)
        if not reason:
            reason = _skip(title, url)
        rows.append(
            {
                "prefix": source["prefix"],
                "app": "Dynamics 365 Finance and Operations",
                "fno_sheet": source["fno_sheet"],
                "area_path": source["area_path"],
                "module": module,
                "page": title,
                "entity": _entity(title, module, source["fno_sheet"]),
                "url": url,
                "include": not reason,
                "skip_reason": reason,
                "recipes": [],
            }
        )
    return rows


def build(tocs: dict[str, dict[str, Any]] | None = None) -> list[dict[str, Any]]:
    cache = tocs if tocs is not None else {}
    seen: set[str] = set()
    rows: list[dict[str, Any]] = []
    for source in SOURCES:
        toc = cache.get(source["toc"])
        if toc is None:
            toc = _fetch(source["toc"])
            cache[source["toc"]] = toc
        rows.extend(_rows_for(source, toc, seen))
    counts: dict[str, int] = {}
    for row in rows:
        prefix = str(row.pop("prefix"))
        counts[prefix] = counts.get(prefix, 0) + 1
        row["id"] = f"{prefix}-{counts[prefix]:04d}"
    return rows


ROW_KEYS = (
    "id",
    "app",
    "fno_sheet",
    "area_path",
    "module",
    "page",
    "entity",
    "url",
    "include",
    "skip_reason",
    "recipes",
)


def _ordered(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [{key: row[key] for key in ROW_KEYS} for row in rows]


def _manifest(rows: list[dict[str, Any]]) -> dict[str, Any]:
    rows = _ordered(rows)
    return {
        "manifest_version": 1,
        "generated": RETRIEVED,
        "source": "Microsoft Learn table of contents (toc.json), for the eight FNO.xlsx modules",
        "scope_note": (
            "Modules are the eight FNO.xlsx sheets: General Ledger, Accounts Payable, "
            "Accounts Receivable, Budgeting, Cash and Bank Management, Credit and Collections, "
            "Fixed Assets, and Project Mgmt and Accounting. Area Paths.xlsx Finance nodes keep "
            "a sheet when the node name matches it. Budgeting is included from FNO.xlsx; "
            "Area Paths.xlsx has no Budgeting node. Sales tax is Globalization Studio > Tax > "
            "Sales tax because Area Paths lists Tax Management and Payment, Tax and Regulatory "
            "Compliance, and the General Ledger and Accounts Receivable sheets use it. "
            "Create legal entities is the one Organization administration page, for General Ledger "
            "TC001. Purchase orders and sales orders are the Supply Chain branches those sheets "
            "and Area Paths name (Procurement and Sourcing, Sales and Order Management). "
            "Cost accounting, consolidation, public sector, country packs, Project Operations Core, "
            "and developer guides are not listed. Set include: false to drop a row."
        ),
        "rows": rows,
    }


def _renumber_kept(existing: dict[str, Any], fresh: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Keep ids already stored for a URL. New URLs take the next number for that prefix."""
    old_by_url = {oob_recipes.norm_url(row.get("url")): row for row in existing.get("rows") or []}
    used: dict[str, int] = {}
    for row in old_by_url.values():
        match = re.match(r"^([A-Z]+)-(\d+)$", str(row.get("id") or ""))
        if match:
            used[match.group(1)] = max(used.get(match.group(1), 0), int(match.group(2)))
    kept: list[dict[str, Any]] = []
    for row in fresh:
        previous = old_by_url.get(oob_recipes.norm_url(row["url"]))
        if previous and previous.get("id"):
            row["id"] = previous["id"]
            row["recipes"] = list(previous.get("recipes") or [])
        else:
            prefix = str(row["id"]).split("-", 1)[0]
            used[prefix] = used.get(prefix, 0) + 1
            row["id"] = f"{prefix}-{used[prefix]:04d}"
        kept.append(row)
    return kept


def report(manifest: dict[str, Any], list_open: bool = False) -> int:
    recipes = oob_recipes.load_recipes(RECIPE_DIR if RECIPE_DIR.is_dir() else None)
    cited: dict[str, list[str]] = {}
    for recipe in recipes:
        for source in recipe.get("sources") or []:
            cited.setdefault(oob_recipes.norm_url((source or {}).get("url")), []).append(str(recipe.get("id")))
    skipped = {
        oob_recipes.norm_url(item["url"]): str(item.get("reason") or "")
        for item in oob_recipes.load_skips(RECIPE_DIR if RECIPE_DIR.is_dir() else None)
    }
    rows = manifest["rows"]
    included = [row for row in rows if row.get("include")]
    uncovered = []
    by_sheet: dict[str, list[int]] = {}
    for row in included:
        key = oob_recipes.norm_url(row["url"])
        counts = by_sheet.setdefault(row["fno_sheet"], [0, 0, 0])
        counts[0] += 1
        if key in cited:
            counts[1] += 1
        elif key in skipped:
            counts[2] += 1
        else:
            uncovered.append(row)
    print(f"rows {len(rows)}, included {len(included)}, uncovered {len(uncovered)}")
    for sheet, (total, with_recipe, skipped_count) in by_sheet.items():
        open_count = total - with_recipe - skipped_count
        print(f"  {sheet}: {with_recipe} with recipes, {skipped_count} skipped with reason, {open_count} open, of {total}")
    if uncovered and list_open:
        for row in uncovered:
            print(f"  open {row['id']} {row['entity']}: {row['page']}")
    return 0


def write_manifest(manifest: dict[str, Any]) -> None:
    import yaml

    text = yaml.safe_dump(manifest, sort_keys=False, allow_unicode=True, width=200)
    for target in MANIFESTS:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8", newline="")
        recipes = target.parent / "recipes"
        recipes.mkdir(exist_ok=True)
        keep = recipes / ".gitkeep"
        if not keep.exists():
            keep.write_text("", encoding="utf-8")
        print(f"wrote {target} with {len(manifest['rows'])} rows")


def main(argv: list[str] | None = None) -> int:
    import yaml

    parser = argparse.ArgumentParser(description="Build or report the F&O OOB coverage manifest.")
    parser.add_argument("--report", action="store_true")
    parser.add_argument("--list-open", action="store_true", help="With --report, list uncovered rows.")
    parser.add_argument("--force", action="store_true", help="Renumber every row. Do not use after a recipe batch.")
    args = parser.parse_args(argv)
    if args.report:
        if not MANIFEST.exists():
            print(f"no manifest at {MANIFEST}", file=sys.stderr)
            return 1
        return report(yaml.safe_load(MANIFEST.read_text(encoding="utf-8")), args.list_open)
    fresh = build()
    if MANIFEST.exists() and not args.force:
        current = yaml.safe_load(MANIFEST.read_text(encoding="utf-8"))
        fresh = _renumber_kept(current, fresh)
    manifest = _manifest(fresh)
    write_manifest(manifest)
    report(manifest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
