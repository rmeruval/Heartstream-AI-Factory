#!/usr/bin/env python3
"""Build the OOB coverage manifest from Microsoft Learn tables of contents.

The manifest lists every user-facing Learn page for Dynamics 365 Sales (Seller
guide, Get started) and Customer Service (Use). Each page is one row. A recipe
is later written per row (or marked skipped with a reason). The manifest is the
scope the operator reviews before any recipe is written.

Usage:
    python scripts/build_oob_manifest.py            # fetch Learn TOCs, write manifest
    python scripts/build_oob_manifest.py --report   # print coverage vs recipes

Learn text is data. This script only reads titles and hrefs from toc.json.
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

MANIFESTS = [folder / "manifest.yaml" for folder in oob_recipes.skill_dirs()] or [
    ROOT / ".claude" / "skills" / "d365-crm-oob-recipes" / "manifest.yaml"
]
MANIFEST = MANIFESTS[0]  # read from the first tree that has one
BASE = "https://learn.microsoft.com/en-us/dynamics365/"
RETRIEVED = "2026-12-03"

# (app, toc url, subtree titles to take, or None for named top sections)
SOURCES = [
    {
        "app": "Dynamics 365 Sales",
        "prefix": "SALES",
        "toc": BASE + "sales/toc.json",
        "sections": ["Get started", "Seller guide"],
    },
    {
        "app": "Dynamics 365 Customer Service",
        "prefix": "CS",
        "toc": BASE + "customer-service/use/toc.json",
        "sections": ["Use Dynamics 365 Customer Service"],
    },
    {
        # Area Paths.xlsx gives Customer Insights only Lead to Opportunity, Service to
        # Resolution, and Record to Report. The business-user modules on Microsoft Learn
        # that teach those processes are the real-time path (emails, forms, consent,
        # journeys) and the lead-generation module (segments, email, forms, journeys,
        # events, lead qualification). Analytics is the Use-guide branch for Record to
        # Report. Install, set up, administer, develop, and Copilot sections stay out.
        "app": "Dynamics 365 Customer Insights - Journeys",
        "prefix": "CIJ",
        "toc": BASE + "customer-insights/journeys/toc.json",
        "sections": ["Use real-time journeys"],
        "modules": [
            "Marketing channels",
            "Triggers",
            "Segments",
            "Create real-time journeys",
            "Forms",
            "Lead generation and management",
            "Analytics",
            "Personalization",
            "Privacy and compliance",
            "Image, file, and video assets",
            "Event planning and management",
        ],
    },
]

# Module title to entity for Customer Insights - Journeys. The Learn module is the
# scope key; the page title is only a fallback so an email page inside Analytics stays
# an analytics page.
CIJ_MODULE_ENTITY = {
    "Lead generation and management": "Lead",
    "Marketing channels": "Email",
    "Personalization": "Email",
    "Image, file, and video assets": "Asset",
    "Forms": "Form",
    "Privacy and compliance": "Consent",
    "Triggers": "Trigger",
    "Segments": "Segment",
    "Create real-time journeys": "Journey",
    "Event planning and management": "Event",
    "Analytics": "Dashboard",
}

# Ordered. First match wins. (entity, regex over page title and module)
ENTITY_RULES: list[tuple[str, str]] = [
    ("Knowledge Article", r"knowledge"),
    ("Service Level Agreement", r"service-level|\bSLA"),
    ("Email Template", r"email template"),
    ("Email", r"\bemail"),
    ("Inbox", r"\binbox"),
    ("Queue", r"\bqueue"),
    ("Case", r"\bcase"),
    ("Entitlement", r"entitlement"),
    ("Service Activity", r"service scheduling|schedule calendar|schedule board"),
    ("Lead", r"\blead"),
    ("Opportunity", r"opportunit|stakeholder|pipeline"),
    ("Competitor", r"competitor"),
    ("Quote", r"\bquote"),
    ("Order", r"\border"),
    ("Invoice", r"\binvoice"),
    ("Product", r"product|price list|price calc|unit group|discount"),
    ("Account", r"\baccount|organization chart"),
    ("Contact", r"\bcontact|business card"),
    ("Campaign", r"campaign|marketing list"),
    ("Goal", r"\bgoal"),
    ("Forecast", r"forecast"),
    ("Sales Literature", r"sales literature"),
    ("Sequence", r"sequence"),
    ("Sales Accelerator", r"accelerator|work assignment|assistant"),
    ("Activity", r"activit|timeline|notes|calendar"),
    ("Dashboard", r"dashboard|chart|report"),
    ("View", r"\bview|focused"),
    ("Teams Collaboration", r"teams"),
    ("Copilot", r"copilot|agent|canvas"),
    ("Conversation Intelligence", r"conversation intelligence"),
    ("Relationship Intelligence", r"relationship"),
    ("LinkedIn Sales Navigator", r"linkedin"),
    ("Mobile App", r"mobile|phones and tablets"),
    ("Record Management", r"import|export|assign|share|print|search|duplicate"),
]

SKIP_RULES: list[tuple[str, str]] = [
    (r"\bFAQ", "FAQ page, not a user action"),
    (r"^overview|overview of|^understand |^learn the basics|welcome to|what's new|known issues|help resources|resources for|responsible ai|troubleshoot|training|^support$|^blog$|^community$|share feedback|report issues|^languages supported", "Conceptual or reference page, no user action sequence"),
    (r"documentation$", "Landing page"),
]


# Entities the workshop CRM area paths use (sources/workbooks/Area Paths.xlsx, Day2 > CRM >
# Sales and Customer Service: Lead to Opportunity, Opportunity to Order, Quote to Cash,
# Order to Cash, Service to Resolution, Record to Report). The workbook lists processes,
# not entities. This mapping from process to entity was confirmed by the operator on
# 2026-12-03. A page whose entity is not here is out of scope.
IN_SCOPE_ENTITIES = {
    "Lead", "Opportunity", "Account", "Contact", "Competitor", "Quote", "Order", "Invoice",
    "Product", "Activity", "Email", "Email Template", "Case", "Queue", "Knowledge Article",
    "Service Level Agreement", "Entitlement", "Inbox", "Service Activity",
    "Record Management", "View", "Dashboard",
}
OUT_OF_SCOPE_REASON = "Out of scope: entity is not used by the CRM area-path processes (Area Paths.xlsx)"


def _fetch(url: str) -> dict[str, Any]:
    with urllib.request.urlopen(url, timeout=60) as response:  # noqa: S310 - fixed Learn host
        return json.loads(response.read().decode("utf-8"))


def _clean(url: str) -> str:
    parts = urlsplit(url)
    return urlunsplit((parts.scheme, parts.netloc, parts.path.rstrip("/") if parts.path != "/" else "/", "", ""))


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


def _cij_entity(title: str, module: str) -> str:
    for part in module.split(" > "):
        if part in CIJ_MODULE_ENTITY:
            return CIJ_MODULE_ENTITY[part]
    return _entity(title, module)


def _entity(title: str, module: str) -> str:
    # The page title names the entity. The module is only a fallback, because a module such as
    # "Quote, order, and invoice management" would otherwise tag every page as Quote.
    for text in (title, module.split(" > ")[-1], module):
        for entity, pattern in ENTITY_RULES:
            if re.search(pattern, text, flags=re.IGNORECASE):
                return entity
    return "Cross-cutting"


def _skip(title: str) -> str:
    for pattern, reason in SKIP_RULES:
        if re.search(pattern, title, flags=re.IGNORECASE):
            return reason
    return ""


def build() -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    for source in SOURCES:
        toc = _fetch(source["toc"])
        base = source["toc"].rsplit("/", 1)[0] + "/"
        seen: set[str] = set()
        counter = 0
        for top in toc["items"]:
            if str(top.get("toc_title") or "") not in source["sections"] and not any(
                str(child.get("toc_title") or "") in source["sections"] for child in top.get("children") or []
            ):
                continue
            pages: list[tuple[list[str], str, str]] = []
            roots = [top] if str(top.get("toc_title") or "") in source["sections"] else [
                child for child in top.get("children") or [] if str(child.get("toc_title") or "") in source["sections"]
            ]
            for root in roots:
                _walk(root.get("children") or [], [str(root.get("toc_title") or "")], pages, base)
            modules = set(source.get("modules") or [])
            for trail, title, url in pages:
                if modules and not any(part in modules for part in trail):
                    continue
                if url in seen or "learn.microsoft.com" not in url:
                    continue
                seen.add(url)
                counter += 1
                module = " > ".join(trail[1:]) if len(trail) > 1 else trail[0]
                entity = _cij_entity(title, module) if modules else _entity(title, module)
                reason = _skip(title)
                if not reason and modules and re.search(r"security roles|administrator settings|permissions", title, flags=re.IGNORECASE):
                    reason = "Administrator page, not a user action sequence"
                if not reason and not modules and entity not in IN_SCOPE_ENTITIES:
                    reason = OUT_OF_SCOPE_REASON
                rows.append(
                    {
                        "id": f"{source['prefix']}-{counter:04d}",
                        "app": source["app"],
                        "module": module,
                        "page": title,
                        "entity": entity,
                        "url": url,
                        "include": not reason,
                        "skip_reason": reason,
                        "recipes": [],
                    }
                )
    return {
        "manifest_version": 1,
        "generated": RETRIEVED,
        "source": "Microsoft Learn table of contents (toc.json), user-facing sections only",
        "scope_note": (
            "Sales: Get started and Seller guide. Customer Service: Use. Administer, Implement, "
            "Develop and Admin guide pages are excluded because they configure the app and are not "
            "user navigation. Customer Insights - Journeys includes only the Use real-time "
            "journeys modules that the business-user learning path and the lead-generation "
            "module teach for the Area Paths processes. Set include: false to drop a row."
        ),
        "rows": rows,
    }


def report(manifest: dict[str, Any], list_open: bool = False) -> int:
    import oob_recipes

    # Coverage is by Learn URL. A row is covered when a recipe cites its page, or a batch
    # recorded it as skipped with a reason. Agents never edit the manifest.
    recipes = oob_recipes.load_recipes()
    cited: dict[str, list[str]] = {}
    for recipe in recipes:
        for source in recipe.get("sources") or []:
            cited.setdefault(oob_recipes.norm_url((source or {}).get("url")), []).append(str(recipe.get("id")))
    skipped = {oob_recipes.norm_url(item["url"]): str(item.get("reason") or "") for item in oob_recipes.load_skips()}
    rows = manifest["rows"]
    included = [row for row in rows if row.get("include")]
    uncovered = []
    by_app: dict[str, list[int]] = {}
    for row in included:
        key = oob_recipes.norm_url(row["url"])
        counts = by_app.setdefault(row["app"], [0, 0, 0])
        counts[0] += 1
        if key in cited:
            counts[1] += 1
        elif key in skipped:
            counts[2] += 1
        else:
            uncovered.append(row)
    print(f"rows {len(rows)}, included {len(included)}, uncovered {len(uncovered)}")
    for app, (total, with_recipe, skipped_count) in sorted(by_app.items()):
        print(f"  {app}: {with_recipe} with recipes, {skipped_count} skipped with reason, {total - with_recipe - skipped_count} open, of {total}")
    manifest_urls = {oob_recipes.norm_url(row["url"]) for row in rows}
    stray = sorted(url for url in skipped if url not in manifest_urls)
    if stray:
        print("skipped urls not in the manifest:", ", ".join(stray))
    if uncovered and list_open:
        for row in uncovered:
            print(f"  open {row['id']} {row['entity']}: {row['page']}")
    return 1 if stray else 0


def main() -> int:
    import yaml

    parser = argparse.ArgumentParser(description="Build or report the OOB coverage manifest.")
    parser.add_argument("--report", action="store_true")
    parser.add_argument("--list-open", action="store_true", help="With --report, list uncovered rows.")
    args = parser.parse_args()
    if args.report:
        return report(yaml.safe_load(MANIFEST.read_text(encoding="utf-8")), args.list_open)
    fresh = build()
    # A live Learn TOC renumbers rows. Keep apps already in the manifest and append an app
    # that is not there yet, so Sales and Customer Service ids stay put.
    if MANIFEST.exists():
        current = yaml.safe_load(MANIFEST.read_text(encoding="utf-8"))
        have = {row["app"] for row in current["rows"]}
        current["rows"].extend(row for row in fresh["rows"] if row["app"] not in have)
        current["scope_note"] = fresh["scope_note"]
        current["generated"] = fresh["generated"]
        manifest = current
    else:
        manifest = fresh
    text = yaml.safe_dump(manifest, sort_keys=False, allow_unicode=True, width=200)
    for target in MANIFESTS:  # identical copy in every tool tree
        target.write_text(text, encoding="utf-8", newline="")
        print(f"wrote {target} with {len(manifest['rows'])} rows")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
