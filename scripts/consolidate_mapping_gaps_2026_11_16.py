"""Consolidate mapping gaps into artifacts/intake/mapping-gaps.xlsx (2026-11-16)."""
from __future__ import annotations

import re
from pathlib import Path

from openpyxl import Workbook, load_workbook

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "artifacts" / "intake" / "mapping-gaps.xlsx"
EM = "\u2014"

HEADERS = ("Application", "Module/ Functionality", "Why It can't be mapped")

# Stale F&O/CRM rows superseded by 2026-11-16 CRM sitemap mapping (dedupe by module key).
REMOVE_MODULE_KEYS = {
    "contacts — my active contacts columns",
    "leads — my open leads columns",
    "competitors",
    "forecasts",
    "customer service hub lists not opened",
    "help and support area",
    "knowledge articles — all articles",
    "scheduling area leaves other than facilities/equipment",
    "personal settings — crm sitemap",
    "personal settings",
    "help and support — crm sitemap",
    "customer insights app",
}

FNO_MODULE_ORDER = [
    "general ledger",
    "accounts payable",
    "accounts receivable",
    "fixed assets",
    "budgeting",
    "cash and bank management",
    "credit and collections",
    "project management and accounting",
]

CRM_GAP_ROWS = [
    (
        "Dynamics 365 Sales",
        f"Sales Hub {EM} Sales Research Agent — CRM sitemap",
        "SKILL 2026-11-16: AI research canvas; pills, topic cards, carousel. No entity grid or column headers for Playwright entity steps.",
    ),
    (
        "Dynamics 365 Sales",
        f"Sales Hub {EM} Price List Items — CRM sitemap",
        "SKILL 2026-11-16: All Price List Items view mapped. No grid New; global quick create excludes Price List Item.",
    ),
    (
        "Dynamics 365 Sales",
        f"Sales Hub {EM} Product Categories — CRM sitemap",
        "SKILL 2026-11-16: New form save fails Dual Write to F&O (Root node already exists). No durable test row.",
    ),
    (
        "Dynamics 365 Sales",
        f"Sales Hub {EM} Forecasts — CRM sitemap",
        "SKILL 2026-11-16: Virtual FY2026 November forecast grid; Learn more and Edit columns only; no New/Save/Delete.",
    ),
    (
        "Dynamics 365 Customer Service",
        f"Customer Service Hub {EM} Social Profiles — CRM sitemap",
        "SKILL 2026-11-16: Active Social Profiles Rows 0. Delete only; no New on grid.",
    ),
    (
        "Dynamics 365 Customer Service",
        f"Customer Service Hub {EM} Email templates — CRM sitemap",
        "SKILL 2026-11-16: All Email Templates Rows 49. Delete only; no New on grid.",
    ),
    (
        "Dynamics 365 Customer Service",
        f"Customer Service Hub {EM} Knowledge Search — CRM sitemap",
        "SKILL 2026-11-16: Search knowledge articles UI only; no article grid columns.",
    ),
    (
        "Dynamics 365 Customer Insights",
        f"Customer Insights {EM} CRM app",
        "SKILL 2026-11-16: Customer Insights not among 24 Published Apps tiles.",
    ),
]


def norm_module_key(module: str) -> str:
    m = (module or "").strip().lower()
    m = m.replace("\u2014", "—")
    m = re.sub(r"\s*—\s*crm sitemap\s*$", "", m)
    m = re.sub(r"\s*crm sitemap\s*$", "", m)
    return m.strip()


def topic_key(app: str, module: str) -> str:
    """Dedupe CRM gaps: same topic under Sales/CS Hub vs legacy module-only rows."""
    m = norm_module_key(module)
    for prefix in (
        "sales hub — ",
        "customer service hub — ",
    ):
        if m.startswith(prefix):
            m = m[len(prefix) :]
    return f"{app}|{m}"


def fno_sort_key(module: str) -> tuple:
    ml = module.lower()
    for i, prefix in enumerate(FNO_MODULE_ORDER):
        if prefix in ml:
            return (0, i, module)
    return (0, 99, module)


def app_sort_key(app: str) -> tuple:
    if "Finance and Operations" in app:
        return (0, app)
    return (1, app)


def main() -> None:
    wb_in = load_workbook(OUT, read_only=True, data_only=True)
    ws = wb_in[wb_in.sheetnames[0]]
    rows: list[tuple[str, str, str]] = []
    for r in ws.iter_rows(min_row=2, values_only=True):
        if not r or not r[0]:
            continue
        app, mod, why = (r[0] or ""), (r[1] or ""), (r[2] or "") if len(r) > 2 else ""
        if norm_module_key(mod) in REMOVE_MODULE_KEYS:
            continue
        if "help and support" in norm_module_key(mod) and "crm sitemap" in mod.lower():
            continue
        rows.append((str(app), str(mod), str(why or "")))
    wb_in.close()

    rows.extend(CRM_GAP_ROWS)

    def row_rank(row: tuple[str, str, str]) -> int:
        mod = row[1].lower()
        if "sales hub" in mod or "customer service hub" in mod:
            return 2
        if "crm sitemap" in mod:
            return 1
        return 0

    by_topic: dict[str, tuple[str, str, str]] = {}
    topic_order: list[str] = []
    for row in rows:
        tkey = topic_key(row[0], row[1])
        if tkey not in by_topic:
            topic_order.append(tkey)
            by_topic[tkey] = row
        elif row_rank(row) >= row_rank(by_topic[tkey]):
            by_topic[tkey] = row
    unique = [by_topic[k] for k in topic_order]

    def sort_row(row: tuple[str, str, str]) -> tuple:
        app, mod, _ = row
        if "Finance and Operations" in app:
            return (0, fno_sort_key(mod), app, mod)
        return (1, app_sort_key(app), mod)

    unique.sort(key=sort_row)

    wb = Workbook()
    out_ws = wb.active
    out_ws.title = "Mapping gaps"
    out_ws.append(HEADERS)
    for row in unique:
        out_ws.append(row)
    wb.save(OUT)

    crm_count = sum(1 for r in unique if "Dynamics 365" in r[0] and "Finance and Operations" not in r[0])
    print(f"total_rows={len(unique)}")
    print(f"crm_rows={crm_count}")


if __name__ == "__main__":
    main()