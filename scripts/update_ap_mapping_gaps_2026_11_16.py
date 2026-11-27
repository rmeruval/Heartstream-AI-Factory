"""Update mapping-gaps.xlsx after 2026-11-16 AP gap-closure pass."""
from __future__ import annotations

import re
from pathlib import Path

from openpyxl import Workbook, load_workbook

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "artifacts" / "intake" / "mapping-gaps.xlsx"
DUMP = ROOT / "artifacts" / "intake" / "_gap_dump.txt"
EM = "\u2014"

HEADERS = ("Application", "Module/ Functionality", "Why It can't be mapped")

FNO_PREFIXES = [
    "general ledger",
    "accounts payable",
    "accounts receivable",
    "fixed assets",
    "budgeting",
    "cash and bank management",
    "credit and collections",
    "project management and accounting",
]

CLOSED_SLUGS = (
    "new vendor address and contact",
    "vendor payment journal print",
)

WHY_UPDATES: dict[str, str] = {
    "reverse posted vendor invoice journal": (
        "Gap-closure 2026-11-16: Posted APInvoice HSUS-000005 lines opened (voucher HSUS-130000000, "
        "vendor HSUS-000003). Batch More has no Reverse. Action search Reverse transaction + Enter "
        "on posted line produced no dialog."
    ),
    "settle transactions": (
        "Gap-closure 2026-11-16: Settle transactions stays disabled on posted vendor invoice line "
        "with vendor HSUS-000003 and Credit 1,000.00; settlement grid not opened. Payment journal "
        "settle not re-toured on this pass."
    ),
    "validate and post result dialogs": (
        "Gap-closure 2026-11-16: Vendor New without Group shows infolog Field 'Group' must be filled in. "
        "Posted invoice journal line New/Delete/Settle disabled; batch Validate/Post disabled on posted "
        "rows. No post run (tour rule)."
    ),
}


def norm_key(text: str) -> str:
    t = (text or "").strip().lower()
    t = re.sub(r"[\u2014\u2013—\-]+", "—", t)
    t = re.sub(r"\s+", " ", t)
    return t


def ap_slug(mod: str) -> str:
    m = norm_key(mod)
    if "accounts payable" not in m:
        return ""
    if "—" in m:
        return m.split("—", 1)[1].strip()
    return m.replace("accounts payable", "").strip()


def load_all_dump_triples() -> list[tuple[str, str, str]]:
    triples: list[tuple[str, str, str]] = []
    raw = DUMP.read_bytes()
    if raw.startswith(b"\xff\xfe") or raw.startswith(b"\xfe\xff"):
        text = raw.decode("utf-16")
    else:
        text = raw.decode("utf-8")
    for line in text.splitlines():
        if "|" not in line or line.startswith("==="):
            continue
        parts = line.split("|", 2)
        if len(parts) < 3 or "Application" in parts[0]:
            continue
        app, mod, why = parts[0].strip(), fix_module_em_dash(parts[1].strip()), parts[2].strip()
        triples.append((app, mod, why))
    return triples


def load_dump_rows() -> dict[str, tuple[str, str]]:
    """norm_key(module) -> (module label, why)."""
    rows: dict[str, tuple[str, str]] = {}
    if not DUMP.is_file():
        return rows
    raw = DUMP.read_bytes()
    if raw.startswith(b"\xff\xfe") or raw.startswith(b"\xfe\xff"):
        text = raw.decode("utf-16")
    else:
        text = raw.decode("utf-8")
    for line in text.splitlines():
        if "|" not in line or line.startswith("==="):
            continue
        parts = line.split("|", 2)
        if len(parts) < 3:
            continue
        mod = fix_module_em_dash(parts[1].strip())
        why = parts[2].strip()
        rows[norm_key(mod)] = (mod, why)
    return rows


def fix_module_em_dash(mod: str) -> str:
    m = (mod or "").strip()
    m = m.replace("\ufffd", EM)
    m = re.sub(r"[\u2014\u2013—\-]+\s*", f" {EM} ", m)
    m = re.sub(r"\s+", " ", m)
    return m.strip()


def sme_module(app: str, mod: str) -> str:
    if "Finance and Operations" not in (app or ""):
        if "Sales" in (app or ""):
            return "Sales"
        if "Customer Service" in (app or ""):
            return "Customer Service"
        if "Customer Insights" in (app or ""):
            return "Customer Insights"
        return ""
    ml = norm_key(mod)
    for prefix in FNO_PREFIXES:
        if ml.startswith(prefix + " —") or ml.startswith(prefix + "—"):
            if prefix == "cash and bank management":
                return "Cash and bank management"
            if prefix == "credit and collections":
                return "Credit and collections"
            if prefix == "project management and accounting":
                return "Project management and accounting"
            if prefix == "accounts payable":
                return "Accounts payable"
            if prefix == "accounts receivable":
                return "Accounts receivable"
            if prefix == "general ledger":
                return "General ledger"
            if prefix == "fixed assets":
                return "Fixed assets"
            return prefix.title()
    return ""


def read_row(r: tuple) -> tuple[str, str, str]:
    if not r or not r[0]:
        return "", "", ""
    app = str(r[0])
    # Legacy 4-column layout: Application, SME Module, Module/ Functionality, Why
    if len(r) >= 4 and r[2]:
        mod = str(r[2] or "")
        why = str(r[3] or "") if r[3] is not None else ""
    else:
        mod = str(r[1] or "")
        why = str(r[2] or "") if len(r) > 2 and r[2] is not None else ""
    return app, fix_module_em_dash(mod), why


def main() -> None:
    dump_rows = load_dump_rows()
    wb_in = load_workbook(OUT, read_only=True, data_only=True)
    ws = wb_in.active
    rows_in: list[tuple[str, str, str]] = []
    seen_keys: set[str] = set()
    for r in ws.iter_rows(min_row=2, values_only=True):
        app, mod, why = read_row(r)
        if not app:
            continue
        dkey = norm_key(mod)
        if dkey in seen_keys:
            continue
        seen_keys.add(dkey)
        if not why or why == "None":
            dumped = dump_rows.get(dkey)
            if dumped:
                why = dumped[1]
        rows_in.append((app, mod, why))
    wb_in.close()

    if len(rows_in) < 50 and DUMP.is_file():
        rows_in = load_all_dump_triples()

    ap_before = sum(1 for _, m, _ in rows_in if ap_slug(m))

    seen_ap: set[str] = set()
    out_rows: list[tuple[str, str, str]] = []
    closed = 0
    for app, mod, why in rows_in:
        slug = ap_slug(mod)
        if slug:
            ap_before += 1
            seen_ap.add(slug)
        if any(slug.startswith(s) for s in CLOSED_SLUGS):
            closed += 1
            continue
        for key, new_why in WHY_UPDATES.items():
            if slug.startswith(key):
                why = new_why
                break
        out_rows.append((app, mod, why))

    for dkey, (mod, why) in dump_rows.items():
        if "accounts payable" not in dkey:
            continue
        slug = ap_slug(mod)
        if not slug or slug in seen_ap:
            continue
        if any(slug.startswith(s) for s in CLOSED_SLUGS):
            continue
        for key, new_why in WHY_UPDATES.items():
            if slug.startswith(key):
                why = new_why
                break
        out_rows.append(
            (
                "Dynamics 365 Finance and Operations",
                mod,
                why,
            )
        )
        seen_ap.add(slug)

    wb = Workbook()
    ws_out = wb.active
    ws_out.title = "Mapping gaps"
    ws_out.append(HEADERS)
    for row in out_rows:
        ws_out.append(row)
    wb.save(OUT)

    ap_after = sum(1 for _, m, _ in out_rows if "accounts payable" in norm_key(m))
    print(f"workbook_rows={len(out_rows)}")
    print(f"ap_gaps_start={ap_before}")
    print(f"ap_gaps_closed={closed}")
    print(f"ap_gaps_remaining={ap_after}")


if __name__ == "__main__":
    main()