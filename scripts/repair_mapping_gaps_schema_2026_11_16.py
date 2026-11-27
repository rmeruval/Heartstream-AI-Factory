"""Restore 3-column mapping-gaps.xlsx and backfill missing Why from _gap_dump.txt."""
from __future__ import annotations

import re
from pathlib import Path

from openpyxl import Workbook, load_workbook

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "artifacts" / "intake" / "mapping-gaps.xlsx"
DUMP = ROOT / "artifacts" / "intake" / "_gap_dump.txt"
EM = "\u2014"

HEADERS = ("Application", "Module/ Functionality", "Why It can't be mapped")

AP_WHY_UPDATES: dict[str, str] = {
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

AP_CLOSED_PREFIXES = (
    "new vendor address and contact",
    "vendor payment journal print",
)


def norm_key(text: str) -> str:
    t = (text or "").strip().lower()
    t = re.sub(r"[\u2014\u2013—\-]+", "—", t)
    t = re.sub(r"\s+", " ", t)
    return t


def fix_module_em_dash(mod: str) -> str:
    m = (mod or "").strip()
    m = m.replace("\ufffd", EM)
    m = re.sub(r"[\u2014\u2013—\-]+\s*", f" {EM} ", m)
    m = re.sub(r"\s+", " ", m)
    return m.strip()


def load_dump() -> dict[str, tuple[str, str]]:
    rows: dict[str, tuple[str, str]] = {}
    if not DUMP.is_file():
        return rows
    raw = DUMP.read_bytes()
    text = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8")
    for line in text.splitlines():
        if "|" not in line or line.startswith("==="):
            continue
        parts = line.split("|", 2)
        if len(parts) < 3 or "Application" in parts[0]:
            continue
        mod = fix_module_em_dash(parts[1].strip())
        why = parts[2].strip()
        rows[norm_key(mod)] = (mod, why)
    return rows


def ap_slug(mod: str) -> str:
    m = norm_key(mod)
    if "accounts payable" not in m:
        return ""
    if "—" in m:
        return m.split("—", 1)[1].strip()
    return m.replace("accounts payable", "").strip()


def read_workbook_rows() -> list[tuple[str, str, str]]:
    dump = load_dump()
    wb = load_workbook(OUT, read_only=True, data_only=True)
    ws = wb.active
    out: list[tuple[str, str, str]] = []
    for r in ws.iter_rows(min_row=2, values_only=True):
        if not r or not r[0]:
            continue
        app = str(r[0])
        if len(r) >= 4:
            mod = fix_module_em_dash(str(r[2] or r[1] or ""))
            why = str(r[3] or "").strip() if r[3] else ""
        else:
            mod = fix_module_em_dash(str(r[1] or ""))
            why = str(r[2] or "").strip() if len(r) > 2 and r[2] else ""
        if not why:
            hit = dump.get(norm_key(mod))
            if hit:
                why = hit[1]
        slug = ap_slug(mod)
        if slug and any(slug.startswith(p) for p in AP_CLOSED_PREFIXES):
            continue
        for key, new_why in AP_WHY_UPDATES.items():
            if slug.startswith(key):
                why = new_why
                break
        out.append((app, mod, why))
    wb.close()
    return out


def main() -> None:
    rows = read_workbook_rows()
    missing_why = sum(1 for _, _, w in rows if not w)
    wb = Workbook()
    ws = wb.active
    ws.title = "Mapping gaps"
    ws.append(HEADERS)
    for row in rows:
        ws.append(row)
    wb.save(OUT)
    print(f"workbook_rows={len(rows)}")
    print(f"missing_why={missing_why}")
    print(f"headers={HEADERS}")


if __name__ == "__main__":
    main()