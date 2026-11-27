"""Rebuild mapping-gaps.xlsx from _gap_dump.txt and apply AR gap-closure edits."""
from __future__ import annotations

from pathlib import Path

from openpyxl import Workbook

ROOT = Path(__file__).resolve().parents[1]
DUMP = ROOT / "artifacts" / "intake" / "_gap_dump.txt"
OUT = ROOT / "artifacts" / "intake" / "mapping-gaps.xlsx"
HEADERS = ("Application", "Module/ Functionality", "Why It can't be mapped")

REMOVE_SUBSTR = [
    "Create sales order workflow",
    "Customer payment journal mi probe",
    "Free text invoice blank customer Save message",
    "Customer groups and reason codes New",
    "Free text invoice templates New",
]

AR_SME = {
    "Credit limit adjustment Post": (
        "Accounts receivable — Credit limit adjustment Post (FNO TC009)",
        "Gap-closure 2026-11-16 unrestricted (`4f68a6`): **CredManCreditLimitAdjTable** — **New** **HSUS-000002**, type **Credit limit**, description **HS-MAP-FNO-20261116**. Action search **Post** lists header **Post**; clicked with no lines (no post confirmation dialog in snapshot).",
    ),
    "Customer payment Settle transactions": (
        "Accounts receivable — Customer payment Settle transactions (FNO TC004)",
        "Settle transactions stays disabled on CustPay lines when the journal is empty (HSUS-000273) or already posted (HSUS-000004). Needs an open payment line with unsettled invoices before PS steps can open the settlement grid.",
    ),
    "Customer payment journal Post": (
        "Accounts receivable — Customer payment journal Post (FNO TC004)",
        "Gap-closure 2026-11-16 unrestricted (`4f68a6`): **LedgerJournalTable_CustPaym** — action search **Post** → **Simulate posting Validate**, **Post**, **Post and transfer Post**, **Posted transactions by journal Print**. Posted **HSUS-000004**: **Validate**/**Post** disabled on header. Not-posted header: commit **Name** via lookup **Open** → **CustPay** row → Enter (typed name alone fails **Save** with Field 'Name' must be filled in.).",
    ),
    "Free text invoice Post": (
        "Accounts receivable — Free text invoice Post (FNO TC003, TC010)",
        "Posted HSUS-000001 header/lines are mapped. New-line main account 401100 not in Show valid; Post not completed. Dummy not-posted headers use C- accounts only and are deleted after mapping.",
    ),
    "Sales order confirm pick pack invoice": (
        "Accounts receivable — Sales order confirm / pick / pack / invoice (FNO TC002)",
        "HSUS partial-tour 2026-11-17 (4f68a6): mi=SalesTable — filter **SO-000222** (GreenCare, C-000114, Open order); list **Edit** + action search (Cancel only, no OK post). "
        "**Sell → Calculate confirmed delivery dates** — Sales order, Latest confirmed ship date accepted, Overwrite sales line setup, Delivery date control, "
        "Update delivery date control, Allow multiple deliveries, Update confirmed dates (header/lines), Allow overwriting of confirmed dates, Records to include, "
        "Run in the background, **OK**/**Cancel**. **Confirm now** opened processing **Order confirmation**; **Cancel** → infolog *Operation canceled: Order confirmation*. "
        "**Pick and pack → Generate picking list** — **Posting picking list**: Overview (**Update** Picking list, Sales order, Site, Name, Currency, Customer packing slip number); "
        "Lines (**Item** HS-CAB-1000, Warehouse HSUS, Available/Update quantities, Net amount, Scrap, Mode of delivery, Delivery name); **OK**/**Cancel**/**Batch**. "
        "**Post packing slip** — **Packing slip posting** / Parameters Picked: Overview (**Update** Packing slip, Customer packing slip number, Sales order, Site, Name, Currency); "
        "Lines grid (Sales category, Text, Warehouse, Item number, Update, Net amount, Close, Scrap, Mode of delivery, Delivery name). "
        "**Invoice** — **Posting invoice** / Parameters Packing slip: Overview (**Packing slip**, **Update** Invoice, Customer packing slip number, Sales order, Name, Currency); "
        "Lines (**Packing slip**, Ship date, Item number, Warehouse, Update, Net amount, …); **Select packing slip** on dialog. All dialogs **Cancel** only.",
    ),
    "Settle and post sales tax OK": (
        "Accounts receivable — Settle and post sales tax OK (FNO TC006)",
        "Gap-closure 2026-11-16 unrestricted (`4f68a6`): **Action:TaxReport** — **OK** with default **Transaction date** 11/16/2026 → infolog *Settlement period does not exist.* (title *Settle sales tax for from on 11/16/2026*).",
    ),
}


def load_rows() -> list[tuple[str, str, str]]:
    rows: list[tuple[str, str, str]] = []
    text = DUMP.read_text(encoding="utf-8-sig", errors="replace")
    if "\ufffd" in text[:200] or text.startswith("\ufeff"):
        text = DUMP.read_text(encoding="utf-16", errors="replace")
    for line in text.splitlines():
        if not line.strip() or line.startswith("==="):
            if line.startswith("===") and "2026-11-16-crm" in line:
                break
            if line.startswith("===") and "mapping-gaps" not in line:
                continue
        if line.startswith("Application|"):
            continue
        parts = line.split("|", 2)
        if len(parts) < 3:
            continue
        rows.append((parts[0], parts[1], parts[2]))
    return rows


def main() -> None:
    raw = load_rows()
    out_rows: list[tuple[str, str, str]] = []
    removed_ar = 0
    ar_before = ar_after = 0

    for app, mod, why in raw:
        is_ar = "accounts receivable" in mod.lower()
        if is_ar:
            ar_before += 1
        if is_ar and any(s.lower() in mod.lower() for s in REMOVE_SUBSTR):
            removed_ar += 1
            continue
        if is_ar:
            ar_after += 1
            for key, (new_mod, new_why) in AR_SME.items():
                if key.lower() in mod.lower():
                    mod, why = new_mod, new_why
                    break
        out_rows.append((app, mod, why))

    wb = Workbook()
    ws = wb.active
    ws.title = "Mapping gaps"
    ws.append(HEADERS)
    for row in out_rows:
        ws.append(row)
    wb.save(OUT)
    print(f"source_rows={len(raw)}")
    print(f"removed_ar={removed_ar}")
    print(f"ar_before={ar_before}")
    print(f"ar_after={ar_after}")
    print(f"total_rows={len(out_rows)}")


if __name__ == "__main__":
    main()