"""Update AR rows in artifacts/intake/mapping-gaps.xlsx after 2026-11-16 gap closure."""
from __future__ import annotations

from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "artifacts" / "intake" / "mapping-gaps.xlsx"

REMOVE_SUBSTR = [
    "Create sales order workflow",
    "Customer payment journal mi probe",
    "Free text invoice blank customer Save message",
    "Customer groups and reason codes New",
    "Free text invoice templates New",
]

AR_SME = {
    "Credit limit adjustment Post": (
        "Accounts receivable \u2014 Credit limit adjustment Post (FNO TC009)",
        "Gap-closure 2026-11-16 unrestricted (`4f68a6`): **CredManCreditLimitAdjTable** — **New** **HSUS-000002**, type **Credit limit**, description **HS-MAP-FNO-20261116**. Action search **Post** lists header **Post**; clicked with no lines (no post confirmation dialog in snapshot).",
    ),
    "Customer payment Settle transactions": (
        "Accounts receivable \u2014 Customer payment Settle transactions (FNO TC004)",
        "Settle transactions stays disabled on CustPay lines when the journal is empty (HSUS-000273) or already posted (HSUS-000004). Needs an open payment line with unsettled invoices before PS steps can open the settlement grid.",
    ),
    "Customer payment journal Post": (
        "Accounts receivable \u2014 Customer payment journal Post (FNO TC004)",
        "Gap-closure 2026-11-16 unrestricted (`4f68a6`): **LedgerJournalTable_CustPaym** — action search **Post** → **Simulate posting Validate**, **Post**, **Post and transfer Post**, **Posted transactions by journal Print**. Posted **HSUS-000004**: **Validate**/**Post** disabled on header. Not-posted header: commit **Name** via lookup **Open** → **CustPay** row → Enter (typed name alone fails **Save** with Field 'Name' must be filled in.).",
    ),
    "Free text invoice Post": (
        "Accounts receivable \u2014 Free text invoice Post (FNO TC003, TC010)",
        "Posted HSUS-000001 header/lines are mapped. New-line main account 401100 not in Show valid; Post not completed. Dummy not-posted headers use C- accounts only and are deleted after mapping.",
    ),
    "Sales order confirm pick pack invoice": (
        "Accounts receivable \u2014 Sales order confirm / pick / pack / invoice (FNO TC002)",
        "SO-000222 action labels under Sell, Pick and pack, and Invoice are recorded. Running Confirm now, picking list, packing slip, or Invoice would update or post the order; dialogs not opened.",
    ),
    "Settle and post sales tax OK": (
        "Accounts receivable \u2014 Settle and post sales tax OK (FNO TC006)",
        "Gap-closure 2026-11-16 unrestricted (`4f68a6`): **Action:TaxReport** — **OK** with default **Transaction date** 11/16/2026 → infolog *Settlement period does not exist.* (title *Settle sales tax for from on 11/16/2026*).",
    ),
}


def main() -> None:
    wb = load_workbook(OUT)
    ws = wb[wb.sheetnames[0]]
    rows_out: list[tuple[str, str, str]] = []
    removed = 0
    ar_before = ar_after = 0

    for row in ws.iter_rows(min_row=2, values_only=True):
        if not row or not row[0]:
            continue
        app, mod, why = str(row[0]), str(row[1] or ""), str(row[2] or "")
        is_ar = "accounts receivable" in mod.lower()
        if is_ar:
            ar_before += 1
        if is_ar and any(s.lower() in mod.lower() for s in REMOVE_SUBSTR):
            removed += 1
            continue
        if is_ar:
            ar_after += 1
            for key, (new_mod, new_why) in AR_SME.items():
                if key.lower() in mod.lower():
                    mod, why = new_mod, new_why
                    break
        rows_out.append((app, mod, why))

    max_row = ws.max_row
    if max_row >= 2:
        ws.delete_rows(2, max_row - 1)
    for r in rows_out:
        ws.append(r)
    wb.save(OUT)
    print(f"removed_ar={removed}")
    print(f"ar_before={ar_before}")
    print(f"ar_after={ar_after}")
    print(f"total_rows={len(rows_out)}")


if __name__ == "__main__":
    main()