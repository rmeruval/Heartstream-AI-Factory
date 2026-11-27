"""Single workbook reconcile: all 2026-11-16 F&O gap closures + CRM consolidate."""
from __future__ import annotations

import re
import sys
from pathlib import Path

from openpyxl import Workbook

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.consolidate_mapping_gaps_2026_11_16 import (  # noqa: E402
    CRM_GAP_ROWS,
    HEADERS,
    REMOVE_MODULE_KEYS,
    app_sort_key,
    fno_sort_key,
    norm_module_key,
    topic_key,
)


def row_rank(row: tuple[str, str, str]) -> int:
    mod = row[1].lower()
    if "sales hub" in mod or "customer service hub" in mod:
        return 2
    if "crm sitemap" in mod:
        return 1
    return 0
from scripts.rebuild_mapping_gaps_ar_closure_2026_11_16 import AR_SME, REMOVE_SUBSTR as AR_REMOVE  # noqa: E402

DUMP = ROOT / "artifacts" / "intake" / "_gap_dump.txt"
OUT = ROOT / "artifacts" / "intake" / "mapping-gaps.xlsx"

GLOBAL_REMOVE = [
    *AR_REMOVE,
    "New vendor address and contact",
    "Vendor payment journal print",
    "Allocation journal lines",
    "Validate and Post dialogs on a general journal",
    "Bank statement reconciliation flyout",
    "Customer payment journal settle and Post",
    "Customer payment journal Post",
    "Credit limit adjustment Post",
    "Settle and post sales tax OK",
    "Vendor payment journal settle and Post",
    "Direct URL probes for collection UI",
    "Aged balances Write off dialog",
    "Customer aging report output",
    "Customer account statement run",
    "Budget register lines Save and validation",
    "General journal Post after budget register",
    "Project journal Validate and Post",
    "Reconcile account and manual match",
    "Fixed asset management Analytics tab",
    "Project contract New and funding",
    "Project contract funding warning",
]

AP_WHY: dict[str, str] = {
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

PMA_WHY: dict[str, str] = {
    "Project quotation New and workflow": (
        "Create quotation slide-in (Customer, General, Delivery, Administration, Template) opened "
        "gap-closure pass 6; draft quotation id on form. Lines, workflow, and Send not opened."
    ),
    "Project Manage Expense Item Fee journals": (
        "HSUS partial-tour 2026-11-17 (4f68a6): HSUS-000011 Manage Item → InventJournalTableProject "
        "(caption Item HSUS-000011 : Test); Manage Fee → ProjJournalTableRevenue (caption Fee HSUS-000011 : "
        "Test). Manage Expense pass 6 LedgerjournalTable7 unchanged. No journal post."
    ),
    "Invoice proposal from project Manage": (
        "HSUS partial-tour 2026-11-17 (4f68a6): action search Project invoice proposals → Manage > Bill "
        "on HSUS-000011 → ProjInvoiceProposalListPage scoped (Project invoice proposals: HSUS-000011 : Test). "
        "Flyout list also verified. Post not clicked (tour rule)."
    ),
    "Project groups New": (
        "HSUS partial-tour 2026-11-17: mi=ProjGroup New → General fast tab (Project group, Name, "
        "Default line property); Escape — no group saved."
    ),
    "Reverse posted hour and fee journals": (
        "HSUS partial-tour 2026-11-17 (4f68a6): TC009 hour ProjJournalTableEmpl posted HSUS-000006 — More → "
        "Reverse → Copy lines to a new journal; Cancel (line project HSUS-000011 Internal). TC010 fee "
        "(partial): TC010 finish pass created T&M project HSUS-000045, contract HSUS-000003, unposted fee "
        "HSUS-000034 — no fee post, no Reverse dialog. Cleanup same pass — deleted HSUS-000034, HSUS-000045, "
        "HSUS-000003 (Delete → Yes). Fee Reverse dialog still needs posted fee on HS-TM + ACC-US-201 then "
        "More → Reverse → Cancel."
    ),
    "Project stage and journal warning": (
        "HSUS partial-tour 2026-11-17 (4f68a6): Project stage flyout on HSUS-000011 — Created / In process / "
        "Finished; Created change → OK/Cancel; Cancel only. Dummy HSUS-000042 Created → Manage → Hour → "
        "HSUS-000032 not posted; New hour line → infolog: Project stage Created does not allow recording in "
        "this project HSUS-000042. Dummies HSUS-000042, HSUS-000032, HSUS-000033 deleted after tour."
    ),
    "Project journal Validate and Post": (
        "Unrestricted pass 2026-11-17 (4f68a6): mi=LedgerjournalTable7 (Expense) — not-posted PrjExp "
        "HSUS-000215 selected; More overflow exposes Validate and Post (enabled). Validate clicked; "
        "Post submenu not confirmed (Show filter intercepted click). Hour/Item/Fee flyouts unchanged."
    ),
}

BUDGETING_WHY = {
    "Purchase order Budget checking": (
        "HSUS partial-tour 2026-11-17 (4f68a6): Path **`PurchTable`** — **PO-000185** on grid (Demo Vendor 1). **Budget checking** command not completed in automation "
        "(row select blocked by `ShellBlockingDiv` / filter overlay). Cross-ref AP PO header **Budget check results** fast tab; re-run list **Edit** + "
        "action search **Budget checking** manually."
    ),
    "Budget register lines Save and validation": (
        "Unrestricted pass 2026-11-17 (4f68a6): BudgetTransactions draft HSUS-000006 — Edit, Lines, "
        "Add line, amount 100 USD Expense; Save (Ctrl+S) without dimension values → infolog "
        "Field 'Dimension values' must be filled in. Header Revert validation unchanged (pass 2)."
    ),
    "General journal Post after budget register": (
        "Unrestricted pass 2026-11-17 (4f68a6): LedgerJournalTable GenJrn batch HSUS-000055 "
        "(Modified by 314653) — action search Validate → infolog Operation completed / Journal is OK. "
        "More → Post disabled on lineless batch (same pattern as GL TC006)."
    ),
}

CBM_WHY: dict[str, str] = {
    "Reconcile account and manual match": (
        "Unrestricted pass 2026-11-17 (4f68a6): BankAccountTableListPage — BOA row path per "
        "cash-and-bank-reference: Reconcile → Account reconciliation → Transactions opens account "
        "reconciliation (Show transactions All/Not cleared/Cleared, Reconcile account, Mark selected "
        "as cleared). Reconcile account not clicked (tour rule; no new statement saved)."
    ),
}

CC_WHY: dict[str, str] = {
    "Review and process collection letters": (
        "HSUS partial-tour 2026-11-17 (4f68a6): Not opened this pass — single-tab tour deferred after AP list overlay blocked automation. "
        "Pass 4 (tab 5a0467) opened **Create collection letters** and **Post collection letters** on `DefaultDashboard` (**Cancel** only). "
        "**Review and process collection letters** leaf still needed for TC001 `mi`/columns."
    ),
}

FA_WHY: dict[str, str] = {
    "Data management Import": (
        "HSUS partial-tour 2026-11-17 (4f68a6): Dashboard **Data management** tile → "
        "mi=DM_DataManagementWorkspaceMenuItem; **Import** tile → Import page (Group name, Description, "
        "Data project operation type, Project category, Truncate entity data; Selected entities columns "
        "Entity, View map, Execution unit, Level in execution unit, Sequence, Source data format, …). "
        "Commands Import now, Import in batch, Re-import, Add file, Add template. No import run."
    ),
    "Fixed asset disposals report body": (
        "HSUS partial-tour 2026-11-17 (4f68a6): mi=Output:AssetDisposal; Destination **Screen**; OK → "
        "SSRS viewer **Fixed asset disposals** — **Back**, **Export**, **Reload**, **Options**, **Refresh**. "
        "Report grid columns not in a11y (SSRS viewer)."
    ),
    "Fixed asset roll forward report body": (
        "HSUS partial-tour 2026-11-17 (4f68a6): mi=Output:AssetRollForward; dialog **From date**, **To date**, "
        "**Currency**, **Format mapping** (lookup **Fixed asset roll forward**); OK → embedded browser "
        "pop-up-blocker toast; GER run opens **AssetRollForward.xlsx** blob tab (Excel ER output, not in-app "
        "SSRS grid)."
    ),
    "Purchase orders from Fixed assets": (
        "HSUS partial-tour 2026-11-17 (4f68a6): mi=AssetParameters — **Purchase orders** fast tab: "
        "Allow asset acquisition from Purchasing, Restrict asset acquisition posting to user group, "
        "Create asset during product receipt or invoice posting, Check for fixed assets creation during "
        "line entry. No separate PO list leaves on the Fixed assets flyout (tour rule; no **New** PO)."
    ),
}


def load_dump_rows() -> list[tuple[str, str, str]]:
    rows: list[tuple[str, str, str]] = []
    raw = DUMP.read_bytes()
    if raw.startswith(b"\xff\xfe") or raw.startswith(b"\xfe\xff"):
        text = raw.decode("utf-16", errors="replace")
    else:
        text = raw.decode("utf-8-sig", errors="replace")
    for line in text.splitlines():
        if line.startswith("==="):
            if "2026-11-16-crm" in line:
                break
            continue
        if not line.strip() or line.startswith("Application|"):
            continue
        parts = line.split("|", 2)
        if len(parts) < 3:
            continue
        rows.append((parts[0], parts[1], parts[2]))
    return rows


def should_remove(mod: str) -> bool:
    ml = mod.lower()
    return any(s.lower() in ml for s in GLOBAL_REMOVE)


def apply_ar_sme(mod: str, why: str) -> tuple[str, str]:
    for key, (new_mod, new_why) in AR_SME.items():
        if key.lower() in mod.lower():
            return new_mod, new_why
    return mod, why


def apply_ap_why(mod: str, why: str) -> str:
    ml = mod.lower()
    if "accounts payable" not in ml:
        return why
    for key, new_why in AP_WHY.items():
        if key in ml:
            return new_why
    return why


def apply_pma_why(mod: str, why: str) -> str:
    for key, new_why in PMA_WHY.items():
        if key in mod:
            return new_why
    return why


def apply_budgeting_why(mod: str, why: str) -> str:
    for key, new_why in BUDGETING_WHY.items():
        if key in mod:
            return new_why
    return why


def apply_cbm_why(mod: str, why: str) -> str:
    for key, new_why in CBM_WHY.items():
        if key in mod:
            return new_why
    return why


def apply_fa_why(mod: str, why: str) -> str:
    if "fixed assets" not in mod.lower():
        return why
    for key, new_why in FA_WHY.items():
        if key in mod:
            return new_why
    return why


def apply_cc_why(mod: str, why: str) -> str:
    if "credit and collections" not in mod.lower():
        return why
    for key, new_why in CC_WHY.items():
        if key in mod:
            return new_why
    return why


def main() -> None:
    raw = load_dump_rows()
    out: list[tuple[str, str, str]] = []
    removed = 0
    for app, mod, why in raw:
        if norm_module_key(mod) in REMOVE_MODULE_KEYS:
            removed += 1
            continue
        if should_remove(mod):
            removed += 1
            continue
        if "accounts receivable" in mod.lower():
            mod, why = apply_ar_sme(mod, why)
        why = apply_ap_why(mod, why)
        why = apply_pma_why(mod, why)
        why = apply_budgeting_why(mod, why)
        why = apply_cbm_why(mod, why)
        why = apply_fa_why(mod, why)
        why = apply_cc_why(mod, why)
        out.append((app, mod, why))

    out.extend(CRM_GAP_ROWS)

    by_topic: dict[str, tuple[str, str, str]] = {}
    topic_order: list[str] = []
    for row in out:
        if "help and support" in norm_module_key(row[1]) and "crm sitemap" in row[1].lower():
            continue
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
    ws = wb.active
    ws.title = "Mapping gaps"
    ws.append(HEADERS)
    for row in unique:
        ws.append(row)
    staging = OUT.with_suffix(".new.xlsx")
    wb.save(staging)
    try:
        staging.replace(OUT)
    except OSError:
        print(f"WARNING: close {OUT.name} in Excel; saved to {staging.name}")

    dump_out = DUMP
    lines = ["=== artifacts/intake/mapping-gaps.xlsx (open gaps only; sync from reconcile) ==="]
    lines.append("|".join(HEADERS))
    for app, mod, why in unique:
        lines.append(f"{app}|{mod}|{why}")
    dump_out.write_text("\n".join(lines) + "\n", encoding="utf-8")

    fa = sum(1 for _, m, _ in unique if "fixed assets" in m.lower())
    pma = sum(1 for _, m, _ in unique if "project management" in m.lower())
    ap = sum(1 for _, m, _ in unique if "accounts payable" in m.lower())
    ar = sum(1 for _, m, _ in unique if "accounts receivable" in m.lower())
    print(f"source_rows={len(raw)} removed={removed} total_rows={len(unique)}")
    print(f"ap={ap} ar={ar} fa={fa} pma={pma}")


if __name__ == "__main__":
    main()