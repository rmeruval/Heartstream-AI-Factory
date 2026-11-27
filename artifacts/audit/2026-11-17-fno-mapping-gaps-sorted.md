# FNO mapping gaps — sorted and classified (2026-11-17)

## What

Extracted **39** Finance and Operations rows from `artifacts/intake/mapping-gaps.xlsx`, classified each gap, sorted by module order (`FNO_MODULE_ORDER`), and wrote `artifacts/intake/fno-mapping-gaps.xlsx`.

## Why

Operator requested FNO gaps sorted out separately from CRM (8 rows remain in the combined workbook).

## Summary

| Module (FNO.xlsx sheet) | Gap rows |
| --- | ---: |
| General Ledger | 7 |
| Accounts Payable | 6 |
| Accounts Receivable | 3 |
| Fixed Assets | 11 |
| Budgeting | 2 |
| Cash and Bank Management | 1 |
| Credit and Collections | 3 |
| Project Mgmt and Accounting | 6 |
| **Total FNO** | **39** |

### By gap class

| Gap class | Count |
| --- | ---: |
| UI absent or invalid mi | 8 |
| UI disabled (data/state) | 4 |
| Partial tour (not opened) | 2 |
| Message not reproduced | 5 |
| Dialog incomplete | 18 |
| Empty / no rows | 2 |

### Rows (module order)

- **General ledger — Duplicate main account error (FNO TC014)** (TC014) — *Message not reproduced*
  The duplicate-account error was not triggered. The message text is not recorded.

- **General ledger — Foreign currency revaluation Reverse (FNO TC010, TC015)** (TC010, TC015) — *Dialog incomplete*
  The revaluation run dialog was captured and cancelled. The history grid had no posted revaluation rows, so there was no row on which to open Reverse.

- **General ledger — Ledger accruals dialog (FNO TC018–TC019)** (TC018, TC019) — *Dialog incomplete*
  Ledger accruals is under Functions on a GenJrn voucher, but the click did not expose dialog fields. Vendor invoice lines have no Functions group, and action search plus Enter did not open the dialog.

- **General ledger — Posted transactions by journal (FNO TC018 step 10)** (TC018) — *UI absent or invalid mi*
  No matching leaf was seen under Inquiries and reports. Direct menu items LedgerTransPerJour and LedgerTransByJour do not exist in HSUS, and page search stayed on the dashboard.

- **General ledger — Print journal (FNO TC008)** (TC008) — *Dialog incomplete*
  Print sits under batch More as a nested flyout. The accessibility tree kept child print layouts collapsed, so the print parameter dialog never appeared.

- **General ledger — Retrieve periodic journal into a general journal (FNO TC009)** (TC009) — *UI absent or invalid mi*
  Periodic journals exist (LedgerJournalTable2). GenJrn voucher Functions and line More have no Periodic journal or Retrieve action, and action search did not return a selectable hit.

- **General ledger — Reverse posted general journal (FNO TC016)** (TC016) — *UI absent or invalid mi*
  Tour stayed on Show = Not posted. More on an unposted GenJrn batch has no Reverse. Reverse is expected only on a posted GenJrn batch, and that dialog was not opened.

- **Accounts payable — Duplicate vendor account message (FNO TC013)** (TC013) — *Message not reproduced*
  The duplicate vendor account error was not triggered, so the message text is not recorded.

- **Accounts payable — Purchase order site and warehouse warning (FNO TC018, TC020)** (TC018, TC020) — *Message not reproduced*
  A new purchase order without site or warehouse was not attempted, so the warning dialog is not recorded.

- **Accounts payable — Purchase order workflow, receipt, and invoice (FNO TC002)** (TC002) — *Empty / no rows*
  All purchase orders list was opened. Approval workflow, product receipt, and vendor invoice from the PO were not run.

- **Accounts payable — Reverse posted vendor invoice journal (FNO TC005)** (TC005) — *UI absent or invalid mi*
  Gap-closure 2026-11-16: Posted APInvoice HSUS-000005 lines opened (voucher HSUS-130000000, vendor HSUS-000003). Batch More has no Reverse. Action search Reverse transaction + Enter on posted line produced no dialog.

- **Accounts payable — Settle transactions (FNO TC006, TC008)** (TC006, TC008) — *UI disabled (data/state)*
  Gap-closure 2026-11-16: Settle transactions stays disabled on posted vendor invoice line with vendor HSUS-000003 and Credit 1,000.00; settlement grid not opened. Payment journal settle not re-toured on this pass.

- **Accounts payable — Validate and Post result dialogs** — *UI disabled (data/state)*
  Gap-closure 2026-11-16: Vendor New without Group shows infolog Field 'Group' must be filled in. Posted invoice journal line New/Delete/Settle disabled; batch Validate/Post disabled on posted rows. No post run (tour rule).

- **Accounts receivable — Customer payment Settle transactions (FNO TC004)** (TC004) — *UI disabled (data/state)*
  Settle transactions stays disabled on CustPay lines when the journal is empty (HSUS-000273) or already posted (HSUS-000004). Needs an open payment line with unsettled invoices before PS steps can open the settlement grid.

- **Accounts receivable — Free text invoice Post (FNO TC003, TC010)** (TC003, TC010) — *Dialog incomplete*
  Posted HSUS-000001 header/lines are mapped. New-line main account 401100 not in Show valid; Post not completed. Dummy not-posted headers use C- accounts only and are deleted after mapping.

- **Accounts receivable — Sales order confirm / pick / pack / invoice (FNO TC002)** (TC002) — *Partial tour (not opened)*
  SO-000222 action labels under Sell, Pick and pack, and Invoice are recorded. Running Confirm now, picking list, packing slip, or Invoice would update or post the order; dialogs not opened.

- **Fixed assets — Company list** — *Dialog incomplete*
  The company button did not open a company list in the Fixed assets passes.

- **Fixed assets — Create budget depreciation proposal menu item** — *Dialog incomplete*
  Only Create journal and Cancel were seen, and the URL was still the dashboard. The menu item name is unconfirmed.

- **Fixed assets — Create depreciation proposal, Create journal** — *UI absent or invalid mi*
  The proposal form fields were mapped. Create journal returned: Date is not in an open fiscal period. A created depreciation journal was not produced.

- **Fixed assets — Data management Import** — *Dialog incomplete*
  HSUS partial-tour 2026-11-17 (4f68a6): Dashboard **Data management** tile → mi=DM_DataManagementWorkspaceMenuItem; **Import** tile → Import page (Group name, Description, Data project operation type, Project category, Truncate entity data; Selected entities columns Entity, View map, Execution unit, …

- **Fixed assets — Fixed asset budget journal lines** — *Message not reproduced*
  The budget journal list and commands were seen. Lines was not opened, so budget journal line columns are not recorded.

- **Fixed assets — Fixed asset disposals report body** — *Dialog incomplete*
  HSUS partial-tour 2026-11-17 (4f68a6): mi=Output:AssetDisposal; Destination **Screen**; OK → SSRS viewer **Fixed asset disposals** — **Back**, **Export**, **Reload**, **Options**, **Refresh**. Report grid columns not in a11y (SSRS viewer).

- **Fixed assets — Fixed asset roll forward report body** — *Dialog incomplete*
  HSUS partial-tour 2026-11-17 (4f68a6): mi=Output:AssetRollForward; dialog **From date**, **To date**, **Currency**, **Format mapping** (lookup **Fixed asset roll forward**); OK → embedded browser pop-up-blocker toast; GER run opens **AssetRollForward.xlsx** blob tab (Excel ER output, not in-app SSRS…

- **Fixed assets — Fixed assets workflows** — *Message not reproduced*
  The workflow configuration list opened with no workflow rows, so workflow steps are not recorded.

- **Fixed assets — Future value of fixed assets report parameters** — *Dialog incomplete*
  OK, Cancel, and Change were mixed with a previous Create journal dialog. Parameter fields were not isolated, so report fields must not be named.

- **Fixed assets — Purchase orders from Fixed assets** — *Dialog incomplete*
  HSUS partial-tour 2026-11-17 (4f68a6): mi=AssetParameters — **Purchase orders** fast tab: Allow asset acquisition from Purchasing, Restrict asset acquisition posting to user group, Create asset during product receipt or invoice posting, Check for fixed assets creation during line entry. No separate …

- **Fixed assets — Transfer fixed assets form** — *UI disabled (data/state)*
  Transfer was clicked. No form opened. The message was that books cannot be transferred until status is Open or Closed. The toured book SLLR was Not yet acquired.

- **Budgeting — Purchase order Budget checking (FNO TC007)** (TC007) — *Dialog incomplete*
  HSUS partial-tour 2026-11-17 (4f68a6): Path **`PurchTable`** — **PO-000185** on grid (Demo Vendor 1). **Budget checking** command not completed in automation (row select blocked by `ShellBlockingDiv` / filter overlay). Cross-ref AP PO header **Budget check results** fast tab; re-run list **Edit** + …

- **Budgeting — Update budget balances (FNO TC001)** (TC001) — *UI absent or invalid mi*
  Flyout and Budget register entries (BudgetTransactions) are mapped. Periodic update-budget-balances was not run; no matching Periodic leaf title was confirmed on HSUS pass 3.

- **Cash and bank management — Bank reconciliation menu (FNO TC005)** (TC005) — *UI absent or invalid mi*
  Direct mi=BankReconciliation and flyout Bank reconciliation return Buffer for call of BankReconciliation is not specified on HSUS. Working path is bank list to Account reconciliation only.

- **Credit and collections — Collections cases create and resolve (FNO TC006)** (TC006) — *Dialog incomplete*
  Collections cases list (CustCollectionsCaseListPage) was opened. Create, dispute, and resolve case dialogs were not run.

- **Credit and collections — NSF Payment command (FNO TC008)** (TC008) — *Dialog incomplete*
  Customer payment journal and All customers Collect on ACC-US-001 were toured. NSF Payment was not observed on the journal header or Collect menu without a posted payment or customer Collections context.

- **Credit and collections — Review and process collection letters (FNO TC001)** (TC001) — *Partial tour (not opened)*
  HSUS partial-tour 2026-11-17 (4f68a6): Not opened this pass — single-tab tour deferred after AP list overlay blocked automation. Pass 4 (tab 5a0467) opened **Create collection letters** and **Post collection letters** on `DefaultDashboard` (**Cancel** only). **Review and process collection letters**…

- **Project management and accounting — Invoice proposal from project Manage (FNO TC008)** (TC008) — *Dialog incomplete*
  HSUS partial-tour 2026-11-17 (4f68a6): action search Project invoice proposals → Manage > Bill on HSUS-000011 → ProjInvoiceProposalListPage scoped (Project invoice proposals: HSUS-000011 : Test). Flyout list also verified. Post not clicked (tour rule).

- **Project management and accounting — Project Manage Expense Item Fee journals (FNO TC005–TC007)** (TC005, TC007) — *Dialog incomplete*
  HSUS partial-tour 2026-11-17 (4f68a6): HSUS-000011 Manage Item → InventJournalTableProject (caption Item HSUS-000011 : Test); Manage Fee → ProjJournalTableRevenue (caption Fee HSUS-000011 : Test). Manage Expense pass 6 LedgerjournalTable7 unchanged. No journal post.

- **Project management and accounting — Project groups New (FNO TC014)** (TC014) — *Dialog incomplete*
  HSUS partial-tour 2026-11-17: mi=ProjGroup New → General fast tab (Project group, Name, Default line property); Escape — no group saved.

- **Project management and accounting — Project quotation New and workflow (FNO TC001)** (TC001) — *Empty / no rows*
  Create quotation slide-in (Customer, General, Delivery, Administration, Template) opened gap-closure pass 6; draft quotation id on form. Lines, workflow, and Send not opened.

- **Project management and accounting — Project stage and journal warning (FNO TC012)** (TC012) — *Dialog incomplete*
  HSUS partial-tour 2026-11-17 (4f68a6): Project stage flyout on HSUS-000011 — Created / In process / Finished; Created change → OK/Cancel; Cancel only. Dummy HSUS-000042 Created → Manage → Hour → HSUS-000032 not posted; New hour line → infolog: Project stage Created does not allow recording in this p…

- **Project management and accounting — Reverse posted hour and fee journals (FNO TC009–TC010)** (TC009, TC010) — *UI absent or invalid mi*
  HSUS partial-tour 2026-11-17 (4f68a6): TC009 hour ProjJournalTableEmpl posted HSUS-000006 — More → Reverse → Copy lines to a new journal; Cancel (line project HSUS-000011 Internal). TC010 fee (partial): TC010 finish pass created T&M project HSUS-000045, contract HSUS-000003, unposted fee HSUS-000034…

## Validation

- Source row count FNO: 39 (combined workbook 47 − 8 CRM = 39 FNO)
- Output: `artifacts/intake/fno-mapping-gaps.xlsx`

## Workflow status

COMPLETE

## Next command

Module gap-closure passes against `fno-mapping-gaps.xlsx` as needed; CRM gaps stay in `mapping-gaps.xlsx`.
