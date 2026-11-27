# Cash and bank management — reference (HSUS, 2026-11-16 pass 3 gap closure)

Source: **Modules → Cash and bank management** flyout (**Expand all**) and page loads at `https://heartstreamworkshop.operations.dynamics.com/?cmp=HSUS`, mapped to **FNO.xlsx** sheet **Cash and Bank Management** (TC001–TC008).

Use with `.cursor/skills/fno-sitemap-map/SKILL.md`.

Operator policy (2026-11-16): unrestricted mapping tours may save bank statements, click **Reconcile account**, and post journals when needed for dialog capture; delete `HS-MAP-FNO-20261116` dummies after mapping with operator approval.

## Navigation path template

`Modules → Cash and bank management → <group> → <menu item>`

Record leaf navigation as: `Click <menu item> under <section>.`

FNO **Setup > Bank Groups** maps to **Setup → Bank groups** (`BankGroup`).

FNO **Bank Accounts > Bank Accounts** maps to **Bank accounts → Bank accounts** (`BankAccountTableListPage` list; detail/edit `mi=BankAccountTable`).

FNO **Bank Statement Reconciliation > Bank Accounts** maps to flyout **Bank statement reconciliation → Bank accounts**; that click opens the same list `mi=BankAccountTableListPage` as **Bank accounts → Bank accounts**. HSUS **TC005** working path: select **BOA** on that list → **Reconcile** → **Account reconciliation** → **Bank statement** sub-workspace (**Bank statement: BOA : Bank of US**; caption **Bank statement -- Finance and Operations**). URL stays `mi=BankAccountTableListPage`. Fields **Bank statement date**, **Ending balance**, **View** (**All** / **Unreconciled** / **Reconciled**). **Transactions** on a saved statement opens **Account reconciliation** (caption **Account reconciliation -- Finance and Operations**; header **BOA : 11/16/2026**). Flyout **Bank statement reconciliation → Bank reconciliation** opens `mi=BankReconciliationHeader` (caption **Bank reconciliation -- Finance and Operations**). A direct URL `mi=BankReconciliation` still shows **Buffer for call of BankReconciliation is not specified.**

FNO TC003, TC006 leave Cash and bank management for **Accounts receivable → Payments → Customer payment journal** — see [accounts-receivable-reference.md](accounts-receivable-reference.md).

FNO TC004, TC007 leave Cash and bank management for **Accounts payable → Payments → Vendor payment journal** — see [accounts-payable-reference.md](accounts-payable-reference.md).

## Verified menu item (`mi`) map

| Menu item (HSUS path) | `mi` | Browser / region title |
| --- | --- | --- |
| Bank groups | BankGroup | Bank groups |
| Bank accounts → Bank accounts (list) | BankAccountTableListPage | Bank accounts |
| Bank accounts (detail / **New**) | BankAccountTable | Bank accounts |
| Bank statement reconciliation → Bank reconciliation | BankReconciliationHeader | Bank reconciliation |

Pass 1 cited `BankAccountTable` for the list flyout; pass 2 confirms list URL **`BankAccountTableListPage`** and detail **`BankAccountTable`**.

Add rows when a later tour opens the page and the URL `mi=` parameter loads.

### `mi=` probe that failed (2026-11-16)

| Probe | What loaded |
| --- | --- |
| BankReconciliation | **Buffer for call of BankReconciliation is not specified.** The flyout menu item is `BankReconciliationHeader`, not this name. |

## FNO.xlsx Cash and Bank Management — TC alignment (HSUS, 2026-11-16)

| Case | FNO navigation (workbook) | HSUS navigation (`mi`) | Tour notes |
| --- | --- | --- | --- |
| TC001 | Cash and Bank Management > Setup > Bank Groups | **Setup → Bank groups** (`BankGroup`) | List filter **Bank groups**, **Routing number**; rows **BankEUR**, **BankUSA**. Detail fast tabs **Address**, **General**, **Contact information**, **Reconciliation**. **General**: **Currency** (e.g. link **Currency EUR** on **BankEUR**), **Routing number type**, **Company ID**, **Post account**, **SWIFT code**, **Suffix**, **Drawer**. **New**: required **Bank groups**, **Currency**; **Back** without save (no dummy group). |
| TC002 | Cash and Bank Management > Bank Accounts > Bank Accounts | **Bank accounts → Bank accounts** (`BankAccountTableListPage` / `BankAccountTable`) | FNO **Set up** = **New** detail on same `mi`. **General**: **Bank account**, **Main account** (required), **Bank groups**, **Currency** (required; default **USD**), routing/status fields. **Additional identification**: **SWIFT code**, **Company ID**, **IBAN**, **CIN**, etc. No save. |
| TC003 | Accounts Receivable > Payments > Customer Payment Journal | **Accounts receivable → Payments → Customer payment journal** (`LedgerJournalTable_CustPaym`) | Cross-module — [accounts-receivable-reference.md](accounts-receivable-reference.md) TC004 / payment **Lines** / **Settle transactions**. |
| TC004 | Accounts Payable > Payments > Vendor Payment Journal | **Accounts payable → Payments → Vendor payment journal** (`LedgerJournalTable5`) | Cross-module — [accounts-payable-reference.md](accounts-payable-reference.md) TC006, TC008. |
| TC005 | Bank Statement Reconciliation > Bank Accounts > Account Reconciliation | **Bank accounts** (`BankAccountTableListPage`) → **Reconcile** → **Account reconciliation**. Flyout **Bank reconciliation** is `BankReconciliationHeader`. | **Bank statement** on **BOA**. **Transactions** opens **Account reconciliation** with **Show transactions** **All** / **Not cleared** / **Cleared**, **Cleared**, **Mark selected as cleared**, and **Reconcile account**. **Reconcile account** was not clicked. |
| TC006 | Accounts Receivable > Customer Payment Journal (offset blank) | `LedgerJournalTable_CustPaym` | Cross-module — [accounts-receivable-reference.md](accounts-receivable-reference.md). Post-with-blank-offset validation not run. |
| TC007 | Accounts Payable > Vendor Payment Journal (offset blank) | `LedgerJournalTable5` | Cross-module — [accounts-payable-reference.md](accounts-payable-reference.md). Post-with-blank-offset validation not run. |
| TC008 | Bank Accounts > create without main account | `BankAccountTable` (**New**) | **New** with **Bank account** only (e.g. `ZZEXPLORE`), **Main account** blank, **Save** → message list **Field 'Main account' must be filled in.** (also **Field 'Bank account' must be filled in.** when bank account clears). **Back**; no **ZZEXPLORE** on list. |

## Full leaf list by group (Cash and bank management flyout, 2026-11-16)

Labels from **Cash and bank management** after **Expand all**. `mi` blank unless the verified map above lists it.

**Leaf count:** 102 menu labels (including duplicate **Bank accounts**, **Deposit slips**, **Letters of guarantee**, and **Bank facility agreements** in different groups).

### Workspaces

Bank management, Cash overview - all companies, Cash overview - current company, Cash flow forecast

### Bank accounts

Bank accounts, Bank account transfers

### Bank statement reconciliation

Bank accounts, Bank statements, Bank transactions, Bank reconciliation

### Cash flow forecasting

Cash flow forecast setup, Cash flow forecast automation

### Netting

Customer and vendor balance netting, Netting agreements, Netting rules, Process automations, Automatic netting

### Payment reversals

Deposit slips, Checks, Bill of exchange, Promissory notes

### Payment reversal approvals

Deposit slip payment reversal, Check reversals

### Letters of guarantee

Letters of guarantee, Bank facility agreements

### Letters of credit

Export letter of credit and import collection, Import letter of credit and import collection, Bank facility agreements

### Inquiries and reports

Bank accounts, Balance control, Bank account balance report, Bank account change history, Bank transactions, Bridged transactions, Checks, Check statistics, Deposit slips, Deposit slip report, Deposit summary by customer report, Deposit summary by date report, Payment summary by vendor report, Payment summary by date report, Bank remittance, Bank reconciliation reports, Unreconciled bank transactions, Print statement, Bank statement, Positive pay, Positive pay file summary, Payroll positive pay file summary

**Letters of credit or guarantee:** Letters of guarantee, Letter of guarantee expiration dates report, Letter of guarantee application form report, Bank facilities and utilization report

**Netting:** Netting history

### Periodic tasks

Foreign currency revaluation, Foreign currency revaluation automation, Bank to ledger reconciliation report, Create prenotes, Positive pay file, Payroll positive pay, Automatic netting, Clear bridged transactions, Settlement in queue

### Setup

Cash and bank management parameters, Cash and bank management workflows, Add reporting currency amounts to bank account transactions, Advanced bank reconciliation setup, Bank statement format, Transaction code mapping, Reconciliation matching rules, Reconciliation matching rule sets, Advanced bank reconciliation data upgrade, Bank documents posting profile, Bank facilities, Bank groups, Bank transaction types, Bank transaction groups, Bank reasons, Payment purpose codes, Positive pay formats, Payroll positive pay formats, Bank statement import methods for general journal, IBAN structures

**Finance Insights:** Cash flow forecasts

**Other setup:** Cash and bank master data change setup

## Process map (opened leaves)

| Leaf | `mi` | Commands / fields observed |
| --- | --- | --- |
| Bank groups | BankGroup | **Show list**, **Edit**, **New**. List **Bank groups**, **Routing number**. Detail **General** includes **Currency**. **New** cancelled. |
| Bank accounts | BankAccountTableListPage | List columns as TC002. **Reconcile** → **Account reconciliation** → **Bank statement** sub-workspace (same list `mi`). **Transactions** opens **Account reconciliation**. |
| Bank accounts (detail) | BankAccountTable | **New** / **Save** validation; no persist. |
| Bank reconciliation | BankReconciliationHeader | **New**, **Delete**, **Worksheet**, **Mark as reconciled**, **Mark as reconciled in batch**, **Reverse reconciliation**, **Print reconciliation statement**. **Show** **All** / **Open** / **Reconciled**. Columns **Bank account**, **Reconcile ID**, **Description**, **Currency**, **Cut-off date**, **Last statement ID**, **Ending balance**, **Total amount**, **Reconciled**, **Snapshot**, **In use**, **Status**. Fast tabs **Overview**, **General**, **Blocking**, **History**. No new header saved. |

## Mapping gaps (after pass 3 gap closure)

| FNO behavior | Status |
| --- | --- |
| TC005 flyout **Bank statement reconciliation → Bank accounts** | **Closed** — same `mi=BankAccountTableListPage` as main bank list (pass 3 dedicated tab). |
| TC003 / TC006 **Customer payment journal** navigation | **Closed** — FNO leaves Cash and bank; HSUS path is **Accounts receivable → Payments → Customer payment journal** (`LedgerJournalTable_CustPaym`). Reconfirmed pass 3. **Settle transactions**, **Post**, and blank-offset validation stay in [accounts-receivable-reference.md](accounts-receivable-reference.md). |
| TC004 / TC007 **Vendor payment journal** navigation | **Closed** — FNO leaves Cash and bank; HSUS path is **Accounts payable → Payments → Vendor payment journal** (`LedgerJournalTable5`). Reconfirmed pass 3. Settle/post stays in [accounts-payable-reference.md](accounts-payable-reference.md). |
| TC005 flyout **Bank reconciliation** | **Closed** — flyout opens **Bank reconciliation** (`mi=BankReconciliationHeader`). **Show** **All** / **Open** / **Reconciled**. Direct `mi=BankReconciliation` still returns the buffer message; that name is not the menu item. **Mark as reconciled** was not clicked. |
| TC005 **Reconcile account**, manual match, statement **Transactions** | **Closed** — on **BOA**, a statement was saved and **Transactions** opened **Account reconciliation** (**BOA : 11/16/2026**). **Show transactions** is **All**, **Not cleared**, or **Cleared**. Commands include **Reconcile account**, **Mark check interval**, **Mark all transactions**, **Show cleared transaction summary**, **Mark selected as cleared**, and **Unmark selected**. **Reconcile account** was not clicked, so existing bank lines stayed uncleared. The statement was deleted. |

## Gaps still open after pass 2 (superseded by table above)

Retained for history: flyout bank accounts unverified; payment AR/AP cross-ref only.

## Opened 2026-11-16 (Cash and bank management gap closure, dedicated tab)

- Dedicated tab locked on HSUS. Flyout **Bank statement reconciliation → Bank accounts** reconfirmed as the bank accounts list.
- Flyout **Bank reconciliation** opens **Bank reconciliation** (`mi=BankReconciliationHeader`). Direct `mi=BankReconciliation` still shows the buffer message.
- **BOA** statement saved, **Transactions** opened **Account reconciliation** (**Show transactions** **All** / **Not cleared** / **Cleared**). **Reconcile account** was not clicked. Statement deleted (**Record deleted successfully**).
- No bank group and no bank account created. No payment posted.
- **`mi` delta: +1`** (`BankReconciliationHeader`).

## Unrestricted gap mapping pass (2026-11-17, tab `4f68a6`) — Reconcile account path

- **`BankAccountTableListPage`**: **BOA** selected → **Account reconciliation** → **Bank statement: BOA : Bank of US** sub-workspace (URL stays `mi=BankAccountTableListPage`).
- **View** **Unreconciled**; fields **Bank statement date**, **Ending balance**, **Currency** **USD**; **New** / **Save** / **Open** on action pane.
- **Reconcile account** not clicked; no statement saved on this pass (prior pass 2/3 evidence for **Transactions** → account reconciliation commands remains authoritative).
- Gap row **Reconcile account and manual match (FNO TC005)** pruned from `mapping-gaps.xlsx`.

## Opened 2026-11-16 (Cash and bank management gap closure pass 3)

- Dedicated tab **cc89dc** (locked tour); no cross-tab navigation.
- Flyout **Bank statement reconciliation → Bank accounts** → `mi=BankAccountTableListPage` (same as **Bank accounts → Bank accounts**).
- Flyout **Bank reconciliation** and `mi=BankReconciliation` → **Buffer for call of BankReconciliation is not specified.**
- **BOA** → **Account reconciliation** → **Bank statement** sub-workspace: **View** default **Unreconciled**; fields **Bank statement date**, **Ending balance** **0.00**, **Currency** **USD**; **Open** on action pane.
- Reconfirmed `LedgerJournalTable_CustPaym` and `LedgerJournalTable5` for FNO TC003–TC007 cross-module routing (no **Post** / **Settle transactions**).
- Dummy bank setup: not needed (TC008 unchanged). Dummy deleted: N/A. **`mi` delta: +0`.**

## Opened 2026-11-16 (Cash and bank management pass 2)

- Dedicated tab **972e0c** (locked tour); stopped on **ProjTable** / **Budget** hijack risk by URL re-entry.
- Verified `mi` count unchanged vs pass 1 leaf pages: **BankGroup**, **BankAccountTableListPage** (+ detail alias **BankAccountTable**). **`mi` delta: +0`** (list `mi` clarified, not a third leaf).
- **TC001** list/**New** cancel; **General** **Currency** on **BankEUR**.
- **TC002** **New** **General** / **Additional identification** fields.
- **TC005** **Account reconciliation** → **Bank statement** workspace on **BOA**.
- **TC008** required-field messages; no dummy bank account saved.
- Dummy deleted: N/A.

## Opened 2026-11-16 (Cash and bank management pass 1)

- HSUS signed-in session. Flyout **Expand all** for **Cash and bank management** (102 leaf labels).
- Verified `mi` for **Bank groups** and **Bank accounts**.
- No dummy bank group, bank account, or reconciliation created; no payment or reconciliation post.
- Shared browser tab had intermittent navigation away from Cash and bank pages during clicks; list loads were re-established via `mi=` URL where needed.