# Credit and collections — reference (HSUS, 2026-11-16)

Source: **Modules → Credit and collections** flyout (**Expand all**) labels captured on **2026-11-16** while navigating from **Credit limit adjustments** (see [accounts-receivable-reference.md](accounts-receivable-reference.md) § Credit and collections flyout), **FNO.xlsx** sheet **Credit and Collections** (nine case rows; **TC003** absent; **two rows share TC004**), and HSUS page loads at `https://heartstreamworkshop.operations.dynamics.com/?cmp=HSUS`.

Use with `.claude/skills/fno-sitemap-map/SKILL.md`.

Tour rule for this module pass: list pages and cancelled dialogs only. No collection-letter **OK**, no letter **Post**, no write-off **OK**, no customer activity save, no statement print **OK**, no aging report run **OK**, and no NSF post.

**Credit limit adjustments** (`CredManCreditLimitAdjTable`) detail, lines, and the deleted empty journal **HSUS-000001** are owned by [accounts-receivable-reference.md](accounts-receivable-reference.md) (AR sheet **TC009**). This file covers the **Credit and Collections** sheet only; do not confuse sheet **TC009** (Customer aging report) with AR **TC009** (Credit limit adjustments).

## Navigation path template

`Modules → Credit and collections → <group> → <menu item>`

Record leaf navigation as: `Click <menu item> under <section>.`

FNO **Navigate to Credit and Collections** maps to opening the **Credit and collections** module flyout (same labels as AR capture when the module is selected).

FNO **Customers > All Customers** under this sheet maps to **Customers → All customers** (`CustTable`) — same list whether opened from Accounts receivable or Credit and collections.

FNO **Collection Letter** maps to flyout group **Collection letter** (menu labels below).

FNO **Collection and select Aged Balances** maps to **Collections → Aged balances**.

FNO **Inquiries and Reports > Customers > Customer Aging Report** maps to **Inquiries and reports → Customers → Customer aging report**; verified `mi=Output:CustAgingBalance` (pass 2).

## Verified menu item (`mi`) map

| Menu item (HSUS path under Credit and collections) | `mi` | Browser / region title |
| --- | --- | --- |
| All customers | CustTableListPage | All customers (flyout **Customers → All customers**; title **All customers**; pass 1 AR used `CustTable` on some opens) |
| Collections activities | CustCollectionsActivitiesListPage | Collections activities |
| Credit limit adjustments | CredManCreditLimitAdjTable | Credit limit adjustments |
| Customer payment journal | LedgerJournalTable_CustPaym | Customer payment journal |
| Aged balances | CustCollectionsPoolsListPage | Aged balances (`region` **Aged balances:**; action **Write off**, **Hour**/**Task**/**Event** on **Collect**) |
| Collections cases | CustCollectionsCaseListPage | Collections cases |
| Customer aging report | Output:CustAgingBalance | Dialog **Customer aging report** (parameters; flyout **Inquiries and reports → Customers → Customer aging report**; pass 4 re-opened dialog on dedicated tab; **Cancel** only) |

Add rows only when a later HSUS tour opens the page and the URL `mi=` parameter loads (not a “menu item does not exist” error).

### Cross-module leaves cited by FNO.xlsx Credit and Collections

| FNO need | HSUS navigation | `mi` (verified elsewhere) |
| --- | --- | --- |
| TC006 / TC008 free text credit note | Accounts receivable → **Invoices → All free text invoices** | CustFreeInvoice — [accounts-receivable-reference.md](accounts-receivable-reference.md) |
| TC008 customer payment / settle | Accounts receivable → **Payments → Customer payment journal** | LedgerJournalTable_CustPaym — [accounts-receivable-reference.md](accounts-receivable-reference.md) |
| TC004 write-off journal post | General ledger → **Journal entries → General journals** | LedgerJournalTable — [general-ledger-reference.md](general-ledger-reference.md) |

## FNO.xlsx Credit and Collections — TC alignment (HSUS, 2026-11-16 pass 4)

| Case | FNO navigation (workbook) | HSUS navigation (`mi`) | Tour notes (pass 1) |
| --- | --- | --- | --- |
| TC001 | Collection Letter → Create / Post / Review collection letters | **Collection letter → Create collection letters**; **Post collection letters**; **Review and process collection letters** | Pass 4 (tab **5a0467**): **Creation of collection letter** dialog (Invoice/Credit note/Payment/Interest switches; **Cancel**). **Post collection letters** dialog (**Posting date**, Status **Created**; **Cancel**). **Review and process collection letters** not opened this pass. URL stayed `DefaultDashboard` (overlay dialogs). |
| TC002 | All Customers → Collections → Appointment | **Collections → Collections activities** (`CustCollectionsActivitiesListPage`) **Collect → Appointment**; and/or **Customers → All customers** (`CustTableListPage`) | Pass 5 (tab **5a0467**): on **Collections activities**, **Collect** group **Appointment** opened slide-in **Schedule a new appointment** (Type, Purpose, Notes, Start/End; **Create appointment** disabled until required fields). Dismissed **Escape** — no save. |
| TC004 (collections task) | All Customers → Collections → Task | Same as TC002 with activity **Task** | Pass 5: **Collections activities** **Collect → Task** → **Schedule a new task**; **Create task** disabled; **Escape** cancel. |
| TC004 (write-off) | Collections → **Aged balances** → Write off → GL journal | **Collections → Aged balances** (`CustCollectionsPoolsListPage`) | **Unrestricted pass 2026-11-16 (`4f68a6`):** **Collect → Write off** (also on expanded action pane **Manage → Write off**). Slide-in **Write-off**: **Write-off date**, **Reason code** (`WRITEOFF`), **Description**, **Write-off account** (`618170`); buttons **OK**, **Cancel**. **OK** with description `HS-MAP-FNO-20261116 Write-off customer balance` on customer **HSUS-000021** → infolog *The write off process is complete. General journal HSUS-000288 was created in company hsus and is ready to be posted.* GL post path: **General journals** (`LedgerJournalTable`). Do not use probe `CustAgedBalances`. |
| TC005 | All Customers → Collections → Event | Same pattern with **Event** | Pass 5: **Collections activities** **Collect → Event** → **Enter an activity for a completed event**; **Create event** disabled; **Escape** cancel. |
| TC006 | All Customers → Collections cases / dispute; AR free text credit | **Customers → All customers** (`CustTable`); **Collections → Collections cases** (`CustCollectionsCaseListPage`); AR **CustFreeInvoice** for credit note steps | Pass 4: cases list opened; create/resolve not run. |
| TC007 | Periodic Tasks → Customer account statement | **Periodic tasks → Customer account statement** (`Output:CustAccountStatementExt`) | **Unrestricted pass 2026-11-16 (`4f68a6`):** dialog **Customer account statement** — **Date interval**, **From/To date**, criteria switches, **Destination** **Screen**, **OK**/**Cancel**. **OK** → processing dialog **Processing operation - Customer account statement**; report page **Customer account statement** with **Export**/**Reload**; infolog *The remaining reports cannot be displayed on the screen. These reports will be saved as PDF files in the folder.* **OK**/**Cancel** on that message. |
| TC008 | AR invoice + payment; CC Collections → NSF | AR **LedgerJournalTable_CustPaym**; CC customer **Collections** **NSF Payment** | Pass 5: flyout **Customer payment journal** (`LedgerJournalTable_CustPaym`) — header **Lines**, **Enter customer payments**; no **NSF** on batch header. **All customers** (`CustTableListPage`) **ACC-US-001** **More → Collect** shows **Payment journal**, **Collections**, **Settle transactions**; **NSF Payment** command not observed without posted payment / customer Collections page. |
| TC009 | Inquiries and Reports → Customer aging report | **Inquiries and reports → Customers → Customer aging report** (`Output:CustAgingBalance`) | **Unrestricted pass 2026-11-16 (`4f68a6`):** parameter dialog **OK** (defaults: **Transaction date**, **Exclude zero balance accounts** Yes, destination **Screen**) → report page title **Customer aging report**; viewer actions **Export**, **Use Network Printer**, **Reload**; report body **Customer aging** (HSUS accounts grid). |

### Duplicate case id on the workbook sheet

The sheet **Credit and Collections** contains **two rows labeled TC004**: (1) **Process Customer Collections — Create Tasks** and (2) **Process Write-Off AR Bad Debts**. Treat them as **TC004-tasks** and **TC004-writeoff** in traceability; the workbook id alone is ambiguous.

### Sheet gap

There is **no TC003** row on sheet **Credit and Collections** (cases run TC001, TC002, two TC004s, TC005, TC006, TC007, TC008, TC009).

## Full leaf list by group (Credit and collections flyout, 2026-11-16)

Labels from **Credit and collections** after **Expand all** on the module flyout (captured during AR module tour). `mi` blank unless listed in the verified map above.

### Workspaces

Customer credit and collections, Collections coordinator

### Customers

All customers, Customers on hold, Customers past due, Customer unmerge, Customer credit groups

### Collections

Aged balances, Collections cases, Collections activities, Payment predictions per customer, Payment predictions per transaction

### Credit management hold list

All credit holds, Open credit holds, Closed credit holds, Credit holds due for review

### Credit limit adjustments

Credit limit adjustments

### Interest

Set up interest codes, Create interest notes, Review and process interest notes, Interest journal, Interest note report

### Collection letter

Set up collection letter sequence, Create collection letters, Post collection letters, Review and process collection letters, Collection letter journal, Collection letter note report

### Payments

Customer payment journal, Payment journals assigned to me, Payment transfers

### Bill of exchange

Draw bill of exchange journal, Protest bill of exchange journal, Redraw bill of exchange journal, Remittance journal, Settle bill of exchange journal

### Periodic tasks

Age customer balances, Update financials, Customer account statement, Reimbursement

### Credit management

Force credit hold, Calculate balance statistics, Update risk scores, Delete outdated balance statistics records

### Inquiries and reports

Write-off journals, Detailed due date list report

**Customers:** Customer aging report, Customer aging data storage, Customer balance list report, Customer balance list with credit limit report, Customer base data report, Reimbursement report, Customer report, Customer account statement

**Payments:** Customer postdated checks, Payment fee, Bill of exchange journal, Bill of exchange statistics, Bill of exchange journal report, Customer posted payment journal report

**Data maintenance:** Customer account rename data maintenance

**Credit management:** Insurance and guarantees, Customer balance statistics

### Setup

Accounts receivable parameters, Credit and collections parameters, Credit management workflows, Customer reason codes, Customer write-off reason codes, Set up interest codes, Set up collection letter sequence, Customer pools, Collections agents, Customer groups, Customer posting profiles, Aging period definitions

**Finance Insights:** Customer payment predictions

**Credit management setup:** Blocking rules, Rank payment terms, Rank settlement discounts, Credit management reasons, Credit management groups, Account statuses

**Risk:** Scoring groups, Risk classification, Automatic credit limits

**Insurance and guarantees:** Insurance and guarantee types, Coverage types

Collections process setup, Process automations

**Forms:** Form notes, Form setup, Form sorting

**Leaf count:** **93** menu leaves (including nested inquiry/setup leaves; duplicate **Set up interest codes** / **Set up collection letter sequence** labels appear under both **Interest** / **Collection letter** and **Setup**).

## Process map (opened leaves)

| Leaf | `mi` | Commands / fields observed |
| --- | --- | --- |
| Credit limit adjustments | CredManCreditLimitAdjTable | See [accounts-receivable-reference.md](accounts-receivable-reference.md) § Credit limit adjustment lines (AR **TC009**). |
| All customers (list) | CustTableListPage | Pass 5 flyout list **All customers**; see also AR `CustTable` customer detail (**Credit and collections** fast tab) in [accounts-receivable-reference.md](accounts-receivable-reference.md). |
| Collections activities | CustCollectionsActivitiesListPage | **Collect** group: **Appointment**, **Task**, **Event** open inline schedule forms; tour **Escape** only (pass 5). |

| Customer aging report | Output:CustAgingBalance | Dialog (report parameters) | Dialog **Customer aging report**, section **Parameters**. Fields **Aging as of**, **Balance as of**, **Criteria** (e.g. **Transaction date**, **Due date**, **Document date**), **Aging period definition**, **Currency** (**Accounting currency** / **Reporting currency**), **Print aging period description**, **Interval**, **Day/Mth** (**Day** / **Month**), **Printing direction** (**Forward** / **Backward**). Switches: **Details**, **Include amounts in transaction currency**, **Exclude zero balance accounts**, **Negative balance**, **Payment positioning**, **Update collections status**. Sections **Destination** (**Print destination** **Screen**, **Change**), **Records to include**, **Run in the background**. Buttons **OK**, **Cancel**. Tour **Cancel**. |

## Gap-closure pass 2026-11-16 (mapping-gaps, Credit and collections only)

- **Dedicated tab target:** **6d30a6** / **7b583c** / **cc89dc** (`?cmp=HSUS`); lock attempted; **five** concurrent HSUS tabs (GL, AP invoice journal, Budgeting, AR customers, PMA) caused **ShellBlockingDiv** overlays and URL hijacks before CC flyout clicks settled.
- **Pass 4–5 authoritative for `mi` and cancel-only dialogs:** **8** verified map rows — `CustTableListPage`, `CustCollectionsActivitiesListPage`, `CredManCreditLimitAdjTable`, `LedgerJournalTable_CustPaym`, `CustCollectionsPoolsListPage`, `CustCollectionsCaseListPage`, `Output:CustAgingBalance`, plus overlay dialogs (**Create collection letters**, **Post collection letters**, **Customer account statement**) on `DefaultDashboard`.
- **`mi=` direct probes:** CLOSED for mapping — invalid probes listed below; use flyout **Create collection letters**, **Collections → Aged balances**, **Inquiries and reports → Customers → Customer aging report** only (removed from `mapping-gaps.xlsx`).
- **Not reopened this pass (browser blocked):** **Review and process collection letters**; **Aged balances → Write off**; **Collections cases → New** / dispute / resolve; **Collections coordinator** workspace for **NSF Payment**.
- **Tour rule (unchanged):** no letter **OK**/**Post**, no write-off **OK**, no statement or aging **OK**, no NSF post; dummy letters/tasks only if required then delete — **none** created this pass.
- **Dummy created / deleted this pass:** **0** / **0**.

## Gaps still open after gap-closure pass 2026-11-16

| FNO behavior | Why it is still open |
| --- | --- |
| TC001 **Review and process collection letters** | Pass 4 opened **Create** / **Post** (**Cancel** only). Partial tour 2026-11-17 (`4f68a6`) deferred — finish **Collection letter → Review and process collection letters** on a quiet HSUS tab. |
| TC004-writeoff **Write off** dialog | **CLOSED** unrestricted pass 2026-11-16 — dialog fields + **OK** infolog (**HSUS-000288** journal created). |
| TC006 collection case dispute / resolve | **Collections cases** list mapped; create/resolve dialogs not opened. |
| TC007 customer account statement **OK** / print | **CLOSED** unrestricted pass 2026-11-16 — `Output:CustAccountStatementExt` **OK** → processing + report viewer; PDF folder infolog. |
| TC008 **NSF Payment** | Not on payment journal header or **ACC-US-001** **Collect** in pass 5; needs posted payment / customer **Collections** page with **NSF Payment**. |
| TC009 customer aging report **OK** / PDF | **CLOSED** unrestricted pass 2026-11-16 — **OK** → report viewer + **Customer aging** body. |
| Customer **Collections** page `mi` | Per-customer **Collections** workspace from **All customers** not confirmed as distinct `mi`. |
| Workspaces **Customer credit and collections** / **Collections coordinator** | Dashboard tiles exist; workspace `mi` not verified. |

## Opened 2026-11-16 (Credit and collections pass 4 — coordinator + tab 972e0c)

1. **20 min** idle before browser; single HSUS tab **`viewId=972e0c`** locked; flyout-only (**Expand all**).
2. **Coordinator (tab 5a0467):** **Create collection letters** / **Post collection letters** overlays (**Cancel**); **Collections → Aged balances** → `mi=CustCollectionsPoolsListPage`; **Collections cases** → `mi=CustCollectionsCaseListPage`; **Periodic tasks → Customer account statement** dialog (**Cancel**); **Customer aging report** → `mi=Output:CustAgingBalance` (**Cancel**).
3. **Tab 972e0c:** re-verified **Creation of collection letter** dialog (TC001); **Aged balances** leaf click unsettled — within ~30s URL changed to `mi=BankGroup` (**Cash and bank**) without CC navigation. **DEFERRED** (no retry loop).
4. No **OK**, post, write-off, statement print, or dummy data.

**Pass 4 verified `mi` (module map): 6** — prior 4 plus **CustCollectionsPoolsListPage**, **CustCollectionsCaseListPage**. Overlay dialogs (collection letters, account statement) keep URL `DefaultDashboard`.

**Pass 4 verified FNO cases (TC001–TC008, no TC003): 4/8** — **TC001**, **TC006**, **TC007**, **TC004-writeoff** (list only; **Write off** dialog not opened). **TC002**, **TC004-tasks**, **TC005**, **TC008** deferred to pass 5.

## Opened 2026-11-16 (Credit and collections pass 5 — coordinator gap-fill)

1. Locked tab **5a0467** only; flyout **Modules → Credit and collections** (no new worker tabs).
2. New `mi`: **Collections activities** → `CustCollectionsActivitiesListPage`; **All customers** flyout → `CustTableListPage` (title **All customers**).
3. TC002 / TC004-tasks / TC005: **Collect → Appointment / Task / Event** on **Collections activities**; inline forms dismissed **Escape** — no activity save.
4. TC008: flyout **Customer payment journal** (`LedgerJournalTable_CustPaym`); **All customers** customer **Collect** commands observed; **NSF Payment** not visible.
5. Unlock tab **5a0467**; leave open.
6. No dummy save, no post, no **OK** on reports/statements.

## Opened 2026-11-16 (Credit and collections pass 3)

1. Listed browser tabs (two HSUS **DefaultDashboard**); closed extra tab; locked single tab. Waited once after **Project management and accounting** flyout interference (PMA + **Budgeting** tours on same browser).
2. **No global page search.** **Modules → Credit and collections** only; flyout showed **Expand all** with all CC leaves (e.g. **Create collection letters**, **Aged balances**, **All customers**, **Collections cases**, **Customer account statement**, **Customer payment journal**).
3. Leaf click **Create collection letters** (TC001) did not load a dialog before URL changed to `mi=BudgetTransactions` (**Budget register entry**) or `mi=ProjValTableProjCategory` (PMA). No additional `mi` values recorded from URL on this pass.
4. **No** collection letters, tasks, write-offs, or statements created; no dialog **OK** used.

## Opened 2026-11-16 (Credit and collections pass 2)

1. Dedicated locked HSUS tab; closed extra dashboard tabs where possible.
2. **Modules → Credit and collections** flyout **Expand all** (93 leaves) confirmed in accessibility tree when navigation was not interrupted.
3. Direct URL `mi=Output:CustAgingBalance` opened dialog **Customer aging report** (TC009). Parameters recorded; **Cancel** only (no report run).
4. Invalid or contested navigation: `CustAgedBalances`, `CustCollectionLetterCreate`, `CustOpenBalance`; parallel **Budgeting** tour overwrote URL to `BudgetTransaction`, `BudgetTransactions`, and global **Search for a page** (stale **Budget register entries** text) before **Create collection letters** could load.
5. **No** collection letters posted, **no** write-offs, **no** customer activities saved, **no** statement print **OK**, **no** dummy collection data created.

## Opened 2026-11-16 (Credit and collections pass 1)

1. Loaded **FNO.xlsx** sheet **Credit and Collections** (nine rows; duplicate **TC004**; no **TC003**).
2. Reused flyout inventory from AR capture (**Expand all** on **Credit and collections** module).
3. Attempted HSUS tour for collection letters, aged balances, and customer credit workspace; shared browser session repeatedly redirected to unrelated pages (`ProjTable`, `BankGroup`, `BankAccountTable`, invalid `mi` errors). No CC-specific list or dialog fields were recorded beyond the verified map rows above.
4. Cancelled incidental **New project** dialog (**HSUS-000031**) on `ProjTable` with **Cancel** / **Escape**; no project name saved. **No** collection letters, collection tasks, or collection appointments were created in this pass.

## `mi=` probes that did not load (2026-11-16)

Direct URLs returned **The menu item with name … does not exist**, **No object specified on menu item …**, or the tab changed to an unrelated module before the page settled. Close the error dialog with **Close** before the next navigation.

| Probe | Pass | Result |
| --- | --- | --- |
| `CustCollectionLetterCreate` | 1 | No object specified |
| `CustAgedBalances` | 1–2 | Menu item does not exist |
| `CustOpenBalance` | 2 | Did not settle (session reset) |
| `Action:CustCollectionLetterCreate` | 2 | Did not load before tab hijack |
| `CustCollectionWorkspace` | 1 | Unverified |

Re-verify **Aged balances**, **Create collection letters**, **Customer account statement** (periodic task), **Collections cases**, and customer **Collections** activity forms with flyout clicks on a quiet HSUS session. **Customer aging report** loads as `mi=Output:CustAgingBalance` (pass 2); do not guess `CustAgingBalance` as a display menu name.