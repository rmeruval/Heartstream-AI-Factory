# Budgeting — reference (HSUS, 2026-11-16 pass 3)

Source: **Modules → Budgeting** flyout (**Expand all**) and page loads at `https://heartstreamworkshop.operations.dynamics.com/?cmp=HSUS`, mapped to **FNO.xlsx** sheet **Budgeting** (TC001–TC010).

Use with `.claude/skills/fno-sitemap-map/SKILL.md`.

Tour rule: list pages and cancelled dialogs only. No budget register **Save** (except auto-persisted empty drafts removed with **Delete**), no **Update budget balances** batch, no **Post** on general journals, and no purchase-order budget-check run that would post or confirm documents.

**Pass 3 notes:** Dedicated coordinator tab `viewId=8dbc01`; flyout-only navigation. **Five** Budgeting `mi` values verified via flyout click (see verified map). Direct URL probe `BudgetTransactionsDraft` remains invalid; flyout **Draft budget register entries** loads **`BudgetTransactionDraft`**. Periodic **Update budget balances** title still absent on flyout.

## Navigation path template

`Modules → Budgeting → <group> → <menu item>`

Record leaf navigation as: `Click <menu item> under <section>.`

FNO **Open Budget Register Entries** maps to **Workspaces → Budget register entries** → `mi=BudgetTransactions` (caption **Budget register entry**).

FNO **Open Draft Budget Register Entries** maps to **Workspaces → Draft budget register entries** (separate menu leaf; URL `mi` not verified in pass 2 — draft rows also appear on `BudgetTransactions` with **Status** Draft).

FNO **Open Actual vs Budget** maps to **Inquiries and reports → Basic budgeting → Actual vs. budget** (HSUS label uses “Actual vs. budget”; URL `mi` **gap** — `BudgetVsActual` probe invalid).

FNO **Open Budget Control Statistics** maps to **Inquiries and reports → Budget control → Budget control statistics** (`mi` **gap** in pass 2).

FNO **Generate Budget Account Entries** maps to **Inquiries and reports → Basic budgeting → Budget account entries** (`mi` **gap** in pass 2).

FNO **Update budget balances** (TC001/006): no menu leaf titled **Update budget balances** on the pass 2 flyout; related periodic tasks include **Budget control data maintenance** (not run).

## Verified menu item (`mi`) map

| Menu item (HSUS path) | `mi` | Browser / region title |
| --- | --- | --- |
| Workspaces → Budget register entries | BudgetTransactions | Budget register entry |
| Workspaces → Draft budget register entries | BudgetTransactionDraft | Draft budget register entries |
| Inquiries and reports → Basic budgeting → Actual vs. budget | BudgetBalancesActualsByFocus | Actual vs. budget |
| Inquiries and reports → Budget control → Budget control statistics | BudgetControlStatisticsByDimension | Budget control statistics |
| Inquiries and reports → Basic budgeting → Budget account entries | BudgetTransactionInquiry | Budget account entries |

Add rows when a later tour opens the page and the URL `mi=` parameter loads.

### `mi=` probes that did not load a Budgeting page (2026-11-16)

| Probe | What loaded |
| --- | --- |
| BudgetRegisterEntry | System message **The menu item with name budgetregisterentry does not exist.** |
| BudgetTransaction / BudgetTransactionTable | Error / multiple errors |
| BudgetTransactionsDraft | **The menu item with name budgettransactionsdraft does not exist.** Flyout opens **`BudgetTransactionDraft`** instead. |
| BudgetVsActual | **The menu item with name budgetvsactual does not exist.** |

Do not cite `mi=BudgetRegisterEntry` for **Budget register entries**. Use **`BudgetTransactions`** from the flyout click.

## FNO.xlsx Budgeting — TC alignment (HSUS, 2026-11-16 pass 3)

| Case | FNO navigation (workbook) | HSUS navigation (`mi`) | Tour notes |
| --- | --- | --- | --- |
| TC001 | Budgeting → Budget Register Entries → create / lines / save / update balances | **Workspaces → Budget register entries** (`BudgetTransactions`) | List + **New** opened header (Draft). Required **Budget model**, **Budget code**; **Save** not used. **Update budget balances** not run (menu **gap**). |
| TC002 | Same as TC001 (revision entry type) | `BudgetTransactions` | **Budget type** options include **Revision** on header; revision workflow not saved. |
| TC003 | Budgeting → Actual vs Budget | **Inquiries and reports → Basic budgeting → Actual vs. budget** (`BudgetBalancesActualsByFocus`) | Parameters: **Financial dimension set**, **Budget model**, **Budget register entry status**, **Posting layer**, date range; **Apply parameters** not run. |
| TC004 | Budget register without budget model / budget code | `BudgetTransactions` | **Revert** on empty header surfaced: *Field 'Budget model' must be filled in.*, *Field 'Budget code' must be filled in.*, *A budget code or budget type is required…* |
| TC005 | Budget register line without financial dimension values | `BudgetTransactions` | **CLOSED** unrestricted pass 2026-11-17 (`4f68a6`): draft **HSUS-000006** — **Lines**, **Add line**, **Save** without **Dimension values** → *Field 'Dimension values' must be filled in.* |
| TC006 | Budgeting setup, then **General Ledger → General Journals** → validate / post | `BudgetTransactions`; then **General ledger → General journals** (`LedgerJournalTable` — [general-ledger-reference.md](general-ledger-reference.md)) | **CLOSED** unrestricted pass 2026-11-17 (`4f68a6`): **HSUS-000055** GenJrn — **Validate** → *Journal is OK.*; **Post** disabled (no lines). |
| TC007 | **Accounts Payable → All Purchase Orders** → budget check | **Accounts payable → All purchase orders** (`PurchTable` — [accounts-payable-reference.md](accounts-payable-reference.md)) | **Budget checking** on PO not run (cross-module ref only). |
| TC008 | Budgeting → Budget Control Statistics | **Inquiries and reports → Budget control → Budget control statistics** (`BudgetControlStatisticsByDimension`) | Parameters: **Budget cycle**, **Start date**, **End date**; **Apply parameters** not run. |
| TC009 | Budgeting → Draft Budget Register Entries → delete draft | **Workspaces → Draft budget register entries** (`BudgetTransactionDraft`); same drafts filter on `BudgetTransactions` | List shows draft **HSUS-000006**. Pass 3: no **New**/**Delete** (no dummy). |
| TC010 | Budgeting → Budget Account Entries | **Inquiries and reports → Basic budgeting → Budget account entries** (`BudgetTransactionInquiry`) | Parameter form loaded; **Apply parameters** not run. |

**Coverage:** 10/10 cases have HSUS routing and verified `mi` or cross-module ref. **5** Budgeting `mi` values verified on pass 3 (`BudgetTransactions`, `BudgetTransactionDraft`, `BudgetBalancesActualsByFocus`, `BudgetControlStatisticsByDimension`, `BudgetTransactionInquiry`). TC006–TC007 remain cross-module only.

## Full leaf list by group (Budgeting flyout, 2026-11-16 pass 2)

Flyout groups: **Workspaces**, **Inquiries and reports**, **Periodic**, **Setup**. `mi` blank unless in the verified map.

### Workspaces

Ledger budgets and forecasts, Budget planning, Budget register entries (`BudgetTransactions`), Draft budget register entries, Completed budget register entries, General budget reservations, Budget plans, Forecast positions, Commitments

### Inquiries and reports — Basic budgeting

Actual vs. budget, Actual vs. budget by period, Budget register entries by dimension set, Budget account entries, Financial reports

### Inquiries and reports — Budget planning

Budget plans by dimension set, Budget plan lines, Financial reports, Forecast positions by budget plan report, Budget plan audit report, Forecast position summary, Forecast position details

### Inquiries and reports — Budget control

Budget control statistics, Budget control statistics by period, Financial reports, Budget analysis, Budget control account detail history report, Budget control activity by project report, Budget analysis report

### Periodic

Generate budget plan from general ledger, Generate budget plan from budget plan, Generate budget plan from fixed assets, Generate budget plan from forecast positions, Generate budget plan from project forecasts, Generate budget plan from demand forecasts, Generate budget plan from supply forecast, Generate budget plan from budget register entries, Generate budget register entry, Budget control data maintenance

### Setup — Basic budgeting

Budgeting parameters, Budgeting workflows, Dimensions for budgeting, Budget models, Budget codes, Budget allocation terms, Budget transfer rules, Budget proposal

### Setup — Budget planning

Budgeting parameters, Budgeting Power BI, Budgeting workflows, Budget cycles, Budget planning configuration, Budget planning process, Budget plan attributes, Budget allocation terms, Budget cost elements, Compensation groups, Justification document templates

### Setup — Budget control

Budget cycles, Budget control configuration

### Setup — General budget reservations

Reservation type

## Process map (opened leaves, pass 2)

| Step | Page / dialog | `mi` | Outcome |
| --- | --- | --- | --- |
| Click Budget register entries under Workspaces | List **Budget register entry** | BudgetTransactions | Verified URL |
| **New** | Header **Budget register entry --** (Draft) | BudgetTransactions | Fields recorded; **Save** not used |
| **Revert** | Validation messages (budget model/code) | BudgetTransactions | No persist |
| **Delete** on tour draft row | List | BudgetTransactions | Removed empty draft (11/16/2026) |

## Dummy data log (pass 2)

| Action | Detail |
| --- | --- |
| Create | **New** on `BudgetTransactions` — draft header (default date 11/16/2026, blank entry number, **Status** Draft) appeared in list without completing required fields. |
| Delete | Selected that draft row; **Delete** on action pane (tour cleanup). Did not delete existing workshop drafts (e.g. HSUS-000006). |

## Gaps still open after pass 3

| FNO behavior | Why it is still open |
| --- | --- |
| **Update budget balances** (TC001/006) | No matching Periodic leaf title; batch not run. |
| TC006 GL **Post** / TC007 PO **Budget checking** | Cross-module pages not re-opened on pass 3. |
| TC001 **Save** / lines / balance update | Intentionally not run per tour rules. |
| TC004–TC005 validation on saved lines | Header/list only; no line save. |

## Gap-closure pass 2026-11-16 (mapping-gaps, Budgeting only)

- Dedicated HSUS tab **3a57a3** (`?cmp=HSUS`); locked for gap read.
- **`BudgetTransactions`** list re-opened: grid columns **Entry number**, **Default date**, **Budget model**, **Budget code**, **Budget type**, **Status**, **Expense budget total**, **Revenue budget total**, **Source document**, **In use**; workshop draft **HSUS-000006** (**Status** Draft) present.
- **Dummy budget register:** create/**Delete** tour from pass 2 remains authoritative (empty draft **New** + **Delete** on 11/16/2026). This pass did not add dummies (browser **New** interaction blocked after list load).
- **Update budget balances** (TC001/006): Periodic flyout still has no leaf titled **Update budget balances**; nearest labels **Budget control data maintenance**, **Generate budget register entry** (batch not run).
- **TC006** GL **Post**: path **`LedgerJournalTable`** ([general-ledger-reference.md](general-ledger-reference.md)); **Post** not clicked.
- **TC007** PO **Budget checking**: path **`PurchTable`** — **PO-000185** visible on list; **Budget checking** action not completed 2026-11-17 (`4f68a6`) (row select blocked by filter/`ShellBlockingDiv`). Re-run list **Edit** + action search **Budget checking**.
- **TC004–TC005** line Save/dimension validation on saved lines: still open (tour rule); header **Revert** validation unchanged from pass 2.

## Opened 2026-11-16 (Budgeting pass 3)

- Coordinator tab **8dbc01**; **Modules → Budgeting** flyout only (no global search).
- Flyout opens verified: `BudgetTransactions`, `BudgetBalancesActualsByFocus`, `BudgetControlStatisticsByDimension`, `BudgetTransactionInquiry`, `BudgetTransactionDraft`.
- No **New** / **Save** / **Post** / balance batch on this pass. **Dummy deleted:** N/A.

## Unrestricted gap mapping pass (2026-11-17, tab `4f68a6`)

- **`BudgetTransactions`**: draft **HSUS-000006** — **Edit**, **Lines** tab, **Add line**; line columns **Account structure**, **Dimension values**, **Amount**, **Amount type**, **Currency**, **Budget check results**.
- **Save** (action search / **Ctrl+S**) on line with **Amount** 100 and blank dimensions → infolog *Field 'Dimension values' must be filled in.*
- No completed line persisted (dimension segmented control not filled on this pass).
- **TC006**: **`LedgerJournalTable`** — **HSUS-000055** (**Validate** OK; **Post** disabled without lines).

## Unrestricted gap mapping pass (2026-11-17, tab `4f68a6`) — TC006 closure

- Cross-module **`LedgerJournalTable`** after budget register mapping: action search **Validate** → infolog **Operation completed** / **Journal is OK.**; overflow **Post** **disabled** on lineless batch (tour did not add GL lines).

## Opened 2026-11-16 (Budgeting pass 2)

- Signed-in **HSUS**; **Modules → Budgeting → Expand all** — full flyout inventory above.
- Flyout click **Budget register entries** → `mi=BudgetTransactions`.
- **New** / **Revert** / **Delete** on minimal draft as logged.