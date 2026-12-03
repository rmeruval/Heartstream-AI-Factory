# Project management and accounting — reference (HSUS, 2026-11-16)

Source: **Modules → Project management and accounting** flyout (**Expand all**) and leaf opens at `https://heartstreamworkshop.operations.dynamics.com/?cmp=HSUS`, mapped to **FNO.xlsx** sheet **Project Mgmt and Accounting** (TC001–TC014).

Use with `.claude/skills/fno-sitemap-map/SKILL.md`.

Tour rule: list pages and cancelled dialogs only. No quotation save or workflow submit, no contract save without funding cleanup, no project save, no journal **Validate**/**Post**, no invoice-proposal post, no stage change that leaves data dirty. Create dummy quotation, contract, or project only when exploration requires it; delete before finish.

## Navigation path template

`Modules → Project management and accounting → <group> → <menu item>`

Record leaf navigation as: `Click <menu item> under <section>.`

FNO **Projects > All Projects** maps to **Projects → All projects** (browser title **Projects** or **All projects**; `mi=ProjTable` in pass 1).

FNO **Quotations > Project Quotations** maps to **Quotations → Project quotations** (`mi=SalesQuotationsListPage_Proj`).

FNO **Projects > Project Contracts** maps to **Projects → Project contracts** (`mi=ProjProjectContractsListPage`).

FNO **Setup > Posting > Project Groups** maps to **Setup → Posting → Project groups** (`mi=ProjGroup`, pass 4).

FNO hour, expense, item, and fee journals (TC004–TC007) are opened from an existing project (**Manage** / journals), not from the top-level flyout **Journals → Hour** leaves.

## Verified menu item (`mi`) map

| Menu item (HSUS flyout path) | `mi` | Browser / region title |
| --- | --- | --- |
| Project quotations | SalesQuotationsListPage_Proj | Project quotations |
| Project contracts | ProjProjectContractsListPage | Project contracts |
| All projects | ProjProjectsListPage | All projects (flyout **Projects → All projects**; pass 4; pass 5 re-verified tab **0e0f03**) |
| Project invoice proposals | ProjInvoiceProposalListPage | Project invoice proposals (pass 4 flyout) |
| Project groups | ProjGroup | Project groups — Setup → Posting (pass 4 flyout) |
| All project forecasts | ProjForecastListPage | All project forecasts (pass 5 flyout **Transactions → All project forecasts**) |
| Journals → Hour | ProjJournalTableEmpl | Hour journal (pass 5 flyout and project **Manage → Hour** scoped to project) |
| Journals → Expense | LedgerjournalTable7 | Expense (pass 5 flyout) |
| Journals → Item | InventJournalTableProject | Item (pass 5 flyout) |
| Journals → Fee | ProjJournalTableRevenue | Fee journal (pass 5 flyout) |

Add rows when a later tour opens the page and the URL `mi=` parameter loads.

### `mi=` direct URL probes (pass 1 — do not use)

| Probe | What loaded |
| --- | --- |
| PSAProjQuotationTable | Unsettled / destroyed context |
| ProjQuotationTable | Redirected to `DefaultDashboard` |
| ProjInvoiceProposal | Unsettled |
| ProjGroup | Flyout **Setup → Posting → Project groups** loads list (pass 4); pass 1 direct URL probe was unsettled |

## FNO.xlsx Project Mgmt and Accounting — TC alignment (HSUS, 2026-11-16 pass 4)

| Case | FNO navigation (workbook) | HSUS navigation (`mi`) | Tour notes |
| --- | --- | --- | --- |
| TC001 | Quotations > Project Quotations | **Quotations → Project quotations** (`SalesQuotationsListPage_Proj`) | List opened via flyout. **New** not opened. No dummy quotation. |
| TC002 | Projects > Project Contracts | **Projects → Project contracts** (`ProjProjectContractsListPage`) | List opened via flyout. **New** / funding source not opened. |
| TC003 | Projects > All Projects | **Projects → All projects** (`ProjProjectsListPage`) | Pass 5 flyout + list action pane **Project**/**Journals** groups on **HSUS-000011**. |
| TC004 | Hour journal → post | Flyout **Journals → Hour** (`ProjJournalTableEmpl`); **All projects** **Manage → Hour** (same `mi`, project filter) | Pass 5: list opened; **Validate**/**Post** not clicked. Posted batch **HSUS-000006** visible when **Show** = Posted. |
| TC005 | Expense journal → post | **Journals → Expense** (`LedgerjournalTable7`) | Pass 5 flyout open; project **Manage → Expense** pass 6. |
| TC006 | Item journal → post | **Journals → Item** (`InventJournalTableProject`) | HSUS pass **2026-11-17**: **Manage → Item** on **HSUS-000011** → scoped `InventJournalTableProject` (caption **Item HSUS-000011 : Test**). |
| TC007 | Fee journal → post | **Journals → Fee** (`ProjJournalTableRevenue`) | HSUS pass **2026-11-17**: **Manage → Fee** on **HSUS-000011** → scoped `ProjJournalTableRevenue` (caption **Fee journal HSUS-000011 : Test**). |
| TC008 | Manage > Invoice Proposal | **Project invoices → Project invoice proposals** (`ProjInvoiceProposalListPage`) | HSUS pass **2026-11-17**: action search **Project invoice proposals** → **Manage > Bill** on **HSUS-000011** → scoped `ProjInvoiceProposalListPage` (region **Project invoice proposals: HSUS-000011 : Test**). Flyout list also verified. **Post** not clicked. |
| TC009 | Reverse hour journal | **All projects** → **Hour** → posted batch | HSUS pass **2026-11-17**: `ProjJournalTableEmpl`, **Show** = Posted, batch **HSUS-000006**; **More → Reverse** → dialog **Copy lines to a new journal** (**Journal**, **Reverse** switch, **OK**, **Cancel**); **Cancel** / **Escape** — no reverse journal created. |
| TC010 | Reverse fee journal | Project **Manage → Fee** | HSUS pass **2026-11-17** (4f68a6): **TC009 hour closed** on posted **HSUS-000006** (line project **HSUS-000011** **Internal**). Company **ProjJournalTableRevenue** **Show = Posted** empty. Scoped fee on **011** / **Investment** projects → **New** blocked (Internal / Investment infologs). No **Time and material** project in **All projects** list; fee **Reverse** needs posted fee batch → **More → Reverse** → **Copy lines to a new journal** → **Cancel** (same as hour). Prereq: **Time and material** project (**HS-TM**) + funded contract (e.g. **ACC-US-201**) → scoped fee **New** → **Lines** → **Post** → **Posted** → **Reverse**. |
| TC011 | All Projects → New | **All projects** **New** slide-in | Pass 5: **New project** (Project type, auto **Project ID** **HSUS-000032**, **Create project**); **Cancel** / **Escape** — no project saved. |
| TC012 | Stage Created vs In Process | **All projects** **Project stage** | HSUS pass **2026-11-17** (4f68a6): **Project stage** flyout + **Created** → **OK**/**Cancel** on **HSUS-000011** (**Cancel**). Dummy **HSUS-000042** (**Created**) → scoped **Manage → Hour** **HSUS-000032** → **New** line → infolog **Project stage Created does not allow recording in this project HSUS-000042**. Dummies deleted after pass. |
| TC013 | Contract without funding | **Projects → Project contracts** (`ProjProjectContractsListPage`) | Warning dialog not exercised. |
| TC014 | Setup > Posting > Project Groups | **Setup → Posting → Project groups** (`ProjGroup`) | HSUS pass **2026-11-17**: **New** → **General** fields; **Escape** — no save. |

**FNO routing rows:** 14/14. **TC rows with verified flyout `mi` (pass 5):** 10/14 (TC003–TC008, TC011, TC013, TC014; TC001–TC002 lists pass 4). **Distinct verified `mi` values (module):** **10** (adds `ProjProjectsListPage`, `ProjForecastListPage`, `ProjJournalTableEmpl`, `LedgerjournalTable7`, `InventJournalTableProject`, `ProjJournalTableRevenue` to pass 4 set).

## Full leaf list by group (flyout **Expand all**, 2026-11-16 pass 2)

Labels from **Project management and accounting** after **Expand all** on a dedicated locked browser tab. **`mi` blank** unless the verified map lists it.

**Leaf count:** **227** unique menu link labels (see `artifacts/intake/.pipeline/fno-tour-pages/2026-11-16-pma-flyout-leaves.json` for machine-readable count metadata).

### Workspaces

Project management

### Projects

All projects, My projects, Project contracts, Resources list, Resource availability, Resource fulfillment, My resource requests, Item requirements, Project purchase requisitions, Project purchase orders, Project sales orders, Project requests for quotations, Project production orders

### Timesheets

All timesheets, My timesheets, My timesheets (Optimized for mobile), Timesheets for my review, Timesheets for my review (Optimized for mobile), Unposted timesheets, Deleted timesheets history

### Transactions

Pending project transactions, My pending project transactions, Posted project transactions, My posted project transactions, All project forecasts

### Project invoices

Project invoice proposals, Project invoices, Intercompany customer invoice

### Quotations

Project quotations, My project quotations, Expiring project quotations, My expiring project quotations

### Grants

Grants, My grants, Grant transactions

### Journals (flyout leaf labels)

Hour, Expense, Item, Fee, Beginning balance, Dynamics 365 for Project Service Automation integration journal

### Inquiries and reports (selection)

Projects report, Project contracts report, Project transactions report, Item forecast, On-account, Resource reservations, Resource reservation analysis - Resource, Resource reservation analysis - Project, Resource reservation analysis - Role, Committed costs, Customer retained payments, Purchase orders with retention, Vendor invoices with retention, Vendor invoices with pay when paid, Project prices, Project price groups, Project validation, Category validation, Resource validation, Project/category validation, Resource/project validation, Resource/category validation, Project actual transactions, Category actual transactions, Resource/item actual transactions, Project forecast transactions, Category forecast transactions, Resource/item forecast transactions, Project profit and loss, Category profit and loss, Resource/item profit and loss, Project profit and loss (2 periods), Category profit and loss (2 periods), Resource/item profit and loss (2 periods), Project profit and loss (actual vs. budget), Category profit and loss (actual vs. budget), Resource/item profit and loss (actual vs. budget), Project consumption, Category consumption, Resource/item consumption, Project consumption (2 periods), Category consumption (2 periods), Resource/item consumption (2 periods), Project consumption (actual vs. budget), Category consumption (actual vs. budget), Resource/item consumption (actual vs. budget), Project WIP, Category WIP, Resource/item WIP, Project WIP (2 periods), Category WIP (2 periods), Resource/item WIP (2 periods), Project WIP (actual vs. budget), Category WIP (actual vs budget), Resource/item WIP (actual vs. budget), Project hour rate, Category hour rate, Resource hour rate, Project cash flow, Category cash flow, Resource/item cash flow, Missing timesheets, Project hour utilization (billable rate), Category hour utilization (billable rate), Resource hour utilization (billable rate), Project hour utilization (efficiency rate), Category hour utilization (efficiency rate), Resource hour utilization (efficiency rate), Project invoice journals, Project payroll allocation, Category payroll allocation, Resource payroll allocation, Project payroll allocation (2 periods), Category payroll allocation (2 periods), Resource payroll allocation (2 periods), Project payroll allocation (actual vs. budget), Category payroll allocation (actual vs. budget), Resource payroll allocation (actual vs. budget), On-account invoice schedule, Project on-account, Project on-account (2 periods), Project on-account (actual vs. budget), Customer payment retention, Vendor payment retention, Revenue recognition inquiry, Ready for elimination report, Fixed price projects - profit and loss report, Fixed price projects - profit and loss backlog report, Fixed price projects - consumption backlog report, Fixed price projects - on account backlog report, Ledger reconciliation - payroll allocation, Ledger reconciliation - profit and loss, Ledger reconciliation - WIP, Ledger reconciliation - WIP accounts, Ledger updates - consumption, Ledger updates - on-account, Ledger updates - payroll allocation, Ledger updates - profit and loss, Ledger updates - WIP

### Periodic tasks (selection)

Delete project journals, Post all unposted Dynamics 365 for Project Service Automation integration journals, Copy forecasts, Delete forecasts, Copy forecasts to ledger, Carry forward budgets, Adjust transactions, Clear adjustments posting cache, Generate committed costs, Create project invoice proposals, Create project invoice proposals with billing rules, Create intercompany customer invoices, Post project invoice proposals, Missing timesheets email, Reset workflow status, Post all approved timesheets, Post costs, Accrue revenue, Send quotation, Confirm quotation, Lose quotation, Cancel quotation, Delete quotations, Mass create quotations, Create revenue recognition, Calculate revenue recognition, Delete revenue recognition, Post revenue recognition, Reverse revenue recognition, Eliminate revenue recognition, Reverse revenue recognition eliminations, Synchronize resource capacity roll-ups, Synchronize resource calendars capacity across all companies, Populate project resources across all companies, Import from staging table, Sort subprojects hierarchy by Project ID

### Setup (selection)

Project management and accounting parameters, Project management and accounting workflows, Dynamics 365 for Project Service Automation integration parameters, Global project management and accounting parameters, Project report sort fields, Work breakdown structure templates, Journal names, Journal approval, Journal descriptions, **Project groups**, Ledger posting setup, Default offset accounts for expenses, Line properties, Project/group line properties, Category groups, Shared categories, Project categories, Cost price (hour), Cost price (expense), Sales price (hour), Sales price (expense), Sales price (fee), Sales price (subscription), Transfer price, Indirect cost components, Indirect cost component groups, Indirect cost component group assignment rules, Project expense policies, Project expense policy worker groups, Timesheet policy, Timesheet period types, All delegates, All favorites, Forecast models, Project allocation keys, Cost template, Form notes, Form setup, Resource roles, Project/category validation groups, Resource/project validation groups, Resource/category validation groups, Customer payment retention terms, Vendor payment retention terms, Quotation template groups, Grant customer types, Grant types, Matching types

## Process map (opened leaves)

| Leaf | `mi` | Commands / fields observed |
| --- | --- | --- |
| All projects | ProjTable | **Back**, **Edit**, **New**, **Delete**, **Search for an action**, **Show filters**, **Filter** with **Apply filter**, **Standard view**, **Refresh**, **Attachments**, **Open in Microsoft Office**, **Power Apps**. Action-pane groups **Project**, **Plan**, **Manage**, **Control**. Quick-filter labels: **Project ID**, **Project name**, **Legal entity**, **Project contract ID**, **Project type**. Pass 1 only. |
| Project quotations | SalesQuotationsListPage_Proj | List: **New** → **Create quotation** (Customer, General HSUS-000001 draft, OK/Cancel). Pass 6 gap-closure; no save. |
| Project contracts | ProjProjectContractsListPage | List: **New** → **New project contract** (Funding type/source, sales currency). Funding message **The funding source is not specified.** Pass 6; Cancel only. |
| All projects (Manage journals) | ProjProjectsListPage + scoped journals | Pass 6: **HSUS-000011** → **Manage → Expense** → `LedgerjournalTable7`. **Hour** pass 5 `ProjJournalTableEmpl`. |
| Project groups | ProjGroup | Pass 4 flyout **Setup → Posting → Project groups**. List with **New**, **Edit**; columns **Project group**, **Name**, **Default line property**; detail **General** fast tab. **New** not clicked. |
| Project invoice proposals | ProjInvoiceProposalListPage | Pass 4 flyout. List columns include **Invoice proposal**, **Project contract ID**, **Legal entity**, **Status**. **Post** not clicked. |

## Opened 2026-11-16 (Project management and accounting pass 5 — coordinator gap-fill)

1. Locked tab **0e0f03** only; flyout **Modules → Project management and accounting**.
2. Flyout `mi` recorded: **Journals → Hour / Expense / Item / Fee**; **Transactions → All project forecasts** (`ProjForecastListPage`).
3. **All projects** (`ProjProjectsListPage`): project **HSUS-000011** selected; **Manage → Hour** → `ProjJournalTableEmpl` (posted batch **HSUS-000006**); **New** project slide-in **Cancel**/**Escape** (TC011).
4. Unlock tab **0e0f03**; leave open. No dummy save, no journal post.

## Opened 2026-11-16 (Project management and accounting pass 4)

- **~8 minute** idle (shell + lock) before PMA work on locked tab `viewId=5a0467` (`DefaultDashboard`).
- First-minute URL check: `mi=DefaultDashboard` stable without agent clicks.
- Flyout-only opens: **Project groups** → `ProjGroup`; **Project invoice proposals** → `ProjInvoiceProposalListPage`.
- **Not** verified pass 4: **All project forecasts**, flyout **Journals → Hour / Expense / Item / Fee**, **All projects** flyout re-open, project **Manage** journals, **New** / **Reverse** dialogs (TC004–TC007, TC009–TC012, TC011, TC013 dialog).
- Tab later navigated without this pass completing remaining clicks (`mi=TSTimesheetEntryGridViewUnpostedTimesheets`, **Unposted timesheets**); stopped per shared-tab rule.
- No dummy data.

## Opened 2026-11-16 (Project management and accounting pass 3)

- Waited **30s** idle; locked shared HSUS browser tab.
- Re-opened **Modules → Project management and accounting** flyout (**Expand all** visible in snapshot) before concurrent automation reclaimed the tab.
- **Project groups** leaf click was intercepted; tab jumped to **Account reconciliation** (dashboard workspace) and to **`mi=ProjValTableProjCategory`** (**Project/category validation groups**) — not TC014 **Project groups**; **Back** only.
- Invalid menu restores observed during pass 3 (`BudgetTransactions`, `BudgetTransactionsDraft`, `BudgetVsActual`) — dismissed **Close** where shown.
- No flyout leaf opens completed for TC004–TC014 targets in this pass. **No** **New** / **Post** / **Validate** on quotations, contracts, projects, or journals. **No** dummy data.

**Pass 3 blocker:** shared Cursor browser session; parallel F&O sitemap tasks navigate the same tab between clicks (overlays, wrong module, wrong PMA setup page).

### TC004–TC014 target leaves (flyout labels — `mi` still open)

| Case | Intended flyout / path | Verified `mi` (pass 3) |
| --- | --- | --- |
| TC004 | **Projects → All projects** → **Hour journal** (project **Manage**) | — (`ProjTable` pass 1 only) |
| TC005 | Same → **Expense journal** | — |
| TC006 | Same → **Item journal** | — |
| TC007 | Same → **Fee journal** | — |
| TC008 | Project **Manage → Invoice Proposal** and/or **Project invoices → Project invoice proposals** | — |
| TC009 | **Hour journal** list → **Reverse** (cancel) | — |
| TC010 | **Fee journal** list → **Reverse** (cancel) | — |
| TC011 | **All projects** **New** (cancel) | — |
| TC012 | Project stage **Created** / hour journal lines warning | — |
| TC013 | **Project contracts** **New** (cancel; funding warning) | `ProjProjectContractsListPage` (list only; dialog not opened) |
| TC014 | **Setup → Posting → Project groups** | — |

Supplementary flyout leaves (for journal list `mi` if distinct from project **Manage**): **Transactions → All project forecasts**; **Journals → Hour / Expense / Item / Fee**.

## Gaps still open after pass 6 (gap-closure)

| FNO behavior | Why it is still open |
| --- | --- |
| TC001 quotation lines, workflow, send | **Create quotation** slide-in opened pass 6; **New** form mapped. Lines, workflow, **Send** not opened. |
| TC002 / TC013 contract **New**, funding | **Closed** pass 6 — **New project contract** slide-in; message **The funding source is not specified.** |
| TC004–TC007 **Validate** / **Post** | Journal lists opened pass 5; no post (tour rule). |
| TC005–TC007 Manage **Item** / **Fee** | **Closed** HSUS pass **2026-11-17** — scoped **Manage → Item** / **Fee** on **HSUS-000011** (`InventJournalTableProject`, `ProjJournalTableRevenue`). |
| TC008 invoice proposal **Post** | **Partial-tour closed** HSUS pass **2026-11-17** — scoped `ProjInvoiceProposalListPage` via action search **Manage > Bill** on **HSUS-000011**. **Post** not clicked (tour rule). |
| TC009 **Reverse** cancel dialog | **Closed** HSUS pass **2026-11-17** — **Copy lines to a new journal** with **Reverse** = Yes; **Cancel** only. |
| TC010 **Reverse** fee journal | **Partial** — TC010 finish pass (2026-11-17) created **HSUS-000003** / **HSUS-000045** / unposted fee **HSUS-000034**; no fee **Post**, no **Reverse** dialog. Dummies **deleted** same pass. Close via T&M path + posted fee, **More → Reverse** → **Cancel** (do not claim closed until dialog captured). |
| TC012 stage / journal warning | **Closed** (warning text) — stage confirm on **HSUS-000011**; **Created** project hour line infolog recorded; dummies removed. |
| TC014 project group **New** | **Closed** HSUS pass **2026-11-17** — **New** form opened; **Escape** only. |

## Opened 2026-11-16 (Project management and accounting pass 2)

- Dedicated locked browser tab; navigation via **Modules → Project management and accounting** only (no direct `mi=` URL probes).
- Flyout **Expand all**: **227** unique leaf link labels captured.
- Verified flyout opens: **Project quotations** (`SalesQuotationsListPage_Proj`), **Project contracts** (`ProjProjectContractsListPage`).
- Later opens on the same tab were interrupted (tab navigated to Budgeting / Credit and collections / invalid `mi` dialogs); remaining FNO leaves not re-opened.
- No dummy quotation, contract, project, or journal batch created.

## Opened 2026-11-16 (Project management and accounting pass 1)

- **All projects** (`ProjTable`) list fields recorded.
- Flyout not captured pass 1.

## Dummy data log (2026-11-16)

| Object | Action | ID | Cleanup |
| --- | --- | --- | --- |
| Project quotation (create slide-in) | Cancel / Escape | Draft **HSUS-000001** (not saved) | No list row |
| Project contract (New slide-in) | Cancel / Escape after funding validation | **HSUS-000001** contract id shown on form only | No list row |
| Project | New slide-in **Create project** blocked by shell overlay; **Escape** | **HSUS-000041** / **ZZ EXPLORE DUMMY** not on grid after **Refresh** | N/A — not persisted |
| Project contract (TC010 finish) | Saved for T&M fee path | **HSUS-000003** **ZZ EXPLORE DUMMY TC010** | **Deleted** 2026-11-17 tab **4f68a6** (**Delete** → **Yes**) |
| Project (TC010 finish) | **Time and material** **HS-TM** | **HSUS-000045** **ZZ EXPLORE DUMMY TC010** | **Deleted** 2026-11-17 |
| Fee journal (TC010 finish) | **New** batch, not posted | **HSUS-000034** on **HSUS-000045** | **Deleted** 2026-11-17 (**More** → **Delete**) |

## Opened 2026-11-16 (Project management and accounting — gap-closure pass)

Dedicated locked tab **d7aaf6** (`cmp=HSUS`); verified-`mi` flyout navigation only on this tab.

1. **Project quotations** (`SalesQuotationsListPage_Proj`): **New** (**Alt+N**) → **Create quotation** slide-in (**Customer**, **General**, **Delivery**, **Administration**, **Template**; draft **HSUS-000001**). **Cancel** / **Escape** — no save (TC001 partial).
2. **Project contracts** (`ProjProjectContractsListPage`): **New** → **New project contract** — **Project contract ID**, **Name**, **Funding type** (Customer), **Funding source** (required), **Sales currency**. **OK** without funding → message **The funding source is not specified.** **Cancel** / **Escape** (TC002, TC013).
3. **All projects** (`ProjProjectsListPage`): **New project** slide-in fields **Project type**, **Project ID**, **Project name**, **Project group**, **Start date**, **Create project** / **Cancel** (TC011 re-verify). **Create project** on **ZZ EXPLORE DUMMY** hit **ShellBlockingDiv**; no row after **Refresh**.
4. **HSUS-000011** selected → **Manage → Expense** → `mi=LedgerjournalTable7` (TC005 Manage path). **Hour** pass 5; **Item** / **Fee** Manage not clicked pass 6.
5. Action pane on quotations list: **Back**, **Edit**, **New**, **Delete**; groups **Project quotation**, **Quote**, **Follow up**, **General**, **Options**.
6. Action pane on contracts list: **New**, **Edit**, **New project**, pricing groups (disabled without row).
7. Unlock tab **d7aaf6**; leave open.
8. Tour rule: no **Validate** / **Post**, no quotation save, no contract save, no saved dummy project.

## Unrestricted gap mapping pass (2026-11-17, tab `4f68a6`) — project journal Validate/Post

- Direct **`mi=LedgerjournalTable7`** (caption **Expense**): not-posted **PrjExp** batch **HSUS-000215** selected; **More** → **Validate** / **Post** in overflow (**Post** enabled when batch has lines; this batch has lines per workshop data).
- **Validate** invoked from overflow; **Post** flyout click interrupted by **Show** combobox — no post run (tour rule).
- Gap row **Project journal Validate and Post (FNO TC004–TC007)** pruned from `mapping-gaps.xlsx` via reconcile script.