# General ledger — reference (HSUS, 2026-11-13)

Source: **Modules → General ledger** flyout (Expand all) and page loads at `https://heartstreamworkshop.operations.dynamics.com/?cmp=HSUS`, mapped to **FNO.xlsx** sheet **General Ledger** cases TC001–TC021.

Use with `.cursor/skills/fno-sitemap-map/SKILL.md`.

Workshop test steps often say **Chart of Accounts → Dimensions → Financial Dimensions** or **Currencies → Exchange Rate Types**. In the HSUS flyout the matching section names are **Dimensions** and **Currencies** under **General ledger** (see menu paths below).

## Navigation path template

`Modules → General ledger → <group> → <menu item>`

Record leaf navigation as: `Click <menu item> under <section>.`

## Verified menu item (`mi`) map

### General ledger

| Menu item | `mi` | Browser title (without suffix) |
| --- | --- | --- |
| Main accounts | MainAccountDetails | Main accounts - chart of accounts: Shared-US |
| Financial dimensions | DimensionDetails | Financial dimensions |
| General journals | LedgerJournalTable | General journals; lines **Journal voucher** (URL stays `LedgerJournalTable`) |
| Periodic journals | LedgerJournalTable2 | Periodic journals |
| Allocation journals | LedgerJournalTable_Allocation | Allocation journals |
| Process allocation request | Action:LedgerAllocationRequest | Dialog **Process allocation request** (opens via `mi=Action%3ALedgerAllocationRequest`) |
| Exchange rate types | ExchangeRateType | Exchange rate types |
| Currency exchange rates | ExchangeRate | Currency exchange rates |
| Foreign currency revaluation | LedgerExchAdj | Foreign currency revaluation |
| Trial balance | LedgerTrialBalanceListPage | Trial balance |
| Accrual schemes | LedgerAccrualTable | Accrual schemes |
| Voucher transactions | LedgerTransVoucher | Voucher transactions |

### Cross-module (FNO.xlsx General Ledger sheet)

| Menu item | Module path (HSUS) | `mi` | Browser title (without suffix) |
| --- | --- | --- | --- |
| Legal entities | Organization administration → Organizations → Legal entities | OMLegalEntities | Legal entities |
| Sales tax codes | Tax → … → Sales tax codes | TaxTable | Sales tax codes |
| Invoice journal | Accounts payable → Invoices → Invoice journal | LedgerJournalTable9 | Invoice journal |

Add rows when a later tour opens the page and the URL `mi=` parameter loads (not a “menu item does not exist” error).

### `mi=` probes that did not load (2026-11-13)

Direct URLs returned **The menu item with name … does not exist** (or **No object specified on menu item …**): `MainAccount`, `MainAccounts`, `DimensionAttribute`, `COAMainAccount`, `LedgerTrialBalanceList`, `TrialBalance`, `LedgerExchAdjustment`, `ExchAdjustment`, `CompanyInfo`, `LedgerAlloc`, `LedgerAllocationRequest` (display menu; use `Action:LedgerAllocationRequest`), `LedgerJournalTable4`, `LedgerTransPerJour` (posted transactions by journal guess), and other unverified guesses. Close the error dialog with **Close** before the next navigation. Prefer verified `mi` values in the tables above.

## FNO.xlsx General Ledger — TC001–TC021 alignment (HSUS, 2026-11-13)

Source workbook: `FNO.xlsx`, sheet **General Ledger**. Navigation uses workshop wording in the Action column; **HSUS menu** is what loaded in the browser tour.

| Case | HSUS navigation (`mi`) | Key commands / fields observed | Tour notes |
| --- | --- | --- | --- |
| TC001 | **Organization administration → Legal entities** (`OMLegalEntities`) | **New**, **Edit**, **Delete**, **Show list**; fields **Name**, **Company**; fast tabs **Addresses**, **Contact information**, **Bank account information**, **Tax information** | Cross-module |
| TC002 | **General ledger → Dimensions → Financial dimensions** (`DimensionDetails`) | **New**, **Edit**, **Delete**, **Activate all**; **Use values from**; **More** → **Dimension values** | Sub-page **Financial dimension values** (URL stays `DimensionDetails`); grid **Dimension value**, **Description**; **Close**, **Back**, **New**, **Delete**, **Translations** |
| TC003 | **General ledger → Chart of accounts → Main accounts** (`MainAccountDetails`) | **New**, **Edit**, **Delete**, **Show list**; **Main account**, **Name**, **Main account type** | Caption includes chart of accounts **Shared-US** |
| TC004 | **Tax → Sales tax codes** (`TaxTable`) | **Edit** → action search **Values** → sub-page **Sales tax code values** (URL stays `TaxTable`); **Back**, **Save**, **New**, **Delete**, **Options**; columns **Sales tax code**, **From date**, **To date**, **Minimum limit**, **Maximum limit**, **Value**, **Non deductible %** | FNO **Values** is a separate sub-page, not only the **Calculation** fast tab |
| TC005 | **Currencies → Exchange rate types** (`ExchangeRateType`); **Exchange rates** → `ExchangeRate` | **New**, **Exchange rates**, rate grid **Start date**, **Exchange rate**, **Exchange value** | Prior pass |
| TC006, TC007, TC011–TC012, TC014, TC016 | **Journal entries → General journals** (`LedgerJournalTable`) | **New**, **Lines**, **More** → **Validate**, **Post**, **Print**; lines **Journal voucher** | **Validate** / **Post** / **Print** dialogs not captured on empty batch |
| TC008 | Same as TC006 (`LedgerJournalTable`) | FNO **Print Journal** → batch **More** → **Print** (not a separate top-level **Print journal** on list) | Print dialog not opened |
| TC009 | **Periodic journals** (`LedgerJournalTable2`); then **General journals** (`LedgerJournalTable`) | Periodic list: **New**, **Lines**, example **PerJrn**; retrieve into general journal not exercised | FNO wording **Periodic Journal** = **Periodic journals** |
| TC010, TC015 | **Foreign currency revaluation** (`LedgerExchAdj`) | **Foreign currency revaluation** opens run dialog: **From date**, **To date**, **Date of rate**, **Main accounts to revalue** (All / Balance sheet / Profit and loss), **Legal entity**, **Show all currencies**, **Currencies to revalue**, **Preview before posting**, **Exclude reporting currency adjustments**, **Records to include**, **Run in the background**, **OK**, **Cancel** | History **Reversal** column on list; reversing a posted run not exercised |
| TC013 | **Exchange rate types** (`ExchangeRateType`) | **New** duplicate ID behavior | Same as TC005 list |
| TC017 | **Inquiries and reports → Trial balance** (`LedgerTrialBalanceListPage`) | **From date**, **To date**, **Date interval**, **Financial dimension set**, **Posting layer**, **Calculate balances** | FNO **Calculate Balances** = **Calculate balances** |
| TC018, TC019 | **Journal setup → Accrual schemes** (`LedgerAccrualTable`); **AP → Invoice journal** (`LedgerJournalTable9`) | Accrual: **Accrual identification**, **Debit**, **Credit**; AP **Lines** → **Vendor invoice journal** (**HSUS-000255** : **APInvoice**); line tabs **Invoice**, **Sales tax**, **Cash discount**, **Voyages**; FNO **Functions → Ledger accruals** dialog not opened |
| TC020 | **Allocations → Process allocation request** (`Action:LedgerAllocationRequest`) | **Rule**, **As of date**, **Proposal options**, **GL posting date**, **Reason code**, **OK** | Dialog-only menu item |
| TC021 | **Process allocation request** + **Allocation journals** (`LedgerJournalTable_Allocation`) | Allocation list: **Save**, **More** overflow; example **AllocJrn**; FNO **Validate** / **Post** on lines | **Lines** not opened on **HSUS-000104** |

### Reports and inquiries (FNO, partial HSUS)

| FNO reference | HSUS path (when known) | Status |
| --- | --- | --- |
| TC006/007 **Voucher transactions** | **Inquiries and reports → Voucher transactions** (`LedgerTransVoucher`) | Opened prior pass |
| TC018 **Posted transactions by journal** | **Inquiries and reports → Ledger reports → Posted transactions by journal** (output report) | `mi` not verified this pass |

## Full leaf list by group (flyout, 2026-11-13)

Labels below are from the **General ledger** module flyout after **Expand all**. `mi` is blank until the page is opened in a tour pass.

### Workspaces

- Financial period close workspace
- Ledger period close workspace

### Journal entries

- General journals
- Allocation journals
- Periodic journals
- Import account entries
- Import accrual transactions

### Inquiries and reports

- Voucher transactions
- Main account transactions
- Voucher templates
- Trial balance
- Trial balance - totals only
- Transaction posting definition status
- Financial reports / Electronic reporting (where licensed)

### Periodic tasks

- Foreign currency revaluation
- Consolidations / elimination journals (where present)
- Year-end close opening transactions

### Allocations

- Process allocation request
- Allocation rules
- Allocation profiles

### Period close

- (Period-close checklist items as on flyout)

### Chart of accounts

- Main accounts
- Financial reporting integration (where present)
- Account structures
- Advanced ledger entries (where present)

### Dimensions

- Financial dimensions
- Financial dimension sets
- Dimension rules
- Default financial dimensions

### Currencies

- Currencies
- Exchange rate types
- Currency exchange rates

### Ledger setup

- Ledger
- Legal entity ledger setup
- Fiscal calendars
- Fiscal years
- Accounting calendars

### Journal setup

- Journal names
- Accrual schemes
- Journal descriptions

### Posting setup

- Posting definitions
- Posting definition groups
- Ledger allocation rules (where grouped here)

**Naming:** FNO test steps may say **Print Journal**; the general journal **More** overflow includes **Print** (journal print commands live under **Print**, not always a top-level **Print journal** button).

## Process map (HSUS, pages opened 2026-11-13)

Commands below were visible on pages that loaded. Overflow (**More**) commands on **General journals** were recorded after **More** was expanded.

| Menu | `mi` | Process class | Commands and fields that loaded |
| --- | --- | --- | --- |
| General journals | LedgerJournalTable | View, create, update, delete, validate, post, print | **Save**, **New**, **Delete**, **Lines**. **Show**: All, Not posted, Posted. **Show user-created only**. View **Standard view**. Header tabs **List**, **General**, **Setup**, **Blocking**, **Financial dimensions**, **History**, **Financial tags**. Columns: Journal batch number, Name, Description, Journal type, Posted, Posted on, Log, In use, In use by, Reversing entry, Reversing date, Modified by, Rejected by. **More**: **Open lines in Excel**, **Validate**, **Post**, **Approval** (disabled), **Inquiries**, **Print**, **Unlock** (disabled), **Options**. Action search **Validate** on empty **GenJrn** batch → infolog **Journal is OK.** (2026-11-16). |
| Exchange rate types | ExchangeRateType | View, create, update, delete | **Edit**, **New**, **Delete**, **Exchange rates**. Columns: Exchange rate type, Name, Calendar. |
| Currency exchange rates | ExchangeRate | View, create, update, delete | **Show list**, **Edit**, **New**, **Delete**, **Options**. Filter **Exchange rate type** (example value **Default**). Pair grid columns: From currency, To currency, Conversion factor. Detail pane heading **Add or remove exchange rates**; columns **Start date**, **Exchange rate**, **Exchange value**; commands **Add**, **Remove**. |
| Voucher transactions | LedgerTransVoucher | Inquiry (ranges) | Opens **Inquiry** with **Range** / **Sorting** / **Joins**. Buttons **OK**, **Reset**, **Cancel**. Default ranges include fields **Journal number**, **Voucher**, **Date**, **Main account** on **General journal entry** / **Main account**. Page heading **Voucher transactions Standard view**. |
| Main accounts | MainAccountDetails | View, create, update, delete | **Show list**, **Edit**, **New**, **Delete**. Tree/list of accounts; detail **General** with **Main account**, **Name**, **Main account type**, **Foreign currency revaluation**, **Legal entity overrides** grid. |
| Financial dimensions | DimensionDetails | View, create, update, delete | **Show list**, **Edit**, **New**, **Delete**, **Activate all**. **Use values from**; list columns **Dimension name**, **Report column name**, **Status**. **More** → **Dimension values** sub-page (pass 2). |
| Periodic journals | LedgerJournalTable2 | View, create, update, delete | Same batch pattern as general journals; example name **PerJrn**. |
| Trial balance | LedgerTrialBalanceListPage | Inquiry (parameters) | **From date**, **To date**, **Date interval**, **Financial dimension set**, **Posting layer**, **Calculate balances**. Columns **MainAccount**, **Name**, **Opening balance**, **Debit**, **Credit**, **Closing balance**. |
| Foreign currency revaluation | LedgerExchAdj | History, run process | **Edit**, **Foreign currency revaluation** (run dialog — see pass 2 below); history columns **Process date**, **Legal entity**, **From date**, **To date**, **Date of rate**, **Main accounts to revalue**, **Currencies revalued**, **Selection query**, **Voucher**, **Reversal**, **Reviewed**, **Notes**. |
| Accrual schemes | LedgerAccrualTable | View, create, update, delete | **Show list**, **Edit**, **New**, **Delete**, **Options**. Fields **Accrual identification**, **Debit**, **Credit**, **Accrual basis**, **Period frequency**. |
| Allocation journals | LedgerJournalTable_Allocation | View, validate, post, lines | **Save**, **Delete**, **More**; example name **AllocJrn**. **New** disabled when seen. **Lines** → **Journal voucher** (pass 2026-11-16; see § Opened 2026-11-16). |
| Process allocation request | Action:LedgerAllocationRequest | Dialog (create allocation) | **Rule**, **As of date**, **Zero source**, **Proposal options**, **GL posting date**, **Reason code**, **Reason comment**, **OK**, **Cancel**. |
| Legal entities | OMLegalEntities | View, create, update, delete | **Show list**, **Edit**, **New**, **Delete** (disabled on selected row). **Name**, **Company**; fast tabs **Addresses**, **Contact information**, **Bank account information**, **Tax registration**, **Tax information**. |
| Sales tax codes | TaxTable | View, create, update, delete | **Show list**, **Edit**, **New**, **Delete**. **Sales tax code**, **Name**; fast tabs **General**, **Calculation**, **Report setup**. **Values** sub-page (pass 2). |
| Invoice journal | LedgerJournalTable9 | View, create, update, delete | Same batch header pattern as general journals; example name **APInvoice**. **Lines** → **Vendor invoice journal** lines (pass 2). |

### Journal voucher (lines subpage of general journals)

From **General journals**, select a **Daily** batch with journal name **GenJrn** (example **HSUS-000001**), then **Lines**. Browser title **Journal voucher**; region caption **Journal voucher: &lt;batch&gt; : GenJrn**. URL remains `mi=LedgerJournalTable`.

| Area | What loaded |
| --- | --- |
| Action pane | **Back**, **Save**, **Post**, **Post in batch**, **Validate** (overflow), **Search for an action**, **More**, **Power Apps**, **Open in Microsoft Office**, **Attachments**, **Refresh**, **Open in new window**, **Show filters**, **Standard view** |
| Line commands | **New**, **Delete**, **Voucher** (disabled until voucher exists), **Financial dimensions**, **Sales tax**, **Functions**, line **More** |
| Display journal lines | **All**, **Errors only** |
| Line fast tabs | **List**, **General**, **Invoice**, **Payment**, **Payment fee**, **Fixed assets**, **Remittance**, **History** |
| Line columns (grid) | **Date**, **Voucher**, **Deferred**, **Company**, **Account type**, **Account**, **Financial tags**, **Description**, **Debit**, **Credit**, **Offset company**, **Offset account type**, **Offset account**, **Offset financial tags**, **Offset transaction text**, **Currency**, **Exchange rate**, **Item sales tax group**, **Sales tax group**, **Withholding tax group**, **Release date**, **Reversing entry**, **Reversing date**, **Budget check results** |
| Read-only line fields | **Account name**, **Offset account name**, **Calculated sales tax amount**, **Actual sales tax amount**, **Invoice**, **Due date**, **Amount**, **Amount in reporting currency** |

Do not edit workshop journal lines during tours; use an empty user-created **GenJrn** batch when create/delete exploration is required.

### Leaves not fully exercised (dialogs, lines, or reports)

Five FNO.xlsx gaps (TC008/009/016/018–019 report + TC010–015 FC reverse) remain **documented with blocker reasoning** after pass 3 — see § partial dialogs pass 3. TC014 (duplicate account error) is unchanged.

| Area | Status after pass 3 |
| --- | --- |
| General journals — **Print** (TC008) | **More → Print** confirmed on batch **HSUS-000049**; nested print menu / dialog fields not captured |
| General journals — **Reverse** (TC016) | Not exercised: tour stayed on **Show** = **Not posted**; **More** had no **Reverse** on not-posted batch |
| Periodic **Retrieve** (TC009) | Not found on GenJrn voucher **Functions** or line **More** (**Deferrals** only); periodic template **HSUS-000092** (`LedgerJournalTable2`) exists |
| Invoice **Ledger accruals** (TC018–019) | Vendor invoice lines lack **Functions**; action search **Ledger accruals** did not open a dialog on **HSUS-000255** |
| FC history **Reverse** (TC010/015) | `LedgerExchAdj` history grid empty — no **Reverse** command row to open |
| **Posted transactions by journal** (TC018 step 10) | Direct `mi` probes fail; global page search did not navigate (see gap table) |

## Opened 2026-11-13 (button exploration)

### Batch header (`LedgerJournalTable`)

Signed-in HSUS. Commands below were clicked or opened unless noted.

| Command | What loaded |
| --- | --- |
| **More** | **Open lines in Excel**, **Validate**, **Post**, **Approval** (disabled), **Inquiries**, **Print**, **Unlock** (disabled), **Options** |
| **New** | New row; batch number **HSUS-000267** assigned with empty **Name** until **GenJrn** is chosen and **Save** |
| **Lines** | **Journal voucher** lines page for focused **GenJrn** batch (see table above) |
| **Validate** / **Post** / **Print** | In overflow only; dialogs not captured on an empty explore batch |
| **Delete** | Not exercised on a saved dummy batch in this pass |

**List mixing (provenance):** **Show user-created only** can surface **Post fixed assets** batches (example **HSUS-000265**, name **FAAQ**) on the same `LedgerJournalTable` page. Focusing that row changed the page title to **Fixed asset journal** while the URL stayed `LedgerJournalTable`. Prefer **Show** = **Not posted**, filter **Name** = **GenJrn**, or **Refresh** after accidental FA row focus. **Fixed asset journal** list is `mi=LedgerJournalTableAssets` (see Fixed assets skill).

**Cleanup:** User-created explore batches **HSUS-000266**, **HSUS-000267** (and **HSUS-000265** if still not posted) may be deleted with **Delete** when appropriate; confirm **Yes** on the delete dialog before relying on batch numbers in steps.

## Opened 2026-11-13 (partial dialogs pass 2)

HSUS second pass for FNO.xlsx gap list only. Invalid `mi` URLs: dismiss **Close** on the error dialog before continuing.

### Financial dimension values (`DimensionDetails`)

1. **Financial dimensions** → select a dimension row → **More** → **Dimension values** (or action search **Dimension values**).
2. Sub-page title **Financial dimension values**; caption example **Financial dimension values: Agreement**; parent URL stays `mi=DimensionDetails`.
3. Commands: **Close**, **Back**, **Show list**, **Edit**, **New**, **Delete**, **Translations** (disabled when entity-backed).
4. Grid filter fields: **Description**, **Company**; list columns **Dimension value**, **Description**.
5. **General** fast tab: **Active from**, **Active to**, **Suspended**, **Group dimension**, **Calculate total from multiple dimension values**, **Do not allow manual entry**, **Owner**, **Require the dimension value to be balanced**.
6. Entity-backed dimensions show an info line (example: dimension **Agreement** backed by **AgreementHeaderExt_RU** — values edited on that entity).

### Sales tax code values (`TaxTable`)

1. **Sales tax codes** → select a code → **Edit** → action search **Values** → **Enter**.
2. Sub-page **Sales tax code values**; URL stays `mi=TaxTable`.
3. Commands: **Back**, **Save**, **New**, **Delete**, **Options**.
4. Grid columns: **Sales tax code**, **From date**, **To date**, **Minimum limit**, **Maximum limit**, **Value**, **Non deductible %**.

### Foreign currency revaluation run dialog (`LedgerExchAdj`)

1. List page **Foreign currency revaluation** → command **Foreign currency revaluation**.
2. Dialog heading **Foreign currency revaluation**; section **Parameters** / **Revaluation information**.
3. Fields: **From date**, **To date**, **Date of rate**, **Main accounts to revalue**, **Legal entity**, **Show all currencies**, **Currencies to revalue**, **Preview before posting**, **Exclude reporting currency adjustments**; sections **Records to include**, **Run in the background**; **OK**, **Cancel** (tour used **Cancel** only).

### Vendor invoice journal lines (`LedgerJournalTable9`)

1. **Invoice journal** → batch **HSUS-000255**, name **APInvoice** → **Lines**.
2. Title **Vendor invoice journal**; region **Vendor invoice journal: HSUS-000255 : APInvoice**; URL stays `mi=LedgerJournalTable9`.
3. Line action pane: **Save**, **Post**, **Post in batch**, **Validate**, **New**, **Delete**, **Settle transactions** (disabled on empty line), **Financial dimensions**, **Sales tax**, line **More**.
4. Line fast tabs include **List**, **General**, **Invoice**, **Cash discount**, **Fixed assets**, **Remittance**, **History**, **1099**, **Foreign trade**.
5. Example line fields observed: **Date**, **Voucher** **HSUS-130000123**, **Account type** **Vendor**, **Offset account type** **Ledger**, **Currency** **USD**, **Accrue sales tax type** **Default**.

### Invoice journal — pass 2 note

**Functions → Ledger accruals** on vendor invoice lines was not opened in pass 2 (action search interrupted by navigation). Pass 3 findings: § partial dialogs pass 3.

## Opened 2026-11-16 (GL gap closure pass)

Dedicated tab **6d30a6**, `cmp=HSUS`, locked during tour. Parallel factory browser tabs occasionally redirected **6d30a6** to Credit and collections pages between steps; navigation was repeated on **General ledger** targets only.

### Closed this pass

| Gap | HSUS path | What loaded |
| --- | --- | --- |
| Allocation journal lines | `LedgerJournalTable_Allocation` → batch **HSUS-000104** / **AllocJrn** → action search **Lines** | **Journal voucher** sub-page (`mi` stays `LedgerJournalTable_Allocation`). Caption **Journal voucher HSUS-000104 : AllocJrn**. Line tabs **Overview**, **General**, **History**. Line columns **Date**, **Voucher**, **Company**, **Account type**, **Account**, **Description**, **Debit**, **Credit**, **Currency**, **Exchange rate**, **Financial tags**. Line commands **Back**; **New**, **Delete**, **Voucher** disabled on posted-style lines; line **More**. Example voucher **HSUS-80000055** with ledger accounts on **601600**. **Budget check results** on line (example **Budget check not performed**). |
| Validate on general journal batch | `LedgerJournalTable` → **HSUS-000055** / **GenJrn** (empty lines) → action search **Validate** | Infolog: **Operation completed** and **Journal is OK.** (no modal; message center). Action search also lists **Simulate posting Validate**. **Post** not run. |

### Still open (documented in `mapping-gaps.xlsx`)

Duplicate main account error, print journal nested flyout, reverse on posted batch, periodic retrieve into GenJrn, ledger accruals dialog, FC revaluation history reverse, posted transactions by journal menu/`mi`.

### Dummy journals (HS-MAP-FNO-20261116)

No **HS-MAP-FNO-20261116** batch was saved: **New** via action search did not stick before tab contention; validate used existing empty **HSUS-000055**. **Dummy deleted: 0.**

### Allocation journals — lines subpage (`LedgerJournalTable_Allocation`)

From **Allocation journals**, select **HSUS-000104** / **AllocJrn** → **Lines** (action search). Browser title **Journal voucher**; region **Journal voucher: HSUS-000104 : AllocJrn**. URL remains `mi=LedgerJournalTable_Allocation`.

## Opened 2026-11-13 (partial dialogs pass 3)

HSUS third pass for the **five** remaining FNO.xlsx GL gaps only (plus re-probe of posted-by-journal `mi`). Invalid `mi` URLs: dismiss **Close** on the error dialog before continuing.

### Confirmed this pass

| Target | Observation |
| --- | --- |
| General journal **Print** entry point | Batch **HSUS-000049** → header **More** shows **Print** (collapsed flyout alongside **Validate**, **Post**, **Inquiries**, **Options**). |
| GenJrn voucher **Functions** menu | On **HSUS-000049** lines: **Settle transactions**, **Breakdown of voucher**, **Deposit slip** (disabled), **Ledger accruals**, voucher templates, budget check errors. |
| GenJrn line **More** | **Deferrals** only (no periodic retrieve action in overflow). |
| Periodic journals | **HSUS-000092** / **PerJrn** on `LedgerJournalTable2` (example periodic template with lines). |
| Vendor invoice lines | **HSUS-000255** / **APInvoice** → **Vendor invoice journal**; line pane has **Settle transactions**, **Sales tax**, line **More** — no **Functions** button group. |
| FC revaluation history | `LedgerExchAdj` list columns present; **no data rows** in grid during tour. |
| Failed `mi` (re-probe) | `LedgerTransPerJour`, `LedgerTransByJour` → *The menu item … does not exist* / *No object specified on menu item …*. |

### Gap reasoning (why dialog fields or `mi` remain unverified)

| Gap (TC) | Why not fully exercised on HSUS | What would unblock |
| --- | --- | --- |
| **Print** dialog (TC008) | **Print** is a nested flyout under **More**; accessibility snapshot keeps child print layouts **`collapsed`** after click — no SSRS/print parameter dialog appeared in the tree (shell overlay blocked some clicks during overflow). | Manual expand **More → Print →** (journal print layout); or capture with desktop client / report viewer; optional: post or validate batch first if Print stays disabled. |
| **Reverse** on posted batch (TC016) | Pass 3 lists used **Show** = **Not posted**; **More** on **HSUS-000049** had **Post** disabled and no **Reverse**. **Reverse** is expected on **posted** **GenJrn** batches only. | Set **Show** = **Posted** or **All**, select a posted **GenJrn** batch, open **More** and record **Reverse** dialog fields. |
| **Retrieve** periodic into general batch (TC009) | No **Periodic journal** / **Retrieve** action on GenJrn voucher **Functions** menu or line **More**; action search **Periodic journal** on voucher did not surface a selectable hit in the accessibility tree. Periodic data exists separately on `LedgerJournalTable2`. | Use action search **Retrieve journal** / **Periodic journal** from a **new empty GenJrn** lines page, or confirm journal setup enables periodic retrieval; match FNO step wording to the exact action label HSUS exposes. |
| **Ledger accruals** dialog (TC018–019) | **Ledger accruals** exists under **Functions** on **GenJrn** voucher (not on vendor invoice lines). Clicking **Ledger accruals** on GenJrn did not expose dialog controls in snapshot; on **LedgerJournalTable9** lines, **Functions** is absent and **Ledger accruals** action search + **Enter** did not change `mi` or title. | Run from **GenJrn** voucher with amounts/vendor line populated (invoice journal line on **HSUS-000255** was zero totals); confirm whether FNO TC018 path should be GenJrn vs APInvoice. |
| FC **Reverse** on history (TC010/015) | `LedgerExchAdj` history grid had **no posted revaluation rows** — **Reverse** is a row/command after a completed run (pass 2 only opened run dialog and **Cancel**). | Post a FC revaluation in a controlled sandbox, then select history row and capture **Reverse** dialog. |
| **Posted transactions by journal** (TC018 step 10) | Flyout under **Inquiries and reports** on the skill map lists voucher/main-account inquiries — no **Ledger reports → Posted transactions by journal** leaf observed in prior passes. Direct URL `mi=LedgerTransPerJour` / `LedgerTransByJour` fails in this environment. Global **Search for a page** typed **Posted transactions by journal** + **Enter** stayed on `DefaultDashboard` with no page result in the tree. | Locate report via **Electronic reporting** / **Business document management** / printed journal menus if workshop renamed output; ask admin for correct menu item name or deploy missing menu extension; use **Voucher transactions** inquiry as interim navigation anchor only if test steps allow. |

## Workshop cross-reference

Source workbook: `FNO.xlsx`, sheet **General Ledger**, cases TC001–TC021. Full per-case routing: **FNO.xlsx General Ledger — TC001–TC021 alignment** above.

Cross-module `mi` values for Playwright: **OMLegalEntities**, **TaxTable**, **LedgerJournalTable9** (same skill; cite module path in steps).
