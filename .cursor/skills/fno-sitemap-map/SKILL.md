---
name: fno-sitemap-map
description: >-
  HeartStream workshop Dynamics 365 Finance and Operations (F&O) navigation
  observed on 2026-10-30, 2026-11-01, 2026-11-13, and 2026-11-16 at
  heartstreamworkshop.operations.dynamics.com. Use when writing F&O Playwright
  steps, test scripts, or workshop docs that name module menus, workspaces, list
  pages, inquiry dialogs, setup pages, or action pane commands. Append new
  modules in fixed-assets-reference.md, general-ledger-reference.md,
  accounts-payable-reference.md, accounts-receivable-reference.md,
  project-management-and-accounting-reference.md,
  cash-and-bank-management-reference.md, credit-and-collections-reference.md,
  budgeting-reference.md, and matching sections here on later tours.
---

# F&O sitemap map

Observed on **2026-10-30** and extended on **2026-11-01** in a signed-in session at `https://heartstreamworkshop.operations.dynamics.com/` with legal entity **HSUS** (`cmp=HSUS` on the URL).

This skill records **module**, **menu group**, **menu item**, **page caption**, **`mi` menu item** (when verified), **filter**, **grid columns**, **workspace tiles/tabs**, and **action pane** labels that loaded. A Playwright or manual step may name a control only when this skill lists it.

On **2026-11-01** clicks on **New**, **Delete**, **Post**, **Create journal**, **Transfer**, and **Lend** opened the pages listed below. On that day **Delete** and **Post** had no next page, and **Transfer fixed assets** left the Fixed assets list open. The 2026-11-09 results for **New**, **Delete**, **Post**, **Transfer**, and **Lend** are in **Opened 2026-11-09**. That section is the record of what that day loaded. Any module section that records a control authorizes that control. A later module tour clicks every loaded button and records the page, dialog, or message.

## Shared start

1. Use the already signed-in session. Default company for this map: **HSUS** (header: **Current company is HSUS**).
2. Expand the navigation pane (**Expand the navigation pane**) before opening **Modules** → **Fixed assets**, **Modules** → **General ledger**, **Modules** → **Accounts payable**, **Modules** → **Accounts receivable**, **Modules** → **Cash and bank management**, or **Modules** → **Budgeting**.
3. The module flyout shows **Expand all** / **Collapse all**. Select **Expand all** once, then click the menu item under its section. Record that step as `Click <menu item> under <section>.` The section is the location. Do not click the section header. Do not click **Collapse all**. Do not write `Open <section>, then <item>.`
4. Global page search placeholder: **Search for a page**. Action pane in-page search: **Search for an action**.
5. List pages use **Standard view** unless another view name is recorded. Grid filter control label: **Filter** with **Apply filter**.
6. F&O URLs use `?cmp=<company>&mi=<MenuItemName>`. Only cite `mi` values listed in [fixed-assets-reference.md](fixed-assets-reference.md), [general-ledger-reference.md](general-ledger-reference.md), [accounts-payable-reference.md](accounts-payable-reference.md), [accounts-receivable-reference.md](accounts-receivable-reference.md), [cash-and-bank-management-reference.md](cash-and-bank-management-reference.md), [budgeting-reference.md](budgeting-reference.md), [project-management-and-accounting-reference.md](project-management-and-accounting-reference.md), or opened in this skill.

Workspaces also appear on the default dashboard under **Workspaces**; **Fixed asset management** is a dashboard tile (`mi=AssetWorkspace`).

## Module: Fixed assets — menu inventory (HSUS)

Path prefix for every item below: **Modules → Fixed assets → …**

### Workspaces

| Menu item | Verified `mi` | Page caption |
| --- | --- | --- |
| Fixed asset management | AssetWorkspace | Fixed asset management |

### Fixed assets (lists)

| Menu item |
| --- |
| Fixed assets |
| Fixed assets not acquired |
| Fixed assets acquired |
| Fixed assets sold or scrapped |
| Fixed assets intercompany transfer (preview) |

### Journal entries

| Menu item |
| --- |
| Fixed assets journal |
| Create acquisition proposal |
| Create depreciation proposal |
| Inventory to fixed assets journal |

### Budget

| Menu item |
| --- |
| Fixed asset budget journal |
| Create budget depreciation proposal |
| Fixed assets budget register entries |
| Future value of fixed assets report |
| Delete fixed asset budgets |

### Inquiries and reports

| Menu item |
| --- |
| Fixed asset transactions |
| Fixed asset listing report |
| Fixed asset listing (GER) |

#### Transaction reports (under Inquiries and reports)

| Menu item |
| --- |
| Fixed asset roll forward |
| Fixed asset acquisitions |
| Fixed asset acquisitions (GER) |
| Fixed asset disposals |
| Fixed asset mid-quarter applicability |
| Fixed asset basis |
| Fixed asset transactions *(second menu entry; same label as inquiry above)* |
| Fixed asset transactions (GER) |
| Fixed asset movements |
| Fixed asset movements (GER) |
| Fixed asset balances |
| Fixed asset book compare |
| Fixed asset book compare (GER) |
| Fixed asset statement *(report)* |
| Fixed asset note |
| Fixed asset note (GER) |
| Fixed asset reserve transactions |
| Fixed asset lending report |
| Fixed asset lending history report |
| Fixed asset physical inventory worksheet  report *(menu label has two spaces before “report”)* |
| Fixed asset additions report |
| Fixed asset due for replacement report |
| Fixed asset insurance report |
| Fixed asset history (preview) |

### Periodic tasks

| Menu item |
| --- |
| Mass transfer |
| Mass update |
| Delete transactions not posted to general ledger |
| Reclassification |
| Assign fixed asset number to bar code |
| Fixed asset bar codes report |
| Update replacement costs and insured values |
| Check fixed assets with too long names |

### Setup

| Menu item |
| --- |
| Fixed assets parameters |
| Depreciation profiles |
| Books |
| Fixed asset posting profiles |
| Fixed asset groups |
| Special depreciation allowance |
| Asset reasons |
| Fixed assets workflows |
| Add reporting currency amounts to fixed asset books |
| Fixed assets intercompany transfer mapping (preview) |

#### Fixed asset attributes (under Setup)

| Menu item |
| --- |
| Major types |
| Asset activity codes |
| Property groups |
| Fixed asset conditions |
| Fixed assets locations |
| Sorting |
| Acquisition methods |
| Fixed assets provision types |

#### Fixed asset statement (under Setup)

| Menu item |
| --- |
| Fixed asset statement rows |
| Fixed asset statement rows report |
| Fixed asset statement validation report |

#### Consumption depreciation (under Setup)

| Menu item |
| --- |
| Consumption factors |
| Consumption units |

**Count:** 72 leaf menu items under Fixed assets (including duplicate **Fixed asset transactions** label in two groups).

---

## Fixed asset management (workspace)

- Menu: **Workspaces → Fixed asset management**. `mi=AssetWorkspace`.
- Tabs: **My work** (opened), **Analytics - all companies** (not opened).
- **Summary** tiles: **0 Not acquired**, **10 Acquired this year**, **2 Disposed this year**; links **All fixed assets**, **Depreciation proposal**, **Fixed asset journal**.
- **Find fixed assets** tab **Find fixed asset**; filter fields **Fixed asset number**, **Fixed asset group**, **Name**, **Location**, **Responsible**; columns match the **Fixed assets** list (below).
- **Related information** links: **Books**, **Fixed asset transactions**, **Fixed asset basis report**, **Fixed asset movements report**, **Fixed asset balances report**.

## Fixed assets (list)

- Menu: **Fixed assets → Fixed assets**. `mi=AssetTable`.
- Browser title: **Fixed assets**.
- View selector: **Standard view**.
- Filter fields: **Fixed asset number**, **Name**, **Fixed asset group**, **Type**, **Location**, **Responsible**.
- Columns: **Fixed asset number**, **Name**, **Fixed asset group**, **Type**, **Location**, **Responsible**.
- Example rows (HSUS): **BUIL-000000001** Corporate headquarters / **BUILDINGS** / Land and buildings / **HQ**; **ITEQ-000000002** HP Laptop / **IT Equip** / Tangible / **HQ_1ST_FL**.
- Action pane groups seen: **New**; **Maintain** (**Edit**, **Delete**, **Books**, …); **Lend**; **Transfers**; **Fixed asset additions**; **Projects**; **Properties**; **Fixed asset history (preview)**. Commands include **Copy fixed asset**, **Change fixed asset group**, **Transfer fixed assets**, **Review transfer history**, **All projects**, **Electronic document properties**.
- Related information headings: **Net book value**, **Depreciation**, **Acquisitions**, **Additions**, **Associated projects**.

## Fixed assets parameters

- Menu: **Setup → Fixed assets parameters**. `mi=AssetParameters`.
- Page caption: **Fixed assets parameters**.
- Fast tabs that loaded: **Fixed assets**, **Number sequences**, **Shared setting**, **Maintenance**.
- **General** fields that loaded: **Minimum depreciation amount** (HSUS showed **0.01**), **Minimum depreciation amount in reporting currency**, **Allow multiple acquisitions**, **Consider capitalization threshold** (HSUS showed **Yes**), **Capitalization threshold** (HSUS showed **5,000.00**), **Automatically create depreciation adjustment amounts with disposal**, **Calculate prorated depreciation**, **Calculate adjustments in reducing balance depreciations**, **Allow depreciation when placed in service and disposal are in the same fiscal year**.
- **Accounting rules** fields that loaded: **Posting profile**, **Inventory journal**, **Default book**, **Deduct cash discount**.
- **Purchase orders** fields that loaded: **Allow asset acquisition from Purchasing** (HSUS showed **Yes**), **Restrict asset acquisition posting to user group**, **Create asset during product receipt or invoice posting** (HSUS showed **Yes**), **Check for fixed assets creation during line entry** (HSUS showed **Yes**).
- Other captions on the page: **Fixed asset proposals**, **Barcode**, **Reason codes**. The purchase-order form itself did not open.

## Fixed asset groups

- Menu: **Setup → Fixed asset groups**. `mi=AssetGroup`.
- Caption: **Fixed asset groups**. Commands: **Edit**, **New**, **Delete**, **Books**.
- Fields that loaded: **Fixed asset group**, **Name**, **Type**, **Major type**, **Autonumber fixed assets**, **Number sequence code**, **Autonumber bar codes**, **Bar code number sequence**, **Property type**, **Location**, **GIS layer ID**, **Replacement cost factor**, **Insured value factor**, **Capitalization threshold**.
- HSUS showed group **BUILDINGS** / **Buildings**, type **Land and buildings**, and capitalization threshold **1,000.00**.

## Depreciation profiles

- Menu: **Setup → Depreciation profiles**. `mi=AssetDepreciationProfile`.
- Caption: **Depreciation profiles**. Commands: **Edit**, **New**, **Delete**.
- Fields: **Depreciation profile**, **Name**, **Method**, **Depreciation year**, **Period frequency**, **Full depreciation**.
- **Method** lookup values that loaded: **Straight line service life**, **Reducing balance**, **Manual**, **Factor**, **Consumption**, **Straight line life remaining**, **200% reducing balance**, **175% reducing balance**, **150% reducing balance**, **125% reducing balance**.
- Profile rows that loaded included **SL_SERVICE** Straight line service life, **SL_REMAIN** Straight line life remaining, and **CONSUMP** Consumption.

## Books setup and the asset book

- Setup menu: **Setup → Books**. `mi=AssetBookTable`. Commands: **Edit**, **New**, **Delete**, **Fixed asset groups**. Fast tabs: **General**, **Derived books**.
- **General** fields that loaded: **Book**, **Description**, **Calculate depreciation**, **Depreciation profile**, **Alternative depreciation profile**, **Extraordinary depreciation profile**, **Round off depreciation**, **Leave net book value at**, **Post to general ledger**, **Posting layer**.
- From **Fixed assets**, **Books** opens form **AssetBook** (URL stays `mi=AssetTable`). Caption example: **Books BUIL-000000001**.
- Asset-book **General** fields: **Book**, **Posting layer**, **Migrated asset**, **Status**, **Posting profile**, **Acquisition date**, **Acquisition price**, **Acquisition method**, **Disposal date**, **Sales value**, **Replacement date**.
- Asset-book **Depreciation** fast tab fields: **Depreciation profile**, **Method**, **Depreciation year**, **Period frequency**, **Calculate depreciation**, **Placed in service**, **Depreciation run date**, **Date when depreciation was last run**, **Service life**, **Depreciation periods**, **Depreciation periods remaining**, **Expected scrap value**, **Depreciation convention**. HSUS book **SLLR** showed profile **SL_REMAIN**. No field labeled **Residual value** or **Depreciation rate** loaded.

## Fixed asset posting profiles

- Menu: **Setup → Fixed asset posting profiles**. `mi=AssetPosting`.
- Commands: **Edit**, **New**, **Delete**, **Add**, **Remove**.
- Ledger-account columns: **Book**, **Groupings**, **Account relation**, **Main account**, **Offset account**. A **Disposal** caption loaded; no extra disposal columns loaded. No column labeled **Transaction type** loaded.

## Fixed assets locations

- Menu: **Setup → Fixed asset attributes → Fixed assets locations**. `mi=AssetLocation`.
- Commands: **Edit**, **New**, **Delete**, **Clear**, **Map**.
- Fields: **Location**, **Name**, **Address**. HSUS showed location **HQ**.

## Fixed assets workflows

- Menu: **Setup → Fixed assets workflows**. `mi=WorkflowConfigurationFixedAssets`. Form **WorkflowtableListPageRnr**.
- Commands: **New**, **Delete**, **Versions**, **Set as default**, **Import**, **Associate hierarchy**, **Remove hierarchy**.
- Columns: **Status**, **Default**, **ID**, **Name**, **Association**, **Type**, **Instances**, **Active version**. The list loaded with no workflow rows.

## Reports and proposals opened on 2026-11-01

- **Fixed asset roll forward** opened dialog **SysOperationTemplateForm** with **From date**, **To date**, **Currency**, **Format mapping**, **Records to include**, **OK**, **Cancel**. The report body did not open.
- **Fixed asset additions report** opened the same dialog shape with **Destination**, **Change**, **Records to include**, **OK**, **Cancel**.
- **Create depreciation proposal** dialog form **AssetProposalDepreciation**: **Posting layer**, **Name of journal**, **To date**, **Legal entities**, **Summarize depreciation**, **Post journals**, **Fixed asset number**, **Fixed asset group**, **Book**, **Create journal**, **Cancel**. **Create journal** was clicked. The message that loaded was **Date is not in an open fiscal period.** and **Fiscal period is not open.** The dialog stayed open.
- **Fixed asset additions** (`mi=AssetAddition`) fields: **Addition number**, **Name**, **Acquisition date**, **Unit cost**, **Quantity**, **Total cost**.

## New, Lend, and the journal

- **New** on **Fixed assets** opened a detail with **Save**, **Fixed asset group**, **Number**, **Name**, **Search name**, **Type**, **Major type**, **Property type**, **Quantity**, **Unit of measure**, **Unit cost**, **Asset activity code**, **Property group**, **Location**.
- **Lend** opened **Lending** (form **AssetLending**): **Lending date**, **Loaned to**, **Location**, **Expected return date**, **Actual return date**.
- **Fixed asset journal** (`mi=LedgerJournalTableAssets`) also shows **Open lines in Excel**. **Lines** was clicked on 2026-11-01 and the lines page did not open. **Post** was not opened that day. Both opened on 2026-11-09; see below.

## Data management workspace

Dashboard tile **Data management**. `mi=DataManagementWorkspace`. Tiles that loaded: **Import**, **Export**, **Templates**, **Data entities**, **Copy into legal entity**, **Data projects**, **All projects**, **Import projects**, **Export projects**. The **Import** page itself did not open. No fixed-asset entity name loaded.

---

## Module: General ledger — menu inventory (HSUS)

Observed **2026-11-13** from **Modules → General ledger** flyout (**Expand all**) and from **FNO.xlsx** sheet **General Ledger** (TC001–TC021). Path prefix: **Modules → General ledger → …**

### Journal entries (FNO: general / periodic journals)

| Menu item | Verified `mi` | Page caption |
| --- | --- | --- |
| General journals | LedgerJournalTable | General journals |
| Periodic journals | LedgerJournalTable2 | Periodic journals |
| Allocation journals | LedgerJournalTable_Allocation | Allocation journals |

Workshop sheet TC009 also names **General journals** when retrieving a periodic journal into a batch.

### Inquiries and reports

| Menu item | Verified `mi` | Page caption |
| --- | --- | --- |
| Voucher transactions | LedgerTransVoucher | Voucher transactions |
| Trial balance | LedgerTrialBalanceListPage | Trial balance |

### Periodic tasks / Currencies (FNO: foreign currency revaluation)

| Menu item | Verified `mi` | Page caption |
| --- | --- | --- |
| Foreign currency revaluation | LedgerExchAdj | Foreign currency revaluation |

FNO.xlsx lists **Periodic tasks**; the page also appears under **Currencies** in product docs. HSUS loads `mi=LedgerExchAdj`.

### Allocations (FNO: TC020–TC021)

| Menu item | Verified `mi` | Page caption |
| --- | --- | --- |
| Process allocation request | Action:LedgerAllocationRequest | Process allocation request (dialog) |
| Allocation journals | LedgerJournalTable_Allocation | Allocation journals |

### Chart of accounts (FNO: main accounts)

| Menu item | Verified `mi` | Page caption |
| --- | --- | --- |
| Main accounts | MainAccountDetails | Main accounts - chart of accounts: Shared-US |

### Dimensions (FNO: financial dimensions)

| Menu item | Verified `mi` | Page caption |
| --- | --- | --- |
| Financial dimensions | DimensionDetails | Financial dimensions |

### Currencies (FNO: exchange rates)

| Menu item | Verified `mi` | Page caption |
| --- | --- | --- |
| Exchange rate types | ExchangeRateType | Exchange rate types |
| Currency exchange rates | ExchangeRate | Currency exchange rates |

From **Exchange rate types**, command **Exchange rates** opens **Currency exchange rates** (`mi=ExchangeRate`).

### Journal setup (FNO: accrual schemes)

| Menu item | Verified `mi` | Page caption |
| --- | --- | --- |
| Accrual schemes | LedgerAccrualTable | Accrual schemes |

Additional flyout groups on 2026-11-13 (workspaces, period close, ledger setup, posting setup, and other inquiries) are listed in [general-ledger-reference.md](general-ledger-reference.md). **FNO.xlsx TC001–TC021** routing table: [general-ledger-reference.md](general-ledger-reference.md) (alignment section).

## Module: Organization administration — FNO TC001

Path prefix: **Modules → Organization administration → …**

| Menu item | Verified `mi` | Page caption |
| --- | --- | --- |
| Legal entities | OMLegalEntities | Legal entities |

Commands on **Legal entities**: **Show list**, **Edit**, **New**, **Delete**. Example list columns **Name**, **Company**. Detail fast tabs that loaded include **Contact information**, **Bank account information**, **Tax information**.

## Module: Tax — FNO TC004

Path prefix: **Modules → Tax → …**

| Menu item | Verified `mi` | Page caption |
| --- | --- | --- |
| Sales tax codes | TaxTable | Sales tax codes |

Commands: **Show list**, **Edit**, **New**, **Delete**. Fast tabs **General**, **Calculation**, **Report setup**. List/detail fields **Sales tax code**, **Name**, **Percentage/Amount**.

## Module: Accounts payable — FNO.xlsx (pass 1, 2026-11-13)

Observed from **Modules → Accounts payable** flyout (**Expand all**) and **FNO.xlsx** sheet **Accounts Payable** (TC001–TC013, TC016–TC020). Full flyout inventory, `mi` map, FNO alignment, and gaps: [accounts-payable-reference.md](accounts-payable-reference.md).

Path prefix: **Modules → Accounts payable → …**

### Verified leaves (FNO coverage)

| Menu item | Verified `mi` | Page caption |
| --- | --- | --- |
| All vendors | VendTable | Vendors |
| Vendor groups | VendGroup | Vendor groups |
| All purchase orders | PurchTable | Purchase order |
| Invoice journal | LedgerJournalTable9 | Invoice journal |
| Vendor payment journal | LedgerJournalTable5 | Vendor payment journal |
| Methods of payment | VendPaymMode | Methods of payment - vendors |
| Terms of payment | PaymTerm | Terms of payment |

FNO **Vendor Aging Report** maps to flyout **Inquiries and reports → Vendor aging report**; verified `mi=Output:VendAgingBalance` (pass 2 — [accounts-payable-reference.md](accounts-payable-reference.md)).

### All vendors (`VendTable`)

- Menu: **Vendors → All vendors**.
- Commands: **Edit**, **New**, **Delete**; **On hold**; **Contacts**; **Bank accounts**.
- **On hold** (with row in edit): dialog **Change vendor status** — **Vendor hold**, **Vendor hold release date**, **Reason code**, **Apply hold in all legal entities**, **Update asynchronously**, **OK** (see AP reference pass 2).
- Grid columns include **Vendor account**, **Name**, **Vendor hold**, **Group**, **Currency**.

### Invoice journal (`LedgerJournalTable9`)

- Menu: **Invoices → Invoice journal**.
- Batch list: **Show** All / Not posted / Posted; **New**, **Save**, **Delete**; example name **APInvoice**.
- **Lines** → **Vendor invoice journal** (see [general-ledger-reference.md](general-ledger-reference.md) pass 2).

### Vendor payment journal (`LedgerJournalTable5`)

- Menu: **Payments → Vendor payment journal**.
- Same batch header pattern; example name **VendPay**.
- **Lines** → **Vendor payments**; line **More** includes **Payment proposal**, **Generate payments**, **Settle transactions** — see [accounts-payable-reference.md](accounts-payable-reference.md) pass 2.

### Opened 2026-11-13 (Accounts payable pass 1)

- Flyout **Expand all** captured; seven `mi` pages verified; journal/post/workflow/aging dialogs deferred to pass 2 — see [accounts-payable-reference.md](accounts-payable-reference.md).

### Opened 2026-11-13 (Accounts payable pass 2)

- **Change vendor status**, **Vendor aging report** (`Output:VendAgingBalance`), invoice/payment **Lines** and **More** overflow, payment line grid columns — see [accounts-payable-reference.md](accounts-payable-reference.md) § partial dialogs pass 2.

### Opened 2026-11-13 (Accounts payable pass 3)

- **Vendor payment proposal** dialog (`Create payment proposal` + **Enter** on **VendPay** lines), invoice **Print journal** (`Invoice journal Print` + **Enter** on posted batch), **Settle transactions** / **Reverse** blocker reasoning — see [accounts-payable-reference.md](accounts-payable-reference.md) § partial dialogs pass 3.

### Opened 2026-11-16 (Accounts payable gap-closure pass 4)

- **New** vendor **Addresses** / **Contact information** fast tabs (`VendTable`); vendor payment **Print journal** via action search on `LedgerJournalTable5`; posted **APInvoice** line settle/reverse re-check — see [accounts-payable-reference.md](accounts-payable-reference.md) § gap-closure 2026-11-16.

## Module: Accounts receivable — FNO.xlsx (pass 1, 2026-11-16)

Observed from **Modules → Accounts receivable** flyout (**Expand all**) and **FNO.xlsx** sheet **Accounts Receivable** (TC001–TC017 and TC019; the sheet skips TC018). Full flyout inventory, `mi` map, FNO alignment, and gaps: [accounts-receivable-reference.md](accounts-receivable-reference.md).

Path prefix: **Modules → Accounts receivable → …**

### Verified leaves (FNO coverage)

| Menu item | Verified `mi` | Page caption |
| --- | --- | --- |
| All customers | CustTable | Customers |
| All sales orders | SalesTable | Sales order |
| All free text invoices | CustFreeInvoice | Free text invoice |
| Customer payment journal | LedgerJournalTable_CustPaym | Customer payment journal |
| Free text invoice templates | CustInvoiceTemplate | Free text invoice templates |
| Customer groups | CustGroup | Customer groups |
| Customer reason codes | CustReasons | Customer reason codes |
| Methods of payment | CustPaymMode | Methods of payment - customers |
| Terms of payment | CustPaymTerm | Terms of payment |
| Credit limit adjustments | CredManCreditLimitAdjTable | Credit limit adjustments |
| Settle and post sales tax | Action:TaxReport | Dialog **Settle and post sales tax** |

`mi=LedgerJournalTable6` is **Invoice register**. Do not cite it as the customer payment journal.

FNO TC014 and TC015 name Accounts payable payment setup. HSUS Accounts receivable pages are `CustPaymMode` and `CustPaymTerm`. Vendor pages stay `VendPaymMode` and `PaymTerm`.

### All customers (`CustTable`)

- Menu: **Customers → All customers**.
- Commands: **Edit**, **New**, **Delete**. **Search by** **Telephone** or **Email address**.
- Columns: **Account**, **Name**, **Invoice account**, **Customer group**, **Currency**, **Telephone**, **Extension**, **Is merged**.
- **New** opens **Create customer** (**Save**, **Save and open**, **Cancel**). Pass 1 used **Cancel**.

### All free text invoices (`CustFreeInvoice`)

- Menu: **Invoices → All free text invoices**.
- Commands include **Edit**, **New**, **Delete**, **Post**, **Totals**, **Sales tax**, **New from template**, **Credit invoicing**.
- **Post**, **Sales tax**, **Totals**, **Credit invoicing**, and **New from template** were not opened.

### Customer payment journal (`LedgerJournalTable_CustPaym`)

- Menu: **Payments → Customer payment journal**.
- Batch commands include **Lines**, **Validate**, **Post**, **Enter customer payments**.
- **Lines** and **Settle transactions** were not opened.

### Opened 2026-11-16 (Accounts receivable pass 1)

- Flyout **Expand all** captured. Eleven `mi` values verified. **Create customer** and **Create sales order** cancelled. **Settle and post sales tax** cancelled.
- Customer hold field, free-text post path, payment **Lines**, and credit-limit **Lines** were still open after pass 1 — see [accounts-receivable-reference.md](accounts-receivable-reference.md).

### Opened 2026-11-16 (Accounts receivable pass 2)

- Customer **ACC-US-001**: **Confirmation, delivery and invoicing on hold** (**No**; list includes **All**). **Sales tax group** and **Tax exempt number** on **Invoice and delivery**. Value not changed.
- Posted free text **HSUS-000001**: header, lines, financial dimensions (**BusinessUnit**, **CostCenter**, **Department**, **ItemGroup**, **Project**), **Posted sales tax** (`TaxTrans`), **Totals**, **Credit invoicing** (cancelled), **New from template** (closed). **Post** not clicked.
- Customer payment **Lines** on **CustPay**. **Settle transactions** disabled on empty **HSUS-000273** and posted **HSUS-000004**.
- Sales order **SO-000222**: **Sell**, **Pick and pack**, and **Invoice** command names. Commands not run.
- Credit limit **Lines** on a temporary empty **HSUS-000001**, then that journal was deleted. **Post** not clicked.

### Opened 2026-11-16 (Accounts receivable dummy CRUD)

- Customer **C-000118 : ZZ EXPLORE DUMMY** created from **Create customer** (**Organization**, group **50**, **USD**, **Net30**). **Save** used the dialog **Save** button, not **Save and open**.
- Hold on **C-000118** set to **All**. New free text invoice message: **Customer C-000118 is stopped for All.** Hold saved back to **No**.
- With hold **No**, **New** free text invoice accepted **C-000118** (name **ZZ EXPLORE DUMMY**, due **12/16/2026**, **Net30**, accounting status **In process**). No stopped warning.
- Line main account: **Show valid** had no **401100**. **Show all** listed **110110** **Bank Account - USD**. **Save** text: **Field 'Main account' must be filled in.** and **Record saved successfully**. **Post** was not completed. After the mapping write, the not-posted **C-000118** invoice and customer **C-000118** were each deleted (**Record deleted successfully**). Workshop posted invoices were left.

## General journals (list)

- Menu: **Journal entries → General journals**. `mi=LedgerJournalTable`.
- Browser title: **General journals**.
- View selector: **Standard view**.
- Filter **Show**: **All**, **Not posted**, **Posted**. Checkbox **Show user-created only**.
- Columns: **Journal batch number**, **Name**, **Description**, **Journal type**, **Posted**, **Posted on**, **Log**, **In use**, **In use by**, **Reversing entry**, **Reversing date**, **Modified by**, **Rejected by**.
- Action pane: **Save**, **New**, **Delete**, **Lines**.
- **More** overflow: **Open lines in Excel**, **Validate**, **Post**, **Approval** (disabled when seen), **Inquiries**, **Print**, **Unlock** (disabled when seen), **Options**.
- Header tabs on the batch: **List**, **General**, **Setup**, **Blocking**, **Financial dimensions**, **History**, **Financial tags**.
- **Lines** on a **GenJrn** / **Daily** batch opens **Journal voucher** (browser title **Journal voucher**; URL stays `LedgerJournalTable`). Line action pane: **Back**, **Save**, **Post**, **Post in batch**, **Validate**, **New**, **Delete**, **Voucher**, **Financial dimensions**, **Sales tax**, **Functions**. Line tabs: **List**, **General**, **Invoice**, **Payment**, **Payment fee**, **Fixed assets**, **Remittance**, **History**. Filter **Display journal lines**: **All**, **Errors only**. Example line columns: **Date**, **Voucher**, **Account type**, **Account**, **Debit**, **Credit**, **Offset account type**, **Offset account**, **Currency**, **Exchange rate**, **Budget check results**.
- **Show user-created only** can list **Post fixed assets** batches on the same page; row focus may change the caption to **Fixed asset journal** while `mi` stays `LedgerJournalTable`. Use **GenJrn** filters or **Refresh** before writing steps.

## Exchange rate types

- Menu: **Currencies → Exchange rate types**. `mi=ExchangeRateType`.
- Commands: **Edit**, **New**, **Delete**, **Exchange rates**.
- Columns: **Exchange rate type**, **Name**, **Calendar**.

## Currency exchange rates

- Menu: **Currencies → Currency exchange rates**, or **Exchange rates** from **Exchange rate types**. `mi=ExchangeRate`.
- Commands: **Show list**, **Edit**, **New**, **Delete**, **Options**.
- Filter **Exchange rate type** (HSUS showed **Default**).
- Pair list columns: **From currency**, **To currency**, **Conversion factor**.
- Rates grid (detail): **Start date**, **Exchange rate**, **Exchange value**; **Add**, **Remove** under **Add or remove exchange rates**.

## Voucher transactions (inquiry)

- Menu: **Inquiries and reports → Voucher transactions**. `mi=LedgerTransVoucher`.
- Opens **Inquiry** first: tabs **Range**, **Sorting**, **Joins**; buttons **OK**, **Reset**, **Cancel**.
- Default range rows include **Journal number**, **Voucher**, **Date**, **Main account**.
- Page caption after inquiry: **Voucher transactions Standard view**.

## Process map (General ledger)

Opened leaves and commands: [general-ledger-reference.md](general-ledger-reference.md). Do not name a command for a leaf that table does not list.

## Opened 2026-11-13 (General ledger + FNO.xlsx alignment)

- Prior pass: **General journals** **More**, **New**, **Journal voucher** lines on **GenJrn**; see [general-ledger-reference.md](general-ledger-reference.md).
- Full-alignment pass (same day): verified `mi` and action panes for **Main accounts**, **Financial dimensions**, **Periodic journals**, **Trial balance**, **Foreign currency revaluation**, **Accrual schemes**, **Process allocation request** dialog, **Allocation journals**, plus cross-module **Legal entities**, **Sales tax codes**, **Invoice journal**.
- Pass 2 (same day): **Dimension values**, **Sales tax code values**, FC revaluation **run dialog**, **Vendor invoice journal** lines on `LedgerJournalTable9`; see [general-ledger-reference.md](general-ledger-reference.md) § partial dialogs pass 2.
- Pass 3 (same day): blocker **reasoning** for the five remaining GL gaps (Print flyout, posted **Reverse**, periodic retrieve, accruals placement GenJrn vs APInvoice, empty FC history, posted-by-journal `mi`/page search) — see [general-ledger-reference.md](general-ledger-reference.md) § partial dialogs pass 3. Dialog field capture / valid report `mi` still open where the table says so.
- **2026-11-16 GL gap closure:** allocation **Lines** on **HSUS-000104**; **Validate** on empty **HSUS-000055** → **Journal is OK.** — see [general-ledger-reference.md](general-ledger-reference.md) § Opened 2026-11-16. Seven GL gaps remain in `artifacts/intake/mapping-gaps.xlsx`.

---

## Module: Cash and bank management — FNO.xlsx (pass 1, 2026-11-16)

Observed from **Modules → Cash and bank management** flyout (**Expand all**) and **FNO.xlsx** sheet **Cash and Bank Management** (TC001–TC008). Full flyout inventory, `mi` map, FNO alignment, AR/AP cross-refs, and gaps: [cash-and-bank-management-reference.md](cash-and-bank-management-reference.md).

Path prefix: **Modules → Cash and bank management → …**

### Verified leaves (FNO coverage)

| Menu item | Verified `mi` | Page caption |
| --- | --- | --- |
| Bank groups | BankGroup | Bank groups |
| Bank accounts (list) | BankAccountTableListPage | Bank accounts |
| Bank accounts (detail) | BankAccountTable | Bank accounts |

FNO TC003, TC006 route to **Accounts receivable → Customer payment journal** (`LedgerJournalTable_CustPaym`). FNO TC004, TC007 route to **Accounts payable → Vendor payment journal** (`LedgerJournalTable5`). Do not cite Cash and bank `mi` for those payment journals.

FNO TC005: **Bank accounts** (`BankAccountTableListPage`) → **Reconcile → Account reconciliation** opens **Bank statement** sub-workspace (same `mi`). Flyout **Bank statement reconciliation → Bank accounts** also loads `BankAccountTableListPage` (gap closure pass 3). `mi=BankReconciliation` → **Buffer for call of BankReconciliation is not specified.**

### Bank groups (`BankGroup`)

- Menu: **Setup → Bank groups**.
- Commands: **Show list**, **Edit**, **New**.
- Fields: **Bank groups**, **Routing number**, **Name**; fast tabs **Address**, **General** (**Currency**, **SWIFT code**, …), **Contact information**, **Reconciliation**.

### Bank accounts (`BankAccountTableListPage` / `BankAccountTable`)

- Menu: **Bank accounts → Bank accounts**.
- Commands: **Edit**, **New**, **Delete**; **Reconcile** group **Account reconciliation**, **Reconciled transactions**, **Unreconciled transactions**.
- Columns: **Bank account**, **Name**, **Bank groups**, **Routing number**, **Bank account number**, **Main account**, **Currency**, **CIN**.
- **New** detail: **General** (**Bank account**, **Main account**, **Currency**, …), **Additional identification** (**SWIFT code**, **Company ID**, …). **Save** without **Main account** → **Field 'Main account' must be filled in.**

### Opened 2026-11-16 (Cash and bank management gap closure pass 3)

- Tab **cc89dc** (locked). Closed flyout **Bank statement reconciliation → Bank accounts** (`BankAccountTableListPage`); reconfirmed payment journal `mi` cross-refs; **`mi` delta +0** — see [cash-and-bank-management-reference.md](cash-and-bank-management-reference.md).

### Opened 2026-11-16 (Cash and bank management pass 2)

- Tab **972e0c**. **TC001** **General** **Currency**; **TC005** **Bank statement** reconciliation workspace; **TC008** validation. **`mi` delta +0** — see [cash-and-bank-management-reference.md](cash-and-bank-management-reference.md).

### Opened 2026-11-16 (Cash and bank management pass 1)

- Flyout **Expand all** captured (**102** leaf labels). Two `mi` pages verified. AR/AP payment paths cross-referenced only.

---

## Module: Budgeting — FNO.xlsx (pass 2, 2026-11-16)

Observed from **Modules → Budgeting** flyout (**Expand all**) and **FNO.xlsx** sheet **Budgeting** (TC001–TC010). Full flyout inventory, `mi` map, FNO alignment, and gaps: [budgeting-reference.md](budgeting-reference.md).

Path prefix: **Modules → Budgeting → …**

### Verified leaves (FNO coverage)

**Workspaces → Budget register entries** → `mi=BudgetTransactions` (flyout click; do not use `BudgetRegisterEntry`). Inquiry leaves **Actual vs. budget** (`BudgetBalancesActualsByFocus`), **Budget control statistics** (`BudgetControlStatisticsByDimension`), **Budget account entries** (`BudgetTransactionInquiry`), and **Draft budget register entries** (`BudgetTransactionDraft`) verified pass 3. Cross-module TC006 uses **General journals** (`LedgerJournalTable`); TC007 uses **All purchase orders** (`PurchTable`).

### Opened 2026-11-16 (Budgeting pass 2)

- Full flyout inventory (Workspaces, Inquiries, Periodic, Setup).
- `BudgetTransactions` list; **New** / **Revert** / **Delete** on tour draft only. Inquiry **OK**, update-balances batch, and PO budget check not run.

### Gap-closure pass 2026-11-16 (Budgeting mapping-gaps)

- Tab **3a57a3**; `BudgetTransactions` list columns and draft **HSUS-000006** reconfirmed. Four **Budgeting** rows remain in `artifacts/intake/mapping-gaps.xlsx` (see [budgeting-reference.md](budgeting-reference.md) § Gap-closure pass 2026-11-16).

---

## Module: Project management and accounting — FNO.xlsx (pass 1–2, 2026-11-16)

Observed from **Modules → Project management and accounting** flyout (**Expand all**) and **FNO.xlsx** sheet **Project Mgmt and Accounting** (TC001–TC014). Full flyout inventory, `mi` map, FNO alignment, and gaps: [project-management-and-accounting-reference.md](project-management-and-accounting-reference.md).

Path prefix: **Modules → Project management and accounting → …**

### Verified leaves (FNO coverage)

| Menu item | Verified `mi` | Page caption |
| --- | --- | --- |
| Project quotations | SalesQuotationsListPage_Proj | Project quotations |
| Project contracts | ProjProjectContractsListPage | Project contracts |
| All projects | ProjTable | Projects |
| Project invoice proposals | ProjInvoiceProposalListPage | Project invoice proposals |
| Project groups | ProjGroup | Project groups |

**Flyout leaf count (pass 2):** 227. Pass 4 verified **ProjGroup** and **ProjInvoiceProposalListPage**. **All project forecasts** and flyout **Journals → Hour/Expense/Item/Fee** `mi` values remain open. FNO journal post paths from a project (**Manage**) were not opened.

### All projects (`ProjTable`)

- Menu: **Projects → All projects**.
- Browser title: **Projects**. Region **Projects:**.
- Commands seen (pass 1): **Edit**, **New**, **Delete**, **Search for an action**; action-pane groups **Project**, **Plan**, **Manage**, **Control** (nested commands not expanded).
- Quick-filter labels: **Project ID**, **Project name**, **Legal entity**, **Project contract ID**, **Project type**.

### Opened 2026-11-16 (Project management and accounting pass 2)

- Flyout **Expand all** on a dedicated locked tab; **227** leaf labels.
- Flyout opens verified: **Project quotations**, **Project contracts**. No save, no journal post.
- Remaining FNO leaves and project-level journals — see reference gap table.

### Opened 2026-11-16 (Project management and accounting pass 3)

- Locked HSUS tab; PMA flyout reopened; target leaf clicks for TC004–TC014 **not** completed — shared browser hijacked to other modules / wrong PMA setup page (`ProjValTableProjCategory`).
- Verified `mi` count unchanged (**3**). TC verified-`mi` coverage **4/14**. See reference § pass 3.

### Opened 2026-11-16 (Project management and accounting gap-closure)

- Tab **d7aaf6** (dedicated HSUS). **Create quotation**, **New project contract** (funding message), **New project** slide-in (cancel). **HSUS-000011** **Manage → Expense** → `LedgerjournalTable7`. See [project-management-and-accounting-reference.md](project-management-and-accounting-reference.md) § gap-closure pass.

### Opened 2026-11-16 (Project management and accounting pass 4)

- **~8 min** idle before lock; tab `5a0467`. Flyout: **Project groups** (`ProjGroup`), **Project invoice proposals** (`ProjInvoiceProposalListPage`). **5** distinct verified `mi`; TC verified-`mi` **6/14**. Remaining journals/forecasts blocked when tab jumped to **Unposted timesheets**.

### Opened 2026-11-16 (Project management and accounting pass 1)

- **All projects** (`ProjTable`) list captured. Direct `mi=` URL probes failed; see reference.

---

## Other F&O modules

**Procurement and sourcing** is on the module list. **All purchase orders** did not open on 2026-11-01, so no purchase-order fields are recorded. The company button **Current company is HSUS** did not open a company list in this pass. On later runs, add a new `## Module: …` section and a companion file under this skill folder.

## Process map

Opened leaves record the commands that loaded: view, create (**New**), update (**Edit** / **Save**), delete, validate, post, propose (**Create journal**), transfer, lend, and budget-delete dialog fields. The full table is in [fixed-assets-reference.md](fixed-assets-reference.md). Do not name a command for a leaf that table does not list.

**Lines** on **Fixed asset journal** opened on 2026-11-09. The line columns and commands are in the 2026-11-09 section below. **Open lines in Excel** is on the journal action pane.

## Opened 2026-11-09

Signed-in HSUS session. One dummy fixed asset and one dummy fixed-asset journal were created, used, and deleted. Existing journal **HSUS-000183** was left with description **Fixed Asset Acquisitions**.

- **New** on **Fixed assets** (`mi=AssetTable`). Caption **New Record**. Required fields **Fixed asset group** and **Number**. Group **IT Equip** filled **Number** **ITEQ-000000010** (readonly after that), **Major type** **COMP**, **Location** **HQ_1ST_FL**, **Type** **Tangible**, **Property type** **Fixed asset**, **Quantity** **1.00**, **Unit cost** **0.00**. **Name** **ZZ EXPLORE DUMMY** saved **Search name** **ZZEXPLOREDUMMY**. Fast tabs that loaded: **General**, **Technical information**, **Insurance**, **Location**, **Lease information**, **Report sorting**, **Reference and notes**, **Structure**, **Image**.
- **Books** on that asset. Caption **Books**. List title **ITEQ-000000010 : SLLR**, status **Not yet acquired**, posting layer **Current**. **General** fields: **Book** **SLLR**, **Posting layer**, **Round off depreciation**, **Round off depreciation in reporting currency**, **Migrated asset**, **Allow net book value higher than acquisition costs**, **Allow negative net book value**, **Calculate positive depreciation**, **Status**, **Posting profile** **ALL**, **Acquisition date**, **Acquisition price**, **Acquisition price in reporting currency**, **Acquisition method**, **Disposal date**, **Sales value**, **Replacement date**. **Status** values that loaded: **Not yet acquired**, **Open**, **Suspended**, **Closed**, **Sold**, **Scrapped**. **Depreciation** fields matched the earlier book page, with profile **SL_REMAIN**, method **Straight line life remaining**, year **Calendar**, frequency **Monthly**, service life **5.00**, periods **60**. Other fast tabs: **Lease information**, **Purchase/Sale**, **Financial dimensions**, **Intercompany transfer**.
- **Transfer fixed assets** did not open a form. Messages: **Asset ITEQ-000000010/Book SLLR** and **The following books cannot be transferred because they do not have the correct status. Use the Books page to set the Status to Open or Closed.**
- **Lend** opened caption **Lending** for **ITEQ-000000010 : ZZ EXPLORE DUMMY**. Tabs **Overview** and **Financial dimensions**. Grid columns: **Lending date**, **Loaned to**, **Location**, **Expected return date**, **Actual return date**. Commands **Save**, **New**, **Delete**. **New** added a row with **Lending date** required. That row was not saved.
- **Delete** on the filtered dummy asset opened **You are about to delete a record in Fixed assets. Delete record?** with **Yes** and **No**. **Yes** removed **ITEQ-000000010**. A later filter on **ZZ EXPLORE** showed no rows.
- **Fixed asset journal** (`mi=LedgerJournalTableAssets`). **Show** values **All**, **Not posted**, **Posted**, plus **Show user-created only**. **New** created batch **HSUS-000246**. **Name** lookup accepted **FAAQ**. **Lines** opened the lines page for **HSUS-000246 : FAAQ**. Line commands: **New**, **Delete**, **Voucher** (disabled on the empty-account row), **Financial dimensions**. Tabs **List**, **General**, **Books**, **History**. Columns: **Date**, **Voucher**, **Transaction type**, **Account**, **Financial tags**, **Account name**, **Book**, **Description**, **Debit**, **Credit**, **Currency**, **Debit in reporting currency**, **Credit in reporting currency**, **Reporting currency**, **Offset account type**, **Offset account**, **Offset financial tags**. The new line showed date **11/9/2026**, voucher **FAAQ-000000037**, transaction type **Acquisition**, currency **USD**, offset account type **Ledger**. Footer totals: **Currency** and **Reporting currency**, rows **Voucher** and **Journal**, columns **Debit**, **Credit**, **Balance**. Action pane on the lines page: **Save**, **Post**, **Post in batch**.
- **Post** on that lines page did not open a confirmation dialog. Messages: **Operation canceled: Validating and posting journal** and **No vouchers in the journal can be posted or checked.** The line grid was empty after that.
- **Delete** on journal **HSUS-000246** opened **Delete journal HSUS-000246 completely?** with **Yes** and **No**. **Yes** removed that batch. Existing batch **HSUS-000183** remained.

## Additional detail

Per-menu paths and the process table: [fixed-assets-reference.md](fixed-assets-reference.md).
