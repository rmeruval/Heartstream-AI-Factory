# Accounts receivable — reference (HSUS, 2026-11-16)

Source: **Modules → Accounts receivable** flyout (**Expand all**) and page loads at `https://heartstreamworkshop.operations.dynamics.com/?cmp=HSUS`, mapped to **FNO.xlsx** sheet **Accounts Receivable** (TC001–TC017 and TC019; sheet skips TC018).

Use with `.claude/skills/fno-sitemap-map/SKILL.md`.

Tour rule for passes 1 and 2: list pages and cancelled dialogs only. The 2026-11-16 dummy CRUD pass created customer **C-000118** and a not-posted free text header for that customer. **Post** on that invoice was not completed. After the mapping notes were written, both dummy records were deleted. Workshop posted invoices were left. Sales-order confirm, payment post, credit-limit post, and sales-tax settlement **OK** were not run.

## Navigation path template

`Modules → Accounts receivable → <group> → <menu item>`

Record leaf navigation as: `Click <menu item> under <section>.`

FNO wording **Customers > All Customers** maps to menu **All customers** under **Customers** (page caption **Customers**, `mi=CustTable`).

FNO **Invoices > All Free Text Invoices** maps to **Invoices → All free text invoices** (`CustFreeInvoice`).

FNO **Payments > Customer Payment Journal** maps to **Payments → Customer payment journal** (`LedgerJournalTable_CustPaym`). `mi=LedgerJournalTable6` loaded **Invoice register** with an empty grid (“We didn't find anything to show here.”). Do not use `LedgerJournalTable6` as the customer payment journal.

FNO TC014 and TC015 name **Accounts Payable > Payment Setup**. HSUS Accounts receivable has its own payment-setup pages. Vendor pages stay `VendPaymMode` and `PaymTerm` in [accounts-payable-reference.md](accounts-payable-reference.md).

FNO TC009 leaves Accounts receivable for **Credit and collections → Credit limit adjustments**. FNO TC006 leaves Accounts receivable for **Tax → Settle and post sales tax**.

## Verified menu item (`mi`) map

| Menu item (HSUS path) | `mi` | Browser / region title |
| --- | --- | --- |
| All customers | CustTable | Customers |
| All sales orders | SalesTable | Sales order |
| All free text invoices | CustFreeInvoice | Free text invoice |
| Customer payment journal | LedgerJournalTable_CustPaym | Customer payment journal |
| Free text invoice templates | CustInvoiceTemplate | Free text invoice templates |
| Customer groups | CustGroup | Customer groups |
| Customer reason codes | CustReasons | Customer reason codes |
| Methods of payment (AR) | CustPaymMode | Methods of payment - customers |
| Terms of payment (AR) | CustPaymTerm | Terms of payment |
| Credit limit adjustments | CredManCreditLimitAdjTable | Credit limit adjustments |
| Settle and post sales tax | Action:TaxReport | Dialog **Settle and post sales tax** (parameters; **Cancel** only) |
| Posted sales tax (from **Sales tax** on a free text invoice) | TaxTrans | Posted sales tax |

Add rows when a later tour opens the page and the URL `mi=` parameter loads.

### `mi=` probe that loaded the wrong page (2026-11-16)

| Probe | What loaded |
| --- | --- |
| LedgerJournalTable6 | **Invoice register**. Empty grid. Not the customer payment journal. |

## FNO.xlsx Accounts Receivable — TC alignment (HSUS, 2026-11-16)

| Case | FNO navigation (workbook) | HSUS navigation (`mi`) | Tour notes |
| --- | --- | --- | --- |
| TC001 | Customers > All Customers → New | **Customers → All customers** (`CustTable`) | Dummy pass: **New** → **Create customer** → **Save** created **C-000118 : ZZ EXPLORE DUMMY** (group **50**, **USD**, **Net30**). **Miscellaneous details** trading-partner lookup was empty. Customer **Save** still succeeded. After mapping, that customer was the only marked row and was deleted (**Record deleted successfully**). Filter **Account** **C-000118** then showed no customer. |
| TC002 | Orders > All Sales Orders → New → Confirm / pick / pack / invoice | **Orders → All sales orders** (`SalesTable`) | Partial tour 2026-11-17 (`4f68a6`): filter **SO-000222**; list **Edit** + action search. Dialogs opened **Cancel** only — **Calculate confirmed delivery dates**; **Confirm now** processing (**Cancel** → *Operation canceled: Order confirmation*); **Posting picking list**; **Packing slip posting**; **Posting invoice**. No **OK** post. |
| TC003, TC005, TC010, TC012, TC019 | Invoices > All Free Text Invoices | **Invoices → All free text invoices** (`CustFreeInvoice`) | Pass 2 opened posted **HSUS-000001**. Dummy pass: **New** for **C-000118** after hold **No** resolved the name **ZZ EXPLORE DUMMY** with no stopped warning. Line **Save** reported **Field 'Main account' must be filled in.** and **Record saved successfully**. List row **Invoice** **Not posted**, customer **C-000118**, date **11/16/2026**. **Post** was not completed. After mapping, only that row was marked and it was deleted (**Record deleted successfully**). Posted rows from **HSUS-000001** stayed. |
| TC004 | Payments > Customer Payment Journal → Lines → Settle transactions | **Payments → Customer payment journal** (`LedgerJournalTable_CustPaym`) | **Lines** opens **Customer payments**. **Settle transactions** stayed disabled on the empty not-posted journal and on posted **HSUS-000004**. |
| TC006 | Tax → Declarations > Sales Tax > Settle and Post Sales Tax | **Tax** flyout **Settle and post sales tax** (`Action:TaxReport`) | Parameter dialog recorded in pass 1. **OK** was not used. |
| TC007, TC008, TC013 | All Customers → customer form | `CustTable` detail | Pass 2 recorded the hold list on **ACC-US-001**. Dummy pass on **C-000118**: hold **All** then **Save** (**Record saved successfully**). A new free text invoice then showed **Customer C-000118 is stopped for All.** Hold set back to **No** and **Save** (**Record saved successfully**). A later new invoice accepted **C-000118** with no stopped warning. **Sales tax group** lookup on the customer still returned no values. |
| TC009 | Credit and Collections > Credit Limit Adjustments | **Credit and collections → Credit limit adjustments → Credit limit adjustments** (`CredManCreditLimitAdjTable`) | **New** created empty **HSUS-000001** (**Credit limit**, **Not submitted**). **Lines** opened. The empty journal was then deleted. **Post** was not clicked. |
| TC011 | Invoices > Recurring Invoices > Free Text Invoice Templates | **Invoices → Recurring invoices → Free text invoice templates** (`CustInvoiceTemplate`) | List and fast-tab labels recorded. **New** template was not saved. |
| TC014 | Accounts Payable > Payment Setup > Methods of Payment | AR **Payments setup → Methods of payment** (`CustPaymMode`) | AR page loaded. FNO’s vendor page remains `VendPaymMode`. |
| TC015 | Accounts Payable > Payment Setup > Terms of Payment | AR **Payments setup → Terms of payment** (`CustPaymTerm`) | AR page loaded. FNO’s vendor page remains `PaymTerm`. |
| TC016 | Setup > Customer Groups | **Setup → Customer groups** (`CustGroup`) | List recorded. **New** was not saved. |
| TC017 | Setup > Customer Reason Codes | **Setup → Customer reason codes** (`CustReasons`) | List recorded. Page briefly showed “Please wait. We're processing your request.” **New** was not saved. |

## Full leaf list by group (Accounts receivable flyout, 2026-11-16)

Labels from **Accounts receivable** after **Expand all**. `mi` blank unless the verified map above lists it.

### Workspaces

Customer invoicing, Customer payments

### Customers

All customers, Customers on hold, Customers past due, Customer unmerge

### Orders

All sales orders, Failed soft reservation center, Create sales order, Shipped but not invoiced sales orders, All fulfilled orders, All partially picked orders, Intercompany orders, All return orders, Sales agreements

### Invoices

Optimized free text invoices, All free text invoices, Free text invoices assigned to me, Open customer invoices, Customer invoices due today, Customer invoices past due, Batch invoicing, Simulate invoice, Invoice, Invoice journal post, Free text invoice

**Recurring invoices:** Post recurring invoices, Generate recurring invoices, Free text invoice templates

### Payments

Customer payment journal, Payment journals assigned to me, Payment transfers

**Bill of exchange:** Draw bill of exchange journal, Protest bill of exchange journal, Redraw bill of exchange journal, Remittance journal, Settle bill of exchange journal

**Netting:** Customer and vendor balance netting, Netting agreements, Netting rules, Process automations, Automatic netting

### Periodic tasks

Foreign currency revaluation, Foreign currency revaluation automation, Customer to ledger reconciliation, Customer account statement, Create prenotes, Reimbursement, Synchronize orders, Submit proposed customer changes, Customer marked transaction details, All marked transaction details, Calculate period charge, Synchronize order templates, Automatic netting

### Inquiries and reports

Credit card history, Credit card issues, Gift card invoice, Commission transaction list report, History by transaction report, Open transactions report, Sales tax specification report, Transactions report, COD outstanding

**Customers:** Customer account statement, Customer auditor, Customer base data, Customer report, Customer to ledger reconciliation, Reimbursement, Customer turnover, Internal account statement

**Orders:** Backorder lines, Ledger posting for sales orders, Order lines not invoiced report

**Invoices:** Invoice history, Invoice journal, Customer invoice journal report, Customer invoice transactions report, Invoice specification report, Invoice turnover report, Shipped not invoiced report

**Payments:** Bill of exchange journal, Bill of exchange report, Bill of exchange statistics, Customer postdated checks, Payment fee, Customer posted payment journal report

**Gift reports:** Open, Redeemed, Issued, Voided

**Clean up:** Archive credit card authorization data

### Setup

Accounts receivable parameters, Accounts receivable workflows, Customer groups, Customer posting profiles, Customer reason codes, Customer write-off reason codes, Electronic document property types, Electronic signature certificates, Trade agreement journals, Sales agreement classifications, Invoice origin codes, Billing classifications, Billing codes, Billing code custom fields, Trading partner codes, Set up calculation for invoice issue due date

**Forms:** Form notes, Form setup, Form sorting

**Advanced notes:** Customers advanced notes groups, Customers advanced notes setup

### Charges setup

Auto charges, Charges code, Customer charge groups, Delivery charges groups, Item charge groups, Period charge rule

### Payments setup

Methods of payment, Payment days, Payment schedules, Terms of payment, Cash discounts, Payment fee, Payment services, Payment calendar, Payment calendar configuration, Payment ID, Payment format code sets

## Credit and collections flyout (Expand all, 2026-11-16)

Opened while **Credit limit adjustments** (`CredManCreditLimitAdjTable`) was the current page. Only **Credit limit adjustments** was loaded. Other leaves below are labels only.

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

## Process map (opened leaves)

| Leaf | `mi` | Commands / fields observed |
| --- | --- | --- |
| All customers | CustTable | **Edit**, **New**, **Delete**. **Standard view**. **Search by** **Telephone** / **Email address**. Columns **Account**, **Name**, **Invoice account**, **Customer group**, **Currency**, **Telephone**, **Extension**, **Is merged**. Related information: **Primary address**, **Recent activity**, **Relationships**, **Statistics**, **Credit statistics**, **Contacts**, **Recurring invoice template**, **Classification balances**, **Insurance and guarantees**. **More** groups seen: **Customer**, **Sell**, **Invoice**, **Collect**, **Projects**, **Service**, **Market**, **Commerce**, **General**, **Credit management**, **Recurring contract billing**, **Options**. Customer submenu names: **Accounts**, **Transactions**, **Balance**, **Forecast**, **Set up**, **Attachments**, **Catalogs**, **Customer service**, **Registration**, **Properties**, **Rebate management**. Sample accounts: **ACC0001**, **ACC0003**, **ACC0004**, **ACC-US-001**, **ACC-US-003**, **ACC-US-006**, **ACC-US-007**, **ACC-US-008**, **ACC-US-201**, **C-000104**, **C-000110**. |
| Create customer (dialog) | CustTable | **New** on the list. Info: “Customer account number will be delayed or copied from another company when a customer group number sequence is used or a global number sequence is used for account number in AR parameter page.” Fields: **Customer account**, **Type**, **Name**, **Customer group**, **Currency**, **Terms of payment**, **Delivery terms**, **Mode of delivery**, **Sales tax group**, **Tax exempt number**, **Source code**. Address: **Country/region**, **ZIP/postal code**, **Street**, **Building complement**, **Post box**, **City**, **State**, **District**, **County**, **Address books**. Contact: **Phone**, **Extension**, **Fax**, **Email address**. Buttons **Save**, **Save and open**, **Cancel**. Tour used **Cancel**. |
| All sales orders | SalesTable | Columns: **Sales order**, **Source**, **Customer account**, **Invoice account**, **Customer name**, **Order type**, **Continuity order**, **Status**, **Currency**, **Confirmed receipt date**, **Confirmed ship date**, **Mode of delivery**, **Delivery terms**, **Sales agreement**, **Quality order status**, **Do not process**, **Hold**. Action groups: **Sales order**, **Service order**, **Purchase order**, **Direct delivery**, **Cancel**, **Payments**, **From all**, **From journal**, **Totals**, **Detailed status**, **Billing information**, **Order credit**, **Sales order recap**, **Order holds**, **Notes**, **Email notification log**, **Sell**, **Manage**, **Pick and pack**, **Invoice**, **Commerce**, **General**, **Warehouse**, **Transportation**, **Credit management**, **Options**. |
| Create sales order (dialog) | SalesTable | **New**. Toast **New record created**. Dialog text included **SO-000261**. Sections: **Customer** (**Customer account**, **One-time customer** **No**, **Search by**, **Search for**, **Name**, **Contact**), **ADDRESS** (**Delivery name**, **Address**, **Delivery address**), **General**, **Delivery**, **Administration**. Buttons **OK**, **Cancel**. Tour used **Cancel**. **SO-000261** was not in the grid afterward. |
| All free text invoices | CustFreeInvoice | Filters: **Invoice number**; **Status** **All** / **Not posted** / **Posted**; **Invoice date** **30 Days** / **60 Days** / **90 Days** / **Custom**. Columns: **Invoice**, **Customer account**, **Invoice account**, **Name**, **Address**, **One-time customer**, **Date**, **Currency**, **Accounting status**, **Posted**, **Recurring invoices**, **Workflow status**. Example posted row **HSUS-000001**, customer **ACC-US-201**, accounting status **Completed**, workflow **None**. Action pane: **Edit**, **New**, **Delete**, **Post**, **Totals**, **Charges**, **Sales tax**, **Notes and attachments**, **Invoice**, **Payment journal**, **New from template**, **Payment schedule**, **Payment format**, **Settle open transactions**, **Invoice journal**, **Cash flow**, **View**, **Send**, **Print**, **Credit invoicing**, **Attach credit to deduction**, **Detach credit from deduction**, **Print management**, **Accounting**, **Options**. |
| Customer payment journal | LedgerJournalTable_CustPaym | **Show**, **Show user-created only**. Tabs **List**, **General**, **Setup**, **Blocking**, **Financial dimensions**, **History**, **Financial tags**. Columns **Journal batch number**, **Name**, **Description**, **Posted**, **Posted on**, **Log**, **In use**, **In use by**, **Modified by**, **Rejected by**. Commands **Save**, **New**, **Delete**, **Enter customer payments**, **Lines**, **Validate**, **Post**, **Approval**, **Inquiries**, **Print**, **Unlock this journal**, **Options**. |
| Free text invoice templates | CustInvoiceTemplate | **Edit**, **New**, **Delete**, **Copy**, **Charges**, **Assigned customers**, **Options**. Sections **General**, **Payment**, **Financial dimensions**, **Financial tags**, **Invoice lines**. Labels: **Template name**, **Description**, **Language** **en-US**, **Recipient**, **Posting profile**, **Total charges**, **Sales tax group**, **Item sales tax group**, **Delivery terms**, **Payment**, **Currency** **USD**. |
| Customer groups | CustGroup | **Edit**, **New**, **Delete**. Columns **Customer group**, **Description**, **Terms of payment**, **Time between invoice due date and payment date**, **Payment ID type**, **Default tax group**, **Prices include sales tax**, **Default write-off reason**, **Customer account number sequence**, **Accounting currency exchange rate type**, **Reporting currency exchange rate type**. |
| Customer reason codes | CustReasons | **Edit**, **New**, **Delete**. Columns **Reason code**, **Default comment**, **Customer**. |
| Methods of payment - customers | CustPaymMode | **Edit**, **New**, **Delete**. Example method **ACH**. Fields **Method of payment**, **Period**, **Description**, **Grace period**, **Payment status**, **Payment type**. **General**. **FILE**: **Last file No.**, **Today**, **Date**. **POSTING**: **Account type**, **Payment account**, **Bridging posting**, **Bridging account by bank account**, **Bridging account**, **Bank transaction type**. **SEPA**: **Require mandate**. **BILL OF EXCHANGE**: **Type of draft**. **PAYMENT CODES**: **Category purpose**, **Charge bearer**, **Local instrument**, **Service level**. **ELECTRONIC PAYMENT PROCESSING**: **Direct debit**. Fast tabs **File formats**, **Payment control**, **Payment attributes**. |
| Terms of payment | CustPaymTerm | **Edit**, **New**, **Delete**. Example row **12 Months Plan**. **Setup**: **Payment method** **Cash payment**, **Months**, **Days**, **Payment schedule**, **Payment day**, **Cutoff day**, **Default terms of payment**, **Due date update**, **Cash**, **Other**. |
| Credit limit adjustments | CredManCreditLimitAdjTable | **Edit**, **New**, **Delete**. **Show** **All** / **Not posted** / **Posted** (page opened on **Not posted**). Columns **Credit limit adjustment number**, **Credit limit adjustment type**, **Description**, **Posted**, **Approval status**. Grid text: “We didn't find anything to show here.” |
| Settle and post sales tax | Action:TaxReport | Dialog **Settle and post sales tax**, section **Parameters**. Fields **Settlement period**, **From date**, **Transaction date**, **Sales tax payment version**, **Print report** **No**. Info text: “You can enable batch mode on tax periods. Go to Tax > Indirect taxes > Sales tax > Sales tax settlement period, enable parameter Use batch processing for sales tax settlement.” Buttons **OK**, **Cancel**. Tour used **Cancel**. |

## Opened 2026-11-16 (Accounts receivable gap closure)

Dedicated locked HSUS tab **7b583c** (`?cmp=HSUS`). Flyout navigation not re-inventoried; direct `mi=` URLs for TC gap checks only. **Post**, tax settlement **OK**, and sales-order confirm were not run.

### Dummy customer **HS-MAP-FNO-20261116** (TC001 naming)

**Customers** (`CustTable`) **New** opened **Create customer** with prefilled account **C-000124**. **Organization**, **Name** **HS-MAP-FNO-20261116**, **Customer group** **50**, **USD**. **Save** not completed — shared session jumped to **Fixed assets** (`AssetTable`). Filter on **C-000124** / **HS-MAP-FNO-20261116** showed no saved customer afterward.

### TC019 — blank customer **Save** (`CustFreeInvoice`)

**New** on **All free text invoices**, **Save** without customer. Message bar (combined): **Field 'Customer account' must be filled in.**; **Field 'Language' must be filled in.**; **Field 'Date' must be filled in.**; **Field 'Invoice account' must be filled in.**; **Field 'Group' must be filled in.**; **Field 'Currency' must be filled in.** Header left with **Back** (not posted).

### TC016 — customer group **New** (`CustGroup`)

**New** on **Customer groups** opens an in-grid new row using the same columns as the list (**Customer group**, **Description**, **Terms of payment**, …). **Save** not run.

### Already mapped (rows removed from `mapping-gaps.xlsx`)

- **Create sales order** dialog — pass 1 (**Cancel** on provisional **SO-000261**).
- **`LedgerJournalTable6` probe** — use **`LedgerJournalTable_CustPaym`** from the flyout.
- **Free text invoice templates** / **customer reason codes** — list `mi` and columns in process map; **New** is in-grid or same fields as list.

## Gaps still open after pass 2

| FNO behavior | Why it is still open |
| --- | --- |
| TC002 run **Confirm now**, **Generate picking list**, **Post packing slip**, or **Invoice** | **CLOSED** partial tour 2026-11-17 (`4f68a6`) — parameter/posting dialogs for **SO-000222** opened **Cancel** only (see **Sales order commands** partial-tour block below). |
| TC003 / TC010 **Post** | **Post** was not completed. Line **Save** showed **Field 'Main account' must be filled in.** **Show valid** returned no row for **401100**. **Show all** value **110110** (**Bank Account - USD**) stayed on the line and did not clear that message. Amount stayed **0.00**. The not-posted **C-000118** header was deleted after the mapping write. |
| TC004 **Settle transactions** dialog | The command is on **Customer payments**. It was disabled on empty not-posted **HSUS-000273** and on posted **HSUS-000004**. No settlement line was created. |
| TC006 settlement **OK** | **CLOSED** unrestricted pass 2026-11-16 (`4f68a6`): **Action:TaxReport** — **OK** → infolog *Settlement period does not exist.* |
| TC008 / TC013 change the hold value to **All** or **No** and save | Closed on dummy customer **C-000118**. Hold **All** warning: **Customer C-000118 is stopped for All.** Hold returned to **No**. A later new invoice accepted the account with no stopped warning. |
| TC009 **Post** a credit limit adjustment | **CLOSED** unrestricted pass 2026-11-16 (`4f68a6`): **CredManCreditLimitAdjTable** — **New** **HSUS-000002**, description **HS-MAP-FNO-20261116**. Action search **Post** on header (no lines). |
| TC011 / TC016 / TC017 **New** (setup) | List pages and columns are mapped. **New** on **CustGroup** opens an in-grid row; **CustReasons** and **CustInvoiceTemplate** use the same field set as the list. **Save** not run on gap-closure pass. |
| TC019 save message when customer account is blank | Closed gap-closure pass **2026-11-16**: **New** then **Save** on an empty header shows **Field 'Customer account' must be filled in.** and also **Field 'Language' must be filled in.**, **Field 'Date' must be filled in.**, **Field 'Invoice account' must be filled in.**, **Field 'Group' must be filled in.**, **Field 'Currency' must be filled in.** |
## Opened 2026-11-16 (Accounts receivable pass 2)

HSUS second pass for the pass 1 gap list. No customer save, no free-text post, no payment post, no sales-order confirm, and no sales-tax **OK**.

### Customer detail (`CustTable`, TC001, TC007, TC008, TC013)

1. **Customers → All customers**. The **Account** cell is a hyperlink (`title` includes **Click to follow link**). Enter on **ACC-US-001** opens the customer form. Caption **ACC-US-001 : Gulf Coast Emergency Care System**. URL stays `CustTable`.
2. Form fast tabs include **Summary by Copilot**, **General**, **Addresses**, **Contact information**, **Miscellaneous details**, **Sales demographics**, **Credit and collections**, **Sales order defaults**, **Payment defaults**, **Financial dimensions**, **Warehouse**, **Invoice and delivery**, **Transportation**, **Direct debit mandates**, **Commerce**.
3. **Miscellaneous details** includes **One-time customer**, **Statistics group**, **Account statement**, **Customer self-service** (**History available**), **Government identification** (**ID number**, **Country/region**, **State**), **Remittance** (**Vendor account**), **Automatic notification and cancellation exempt**, **Federal attributes** (**Federal/Non-Federal indicator**, **Trading partner code**, **Agency location code**, **1099-C indicator**), **Comments**, **Intercompany**, **Certificate of analysis**.
4. **Credit and collections** field label is **Confirmation, delivery and invoicing on hold**. On **ACC-US-001** the value is **No**. List values present in the control: **No**, **Invoice**, **All**, **Payment**, **Requisition**, **Never**, **Purchase order**. Other labels on that fast tab include **Credit rating**, **Mandatory credit limit**, **Unlimited credit limit**, **Exclude from credit management**, **Credit management group**, **Credit limit**, **Credit limit in customer's currency (USD)**, **Insurance and guarantees**, **Total credit limit**, **Credit limit expiration date**, **Account status**, **Collections contact**, **Default write-off reason**.
5. **Invoice and delivery** section **Sales tax**: **Sales tax group**, **Tax exempt number**, **Prices include sales tax**. On **ACC-US-001**, **Sales tax group** and **Tax exempt number** were blank and **Prices include sales tax** was **No**. Section **Delivery** includes **Delivery terms** and **Mode of delivery**. Section **Invoice** includes **Invoice account**.

### Free text invoice (`CustFreeInvoice`, TC003, TC005, TC010, TC012, TC019)

Opened posted **HSUS-000001** (**ACC-US-201**, **North Medical Provider**, date **10/22/2026**, **Accounting status** **Completed**, **Posted** **Yes**, **Currency** **USD**, **Posting profile** **GEN**).

- Views **Lines** and **Header**.
- Header fast tabs: **General**, **Customer**, **Address**, **Contact**, **Recent activity**, **Statistics**, **Payment**, **Financial dimensions**, **Foreign trade**, **Financial tags**.
- **General** groups include **Invoice** (**Date**, **Payment terms base date**, **Due**, **Cash discount date**, **Invoice origin**), **Currency**, **Reporting currency** (**Exchange rate** **1.000000000000**), **Posting**, **Sales tax** (**Sales tax group**, **Item sales tax group**, **Prices include sales tax**, **Tax exempt number**), **Document** (**Document date**, **Reason code**, **Reason comment**), **Delivery** (**Delivery terms**).
- **Financial dimensions** captions on this invoice: **BusinessUnit**, **CostCenter**, **Department**, **ItemGroup**, **Project**, each with **value** and **description**. Values were blank. No **Trading partner** control was on this header.
- Line grid columns: **Description**, **Main account**, **Sales tax group**, **Item sales tax group**, **Deferred**, **Quantity**, **Unit price**, **Amount**. Sample line: **Main account** **401100**, **Quantity** **-1.00**, **Unit price** **600.00**, **Amount** **-600.00**.
- **Line details** tabs: **General**, **Reasons**, **Foreign trade**, **Financial dimensions line**, **Billing schedule**, **Financial tags**.
- **Sales tax** opens **Posted sales tax** (`mi=TaxTrans`) for **HSUS-000001 : ACC-US-201**. Tabs **Overview**, **General**, **Amount**, **History**. Columns **Voucher**, **Date**, **Source**, **Sales tax code**, **Sales tax direction**, **Transaction currency**, **Amount origin**, **Calculated sales tax amount**, **Actual sales tax amount**. This invoice showed “We didn't find anything to show here.” **Total actual sales tax amount**. Button **Close**. Command **View accounting**.
- **Totals** shows **Customer** (**Credit limit**, **Credit available**) and **Totals** (**Line discount**, **Subtotal amount**, **Total discount**, **Total charges**, **Sales tax**, **Round-off**, **Invoice amount**, **Cash discount**), plus **Exchange rate** and **USD**. Button **Close**.
- **Credit invoicing** dialog fields: **Original invoice**, **Reason code**, **Reason comment**. Buttons **OK**, **Cancel**. Tour used **Cancel**.
- **New from template** dialog fields: **Template**, **Customer account**, and **Create invoice by using the default values from** with **Free text invoice template** and **Customer account**. Button **OK**. Tour closed the dialog without **OK**.
- **New** opens a free text invoice whose required controls are **Customer account**, **Invoice account**, **Invoice date**, and **Currency**. **Save** was not used. After leaving the form, **Status** **Not posted** showed “We didn't find anything to show here.”

### Customer payment lines (`LedgerJournalTable_CustPaym`, TC004)

- Not-posted batch **HSUS-000273** / **CustPay** / **Customer Payment**. **Lines** opens **Customer payments** (region **Customer payments HSUS-000273 : CustPay**). The line grid was empty. **Settle transactions** was disabled.
- **Show** **Posted** lists **HSUS-000004**, **HSUS-000198**, **HSUS-000204** (posted checked).
- **Lines** on **HSUS-000004 : CustPay** uses the same line page. Observed line values include voucher **HSUS-140000000**, account **hsus**, offset account **BOA**. **Settle transactions** (`LedgerJournalTransCustPaym_3_ButtonSettlement`) was disabled. Also on the line page: **Settle invoice lines**, **New**, **Delete**, tabs **List**, **General**, **Payment fee**, **Bank**, **History**, **Payment**. Header **More** on the lines page includes **Payment proposal**.
- **Unrestricted pass 2026-11-16 (`4f68a6`) — TC004 Post:** Action search **Post** → **Simulate posting Validate**, **Post**, **Post and transfer Post**, **Posted transactions by journal Print**. On posted batch **HSUS-000004**, header **Validate** and **Post** are **disabled**. New batch **HSUS-000290**: set journal **Name** with lookup **Open** → select **CustPay** row → **Enter** (typing **CustPay** without lookup leaves **Field 'Name' must be filled in.** on **Save**/**Post**).

### Sales order commands (`SalesTable`, TC002) — partial tour 2026-11-17 (`4f68a6`)

Filter **SO-000222** (GreenCare, **C-000114**, Open order). List **Edit** + action search. Dialogs (**Cancel** only):

- **Sell → Calculate confirmed delivery dates** — latest confirmed ship date, overwrite setup, delivery date control, update options, records to include, run in background.
- **Confirm now** — processing **Order confirmation**; **Cancel** → infolog *Operation canceled: Order confirmation*.
- **Generate picking list** — **Posting picking list** (Overview: Update, sales order, site, name, currency, customer packing slip number; Lines: item **HS-CAB-1000**, warehouse, quantities, net amount).
- **Post packing slip** — **Packing slip posting** (Overview + Lines grids; **OK**/**Cancel**/**Batch**).
- **Invoice** — **Posting invoice** (Overview: packing slip, update invoice; Lines: ship date, item, warehouse, net amount; **Select packing slip**).

Prior pass 2 (menu labels only):

Opened **SO-000222 : GreenCare Medical Center** (Lines / Header). Commands under the action pane, not run:

- **Sell**: **Confirmed delivery dates**, **Confirm sales order**, **Pro forma confirmation**, **Confirm now**, **Sales order confirmation**, **Quotation confirmation**.
- **Pick and pack**: **Generate picking list**, **Picking list registration**, **Post packing slip**, **Pro forma packing slip**, **Picking list**, **Packing slip**. An intercompany picking-list command is also on this menu.
- **Invoice**: **Invoice**, **Pro forma invoice**, and a journal **Invoice** command.

### Credit limit adjustment lines (`CredManCreditLimitAdjTable`, TC009)

**New** on the empty **Not posted** list created **HSUS-000001**, type **Credit limit**, **Approval status** **Not submitted**, description blank. Toast **New record created**. **Lines** opens **Credit limit adjustment HSUS-000001**. Commands **Save**, **Post**, **Generate**, **Add customer adjustment**, **Add credit group adjustment**, **Remove**. Tabs **List**, **General**. Columns **Customer account**, **Customer credit group**, **Name**, **Credit limit**, **New credit limit**, **Expiration date**. No line was added and **Post** was not clicked. The empty journal was deleted from the list (**Yes** on “You are about to delete a record in Credit limit adjustment journal table. Delete record?”). The **Not posted** list was empty again.

## Opened 2026-11-16 (Accounts receivable pass 1)

- Accounts receivable flyout **Expand all** captured.
- Verified `mi` for the FNO list and setup leaves above, plus **Credit limit adjustments** and the **Settle and post sales tax** parameter dialog.
- **Create customer** and **Create sales order** cancelled.
- Customer detail, free-text dialogs, payment **Lines**, and credit-limit **Lines** were filled in pass 2.

## Opened 2026-11-16 (Accounts receivable dummy CRUD)

HSUS dummy records for the FNO Accounts Receivable actions that name **New**, **Save**, **Edit**, and the hold change. **Post** was not completed.

### Customer create (TC001)

**Customers → All customers** → **New** opened **Create customer**. Type **Organization**. Name **ZZ EXPLORE DUMMY**. Customer group **50** (already on **ACC-US-001**). Currency **USD**. Group defaulted **Terms of payment** to **Net30**. Country/region on the dialog was **IND**. Customer account was blank (number sequence). Info text: “Customer account number will be delayed or copied from another company when a customer group number sequence is used or a global number sequence is used for account number in AR parameter page.” **Save** is `DirPartyQuickCreateForm_2_OKButton`. **Save and open** is the split button beside it and opens **Sales quotation**, **Project quotation**, **Sales order**. The pass clicked **Save**. Form title **C-000118 : ZZ EXPLORE DUMMY**. Search name **ZZ EXPLORE DUMMY**. Customer since **11/16/2026**. Language **en-US**. The account was on the filtered customer list until it was deleted after the mapping write.

**Miscellaneous details** opened. **Trading partner code** lookup text: “We didn't find anything to show here.” **Payment ID type** is marked required. Customer **Save** still returned **Record saved successfully** without those values.

### Hold (TC008, TC013)

On **C-000118**, **Confirmation, delivery and invoicing on hold** was set from **No** to **All** and **Save** returned **Record saved successfully**. **New** free text invoice, customer **C-000118**, then Tab. Message bar: **Customer C-000118 is stopped for All.** Customer account stayed invalid, name blank, no invoice number. The invoice was not saved. A list row whose **Invoice** column read **Not posted** was deleted (**deleted successfully**). Posted invoices starting at **HSUS-000001** remained.

Hold was set back to **No**. A second **Save** returned **Record saved successfully**.

### Free text invoice after hold is No (TC003, TC013)

**New** on **All free text invoices**. Customer **C-000118** resolved to name **ZZ EXPLORE DUMMY**, invoice account **C-000118**, date **11/16/2026**, due **12/16/2026**, currency **USD**, terms **Net30**, accounting status **In process**. No stopped-for-All message. **Add line** became enabled.

Line description **ZZ EXPLORE**, quantity **1.00**, unit price **10.00**. Main account lookup with **Show valid** had no row for **401100** (“Lookup has no current data with filter 401100 entered and Show valid selected.”). **Show all** listed **110110** **Bank Account - USD**, **110111** **New bank account**, **110115** **Bank Account - CAD**, **110120** **Bank Account - CNY**, **110130** **Bank Account - EUR**, **110140** **Bank Account - DKK**. The line was set to **110110**. Amount stayed **0.00**.

**Save** message bar: **Field 'Main account' must be filled in.** The same page text also included **Record saved successfully**. Invoice number on the header stayed blank.

The list then showed a row: **Invoice** **Not posted**, customer **C-000118**, name **ZZ EXPLORE DUMMY**, date **11/16/2026**, currency **USD**, accounting status **In process**, **Posted** unchecked. **Post** is on that list action pane. **Post** was not completed. An earlier delete prompt (“You are about to delete a record in Customer free text invoice. Delete record?”) was answered **No** while the line was still being filled.

### Deleted after the mapping write

On **All free text invoices**, only the **Not posted** / **C-000118** row was marked. Posted rows from **HSUS-000001** were not marked. **Delete** opened **Are you sure you want to delete all marked records?** **Yes** returned **Record deleted successfully**. The page no longer showed **C-000118**.

On **Customers**, filter **Account** **C-000118** showed only **ZZ EXPLORE DUMMY**. That row was the only marked row. **Delete** opened the same confirmation. **Yes** returned **Record deleted successfully**. The filtered list no longer showed **C-000118** or **ZZ EXPLORE DUMMY**. No sales order, payment journal, template, method of payment, terms of payment, customer group, or reason code had been saved for this name.
