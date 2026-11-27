# Accounts payable — reference (HSUS, 2026-11-13)

Source: **Modules → Accounts payable** flyout (**Expand all**) and page loads at `https://heartstreamworkshop.operations.dynamics.com/?cmp=HSUS`, mapped to **FNO.xlsx** sheet **Accounts Payable** (TC001–TC013, TC016–TC020; sheet skips TC014–TC015).

Use with `.cursor/skills/fno-sitemap-map/SKILL.md`.

**General ledger** open gaps (Print, posted reverse, periodic retrieve, accruals placement, FC history, posted-by-journal `mi`) stay in [general-ledger-reference.md](general-ledger-reference.md) § partial dialogs pass 3 — not re-opened on this AP pass.

## Navigation path template

`Modules → Accounts payable → <group> → <menu item>`

Record leaf navigation as: `Click <menu item> under <section>.`

FNO wording **Vendors > All Vendors** maps to menu **All vendors** under **Vendors** (page caption **Vendors**, `mi=VendTable`).

FNO **Open Methods of Payment** / **Open Terms of Payment** without a folder maps to **Setup → Payment setup → …** in the HSUS flyout.

## Verified menu item (`mi`) map

| Menu item (HSUS flyout path) | `mi` | Browser / region title |
| --- | --- | --- |
| All vendors | VendTable | Vendors |
| Vendor groups | VendGroup | Vendor groups |
| All purchase orders | PurchTable | Purchase order |
| Invoice journal | LedgerJournalTable9 | Invoice journal |
| Vendor payment journal | LedgerJournalTable5 | Vendor payment journal |
| Methods of payment | VendPaymMode | Methods of payment - vendors |
| Terms of payment | PaymTerm | Terms of payment |
| Vendor aging report | Output:VendAgingBalance | Dialog **Vendor aging report** (report parameters; flyout **Inquiries and reports → Vendor aging report** loads same `mi`) |

Cross-reference: **Invoice journal** lines detail is also recorded under GL pass 2 in [general-ledger-reference.md](general-ledger-reference.md) (`LedgerJournalTable9`, example **HSUS-000255** : **APInvoice**).

Add rows when a later tour opens the page and the URL `mi=` parameter loads (not a “menu item does not exist” error).

### `mi=` probes that did not load (2026-11-13)

Direct URLs returned **The menu item with name … does not exist**, **could not be opened**, or **No object specified on menu item …**: `VendPaymModeTable`, `CustPaymModeTable`, `PaymMode`, `VendAgingReport`, `CustVendAgingBalance`, `VendAgingBalance`, and other unverified guesses. Close the error dialog with **Close** before the next navigation. **Vendor aging report** loads as `mi=Output:VendAgingBalance` (pass 2); do not guess `VendAgingBalance` as a display menu name.

## FNO.xlsx Accounts Payable — TC alignment (HSUS, 2026-11-13 pass 1)

| Case | FNO navigation (workbook) | HSUS navigation (`mi`) | Tour notes (pass 1) |
| --- | --- | --- | --- |
| TC001 | Vendors > All Vendors | **Vendors → All vendors** (`VendTable`) | List: **New**, **Edit**, **Delete**; columns **Vendor account**, **Name**, **Vendor hold**, **Group**, **Currency**; **On hold**, **Contacts**, **Bank accounts** on action pane |
| TC002 | Purchase Orders > All Purchase Orders | **Purchase orders → All purchase orders** (`PurchTable`) | **New**, **Delete** (disabled on sample row); columns **Purchase order**, **Vendor account**, **Approval status**, **Purchase order status**; workflow/product receipt/invoice not exercised |
| TC003–TC005, TC019 | Invoices > Invoice Journal | **Invoices → Invoice journal** (`LedgerJournalTable9`) | Batch **More**: **Lines**, **Validate**, **Post**, **Print**, …; **Lines** → **Vendor invoice journal** — pass 2. Pass 3: **Print journal** via action search on posted batch — see pass 3. **Reverse** (TC005) still open — see pass 3 |
| TC006, TC008 | Payments > Vendor Payment Journal | **Payments → Vendor payment journal** (`LedgerJournalTable5`) | **Lines** → **Vendor payments**; **Create payment proposal** dialog — pass 3. **Settle transactions** dialog still open when line lacks vendor/open amount — pass 3 |
| TC007 | Vendor > On Hold | **Vendors → All vendors** (`VendTable`) + **Edit** + **On hold** | Dialog **Change vendor status** — pass 2 |
| TC009 | Vendor Aging Report | **Inquiries and reports → Vendor aging report** (`Output:VendAgingBalance`) | Parameter dialog captured pass 2 |
| TC010, TC011, TC013, TC020 | Vendors > All Vendors | `VendTable` | Same as TC001; duplicate-account / missing-group messages not exercised |
| TC012 | Vendors > Vendor Groups | **Vendors → Vendor groups** (`VendGroup`) | **New**, **Edit**, **Delete**; columns **Vendor group**, **Description**, **Terms of payment**, **Time between invoice due date and payment date**, **Default tax group**, exchange rate types |
| TC016 | Methods of Payment | **Setup → Payment setup → Methods of payment** (`VendPaymMode`) | **New**, **Edit**, **Show list**; list **Method of payment**, **Period**; detail fast tab **General** |
| TC017 | Terms of Payment | **Setup → Payment setup → Terms of payment** (`PaymTerm`) | **New**, **Edit**, **Show list**; fields **Terms of payment**, **Description**; fast tab **Setup** (**Payment method**, **Days**, **Months**, …) |
| TC018 | Purchase Orders > All Purchase Orders | `PurchTable` | Site/warehouse warning on new PO not exercised |

## Full leaf list by group (flyout, 2026-11-13)

Labels from **Accounts payable** module flyout after **Expand all**. `mi` blank unless verified above.

### Workspaces

Vendor invoice entry, Vendor invoice automation, Vendor payments

### Vendors

All vendors, Vendors on hold, Vendors past due, Vendors who are diverse, Vendor exception groups, Vendor groups, Vendor price tolerance groups

### Purchase orders

All purchase orders, Purchase orders assigned to me, Purchase orders received but not invoiced, Purchase agreements, Open prepayments

### Invoices

Pending vendor invoices, Pending vendor invoices assigned to me, Invoice journal, Global invoice journal, Open vendor invoices, Vendor invoices due today, Vendor invoices past due, Vendor invoices assigned to queues that I belong to, Invoice register, Invoice pool, Invoice approval

### Payments

Vendor payment journal, Payment journals assigned to me, Payment transfers, Vendor postdated checks

### Inquiries and reports (selection)

Product receipt, **Vendor aging report**, Vendor aging data storage, Vendor open transactions report, Vendor transactions report, …

### Setup → Payment setup (selection)

**Methods of payment**, Payment days, Payment schedules, **Terms of payment**, Cash discounts, Payment fee, Payment calendar, …

(Additional groups — Import failures, Recurring invoices, Promissory notes, Netting, Broker and royalties, Vendor reports, Purchase order reports, Invoice/Payment report folders, Periodic tasks, Tax 1099, full **Setup** tree — were visible on the flyout; only FNO-target leaves were opened in pass 1.)

## Process map (opened leaves)

| Leaf | `mi` | Commands / fields observed |
| --- | --- | --- |
| All vendors | VendTable | **Edit**, **New**, **Delete**; **Standard view**; filter **Filter**; grid columns as alignment table; action pane **On hold**, **Contacts**, **Bank accounts**, **Transactions**, **Invoices**, **Balance**, … |
| Vendor groups | VendGroup | **Edit**, **New**, **Delete**; columns **Vendor group**, **Description**, **Terms of payment**, **Time between invoice due date and payment date**, **Default tax group**, **Accounting currency exchange rate type**, **Reporting currency exchange rate type** |
| All purchase orders | PurchTable | **Edit**, **New**, **Delete**; **From a sales order**, **Cancel**, **Totals**; columns **Purchase order**, **Vendor account**, **Approval status**, **Purchase order status**, **Currency**, **Requested receipt date** |
| Invoice journal | LedgerJournalTable9 | **Save**, **New**, **Delete**; filter **Show** All / Not posted / Posted; **Show user-created only**; header tabs **List**, **General**, **Setup**, **Blocking**, **Financial dimensions**, **History**, **Financial tags**; batch columns **Journal batch number**, **Name**, **Description**, **Posted** |
| Vendor payment journal | LedgerJournalTable5 | Same batch pattern as invoice journal; example journal name **VendPay** |
| Methods of payment | VendPaymMode | **Show list**, **Edit**, **New**; list **Method of payment**, **Period**; detail **Description**, **Payment type**, **Payment status**; fast tabs **General**, **File formats**, **Payment control**, **Payment attributes** |
| Terms of payment | PaymTerm | **Show list**, **Edit**, **New**; list link **Terms of payment**; **Setup**: **Payment method**, **Months**, **Days**, **Payment schedule**, **Payment day**, **Due date update** |

## Opened 2026-11-13 (partial dialogs pass 2)

HSUS second pass for FNO.xlsx AP gap list only. Invalid `mi` URLs: dismiss **Close** on the error dialog before continuing. Nested **Print** / **Payment proposal** flyouts may stay `collapsed` in accessibility snapshots (same blocker pattern as GL pass 3 — see [general-ledger-reference.md](general-ledger-reference.md) § partial dialogs pass 3).

### Vendor on hold (`VendTable`, TC007)

1. **Vendors → All vendors** → select row → **Edit** → action pane **On hold** (flyout expands; dialog fields may appear in tree after **Search for an action** focus).
2. Dialog heading **Change vendor status**.
3. Fields: **Vendor hold** (**No**, **Invoice**, **All**, **Payment**, **Requisition**, **Never**, **Purchase order**); **Vendor hold release date**; **Reason code**; switches **Apply hold in all legal entities**, **Update asynchronously**; **OK**. Tour closed with **Escape** (no save).

### Vendor aging report (`Output:VendAgingBalance`, TC009)

1. Flyout **Inquiries and reports → Vendor aging report** or direct URL `mi=Output:VendAgingBalance`.
2. Dialog heading **Vendor aging report**; section **Parameters**.
3. Fields: **Aging as of**, **Balance as of**, **Criteria** (**Transaction date**, **Due date**, **Document date**), **Aging period definition**, **Currency** (**Accounting currency**, **Reporting currency**), **Print aging period description** (**No** / **Yes**), **Interval**, **Day/Mth** (**Day** / **Month**), **Printing direction** (**Forward** / **Backward**); switches **Details**, **Include amounts in transaction currency**, **Negative balance**, **Exclude zero balance accounts** (default **Yes**), **Payment positioning**; sections **Destination** (**Print destination** **Screen**, **Change**), **Records to include**, **Run in the background**; **OK**, **Cancel**. Tour used **Cancel** only (no run).

### Invoice journal — batch header overflow (`LedgerJournalTable9`)

On not-posted batch **HSUS-000255** / **APInvoice**, header **More**: **Lines**, **Open lines in Excel**, **Validate**, **Post**, **Approval** (disabled when seen), **Inquiries**, **Print**, **Unlock** (disabled when seen), **Options**. **Lines** opens **Vendor invoice journal** lines (same `mi`).

### Vendor invoice journal lines (`LedgerJournalTable9`, TC003–TC005, TC019)

1. Batch **HSUS-000255** / **APInvoice** → **More** → **Lines** (or open lines from batch row).
2. Region **Vendor invoice journal: HSUS-000255 : APInvoice**; title **Vendor invoice journal**; URL stays `LedgerJournalTable9`.
3. Line action pane: **Back**, **Save**, **Post**, **Post in batch**, **New**, **Delete**, **Settle transactions** (disabled on empty/zero line when seen), **Financial dimensions**.
4. Line **More** overflow: **Validate**, **Period journal**, **Functions**, **Inquiries**, **Print**, **Options** (nested children often `collapsed` in snapshot).
5. Line tabs: **List**, **General**, **Invoice**, **Cash discount**, **Fixed assets**, **Remittance**, **History**, **1099**, **Foreign trade**.
6. Example voucher **HSUS-130000125**; grid columns include **Date**, **Voucher**, **Deferred**, **Account type**, **Account**, **Account name**, **Financial tags**, **Invoice date**, **Invoice**, **Description**, **Debit**, **Credit**, **Total amount**, **Currency**, **Offset account type**, **Offset account**, **Offset financial tags**, **Sales tax group**, **Item sales tax group**.
7. Fast tabs observed: **Invoice** (**Terms of payment**, **Payment schedule**, **Due date**); **Sales tax**; **Cash discount**; **Voyages** (**Cost type code**, **Cost area** e.g. **Voyage**); **Budget check results**.

### Vendor payment journal — batch and lines (`LedgerJournalTable5`, TC006, TC008)

**Batch list** (example **HSUS-000156** / **VendPay** / **Vendor Payment**): header **More** → **Lines**, **Open lines in Excel**, **Validate**, **Post**, **Approval** (disabled when seen), **Inquiries**, **Print**, **Unlock** (disabled when seen), **Options**.

**Lines** (title **Vendor payments**; region **Vendor payments: HSUS-000156 : VendPay**; URL stays `LedgerJournalTable5`):

- Line pane: **Save**, **Post**, **Post in batch**, **New**, **Delete**, **Settle transactions** (disabled when line has no settle context), **Financial dimensions**.
- Line **More**: **Validate**, **Payment proposal**, **Generate payments**, **Functions**, **Inquiries**, **Print**, **Options**.
- Line tabs: **List**, **General**, **Payment**, **Payment fee**, **Remittance**, **Bank**, **History**.
- Grid columns: **Date**, **Voucher**, **Company**, **Account**, **Vendor name**, **Payee name**, **Financial tags**, **Description**, **Debit**, **Credit**, **Currency**, **Bank account**, **Offset account type**, **Offset account**, **Offset financial tags**, **Method of payment**, **Payment status**, **Check number**.
- Example line: voucher **HSUS-000021**, **Offset account type** **Bank**, **Offset account** **BOA**, **Payment status** **None**.

**Create payment proposal** dialog fields — pass 3 captured via action search (see below).

## Opened 2026-11-13 (partial dialogs pass 3)

HSUS third pass for FNO.xlsx AP gaps: **settle**, **payment proposal**, **print**, **reverse** (TC005/006/008/019). Workaround: action search + **Enter** when nested flyouts stay `collapsed` (same pattern as pass 2 proposal on `LedgerJournalTable5`). Tour used **Cancel** / **Escape** only — no post, proposal run, print **OK**, or reverse commit.

### Vendor payment proposal (`LedgerJournalTable5`, TC008)

1. **Vendor payment journal** → not-posted batch **HSUS-000156** / **VendPay** → **More** → **Lines** (title **Vendor payments**).
2. **Search for an action** → type **Create payment proposal** → **Enter** (nested **Payment proposal** flyout may stay `collapsed` in snapshot).
3. Dialog heading **Vendor payment proposal** (URL stays `LedgerJournalTable5`).
4. **Select invoices by:** **Due date**, **Cash discount date**, **Due date and cash discount date**.
5. **From date**, **To date**, **Minimum payment date**, **Amount limit**.
6. Switch **Create payments without invoice preview**.
7. Section **Records to include** (expanded): **Filter**; subsections **Vendors** (**Vendor account**), **Vendor transactions** (**Method of payment**, **Currency**), **Open vendor transactions** (**Reference**), **Locations** (**Location ID**).
8. Section **Advanced parameters** (expanded): **Payment currency**, **Payment weekday** (Mon–Sun), **Offset account type** (**Ledger** / **Bank**), **Offset account**, **Summarized payment date**; switches **Check vendor balance**, **Delete negative payments**, **Print report only**; **Centralized payments** — **Include vendor invoices from other legal entities**, **Propose separate vendor payment per legal entity**.
9. **OK**, **Cancel**. Tour closed with **Cancel** (no proposal run).

**Action search** on payment lines (same session) also surfaced print action labels (not executed): **Vendor payment journal Print**, **Payments Print**, **Payment copy Print**, **Payment advice Print**. Parameter dialogs for those prints were not opened on pass 3 (typed **Print** alone on lines showed no action listbox).

### Settle transactions (`LedgerJournalTable5` / `LedgerJournalTable9`, TC006, TC008)

- **Settle transactions** remains on invoice and payment line action panes (pass 2).
- Pass 3 on **VendPay** lines (**HSUS-000156**): **Settle transactions** **`disabled`** on toured lines where **Account** was empty or line had no settle context; opening **Account** did not enable the command in the toured pass.
- **Settle transactions** parameter dialog (open vendor transactions grid) was **not** opened — command never enabled on sandbox rows used.

### Print — invoice journal (`LedgerJournalTable9`, TC019)

1. Batch list **Show** = **Posted**; example posted **APInvoice** **HSUS-000005** (Posted on **8/31/2026 4:58:16 PM**).
2. **Search for an action** → **Invoice journal Print** → **Enter** (batch header **Print** flyout stays `collapsed` in snapshot; action search succeeds where flyout does not).
3. Dialog heading **Print journal**; section **Parameters** → **Printout**; switches **Specifications**, **Totals**, **Accrual schemes** (defaults **No** when seen).
4. Section **Destination**: **Print destination** **Screen**, **Change**; sections **Records to include**, **Run in the background** (`collapsed` when seen).
5. **OK**, **Cancel**. Tour used **Cancel** only.

Posted batch header **More** overflow (pass 3): **Lines**, **Open lines in Excel**, **Validate** / **Post** / **Approval** (**disabled**), **Inquiries** (`collapsed`), **Print** (`collapsed`), **Unlock** (**disabled**), **Options** — no separate **Reverse** button in that overflow list.

### Reverse posted invoice journal (TC005)

- **Show** = **Posted** lists many posted **APInvoice** batches (e.g. **HSUS-000005** through **HSUS-000042**).
- Batch **More** on posted row: **Reverse** not present in overflow (contrast **General journals** **GenJrn**, which uses batch-level **Reverse** per GL pass 3 reasoning).
- Action search **Reverse** on batch header with posted batch selected: no action listbox in accessibility tree.
- **Reverse** confirmation dialog **not** captured — likely line-level (**Functions** / inquiries) or different AP reversal path; FNO TC005 step label not matched on batch header in this environment.

### Gap reasoning (pass 3 — remaining AP partials)

| Gap (TC) | Why not fully exercised on HSUS | What would unblock |
| --- | --- | --- |
| **Settle transactions** (TC006/008) | Command **disabled** until payment/invoice line has vendor **Account** and open amount to settle; dialog never opened. | Select **VendPay** line with vendor + open AP; or settle from **Open vendor invoices** / vendor with balance; capture grid dialog fields. |
| **Reverse** posted **APInvoice** (TC005) | No **Reverse** on posted batch **More**; action search **Reverse** empty on batch list; line-level **Functions** not toured after posted **Lines** load (navigation overlay risk). | Open posted batch **Lines**, action search **Reverse** / **Reverse transaction** on voucher line; or confirm workshop uses **Open vendor invoices** / credit note instead of batch **Reverse**. |
| **Print** payment journal reports (TC019) | Invoice **Print journal** captured; payment prints only seen as action-search labels. **Print** alone on payment lines: no listbox. | Run **Vendor payment journal Print** (or sibling) via full action-search string + **Enter** on `LedgerJournalTable5` posted/not-posted batch; **Cancel** on dialog. |
| **Print** nested flyout (batch **More → Print**) | Child menu stays `collapsed` in a11y tree (GL pass 3 pattern). | Prefer action search **&lt;Journal name&gt; Print** + **Enter** for PS steps. |

### Gap reasoning (pass 2 — superseded rows)

Pass 3 updates **Create payment proposal**, **Print journal** (invoice), and **Reverse**/**Settle** reasoning above. Pass 2 table retained for history; use pass 3 table for current gaps.

### Gap reasoning (pass 2 — remaining AP partials)

| Gap (TC) | Why not fully exercised on HSUS | What would unblock |
| --- | --- | --- |
| **Settle transactions** (TC006/008) | Command present on invoice and payment lines but **disabled** on toured zero-amount / unsettled lines. | Open lines with open vendor invoices and amounts; select vendor account before **Settle transactions**. |
| **Create payment proposal** (TC008) | *(Resolved pass 3)* — see § partial dialogs pass 3. | — |
| **Validate** / **Post** result dialogs | Entry points in **More** seen; confirmation/infolog dialogs not run (no post). | Run **Validate** only on sandbox batch; capture infolog; do not post in workshop unless approved. |
| **Reverse** posted invoice journal (TC005) | *(Pass 3)* — no batch **Reverse**; see pass 3 table. | Posted **Lines** + action search **Reverse** on voucher. |
| **Print** invoice/payment journal (TC019) | *(Partial pass 3)* — invoice **Print journal** captured; payment prints open. | **Vendor payment journal Print** via action search on `LedgerJournalTable5`. |
| Vendor **New** address/contact (TC001/010/011) | Not toured. | **New** vendor read-only field tour. |
| PO workflow / duplicate vendor / site warning (TC002, TC013, TC018, TC020) | Out of scope for dialog pass. | Trigger-only tours when operator directs. |

## Leaves not fully exercised (after pass 2)

| FNO / topic | Reason |
| --- | --- |
| TC002 PO workflow, receipt, invoice | Multi-step workflow not run |
| TC005 reverse on posted **APInvoice** | Batch **Reverse** absent; action search empty; dialog not captured — pass 3 |
| TC006/008 **Settle transactions** / **Create payment proposal** | Proposal captured pass 3; settle dialog not opened (command disabled) — pass 3 |
| TC001/010/011 vendor **New** detail | Address/contact/employees not toured |
| TC013 duplicate vendor | Error dialog not triggered |
| TC018 site/warehouse warning | **New** PO without site not attempted |
| TC019 **Print** | *(Closed pass 4)* — vendor payment **Print journal** via action search; see § gap-closure 2026-11-16. |
| TC001/010/011 vendor **New** detail | *(Closed pass 4)* — **New** vendor form fast tabs toured; see § gap-closure 2026-11-16. |

## Opened 2026-11-16 (gap-closure pass 4 — HSUS tab a38c95)

Dedicated HSUS tab (`?cmp=HSUS`). Dummy **HS-MAP-FNO-20261116** not saved (vendor **New** discarded with **Escape** after mapping **V-000131** explore row).

### Vendor **New** — address and contact (TC001, TC010, TC011)

1. **Modules → Accounts payable → Vendors → All vendors** (`VendTable`) → **More** → **New**.
2. **General** fast tab: **Vendor account** (readonly assigned, e.g. **V-000131**), **Type** (**Organization** / **Person**), **Name**, **Group**, **Number of employees**, **Language**, **Collaboration activation**.
3. **Addresses** fast tab: **Add**, **Edit**, **Map**, **More options**; grid columns **Name or description**, **Address**, **Purpose**, **Primary**.
4. **Contact information** fast tab: **Add**, **Remove**, **More**; grid columns **Description**, **Type**, **Contact number/address**, **Extension**, **Primary**, **Contact Type Icon**.
5. Action pane (edit context): **On hold**, **Contacts**, **Bank accounts**, …
6. **Save** without **Group** shows infolog **Field 'Group' must be filled in.**

### Vendor payment journal **Print journal** (TC019 payment leg)

1. **Payments → Vendor payment journal** (`LedgerJournalTable5`).
2. **Search for an action** → **Vendor payment journal Print** → **Enter**.
3. Dialog heading **Print journal**; **Parameters** → **Printout** switches **Specifications**, **Totals**, **Accrual schemes**; **Destination** → **Print destination** **Screen**, **Change**; **Records to include**, **Run in the background**; **OK**, **Cancel** (tour **Cancel** / **Escape** only).

### Posted **APInvoice** reverse and settle (TC005, TC006 — still open)

1. **Invoices → Invoice journal** (`LedgerJournalTable9`), **Show** = **Posted**; example **HSUS-000005** / **APInvoice**.
2. **More** → **Lines** → **Vendor invoice journal**; posted line **HSUS-130000000**, **Account** **HSUS-000003**, **Credit** **1,000.00**.
3. **Settle transactions** on line: **disabled** (posted voucher context).
4. Action search **Reverse transaction** + **Enter** on lines: no reversal dialog captured.

---

Opened **2026-11-13** pass 1: flyout inventory, seven verified `mi` pages, FNO TC001–TC020 routing table. Pass 2 (same day): **Change vendor status**, **Vendor aging report** (`Output:VendAgingBalance`), invoice/payment journal **Lines** and **More** overflow, payment line columns. Pass 3 (same day): **Vendor payment proposal**, invoice **Print journal**, **Settle**/**Reverse** reasoning — § partial dialogs pass 3.
