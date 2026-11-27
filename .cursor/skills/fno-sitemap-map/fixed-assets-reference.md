# Fixed assets — reference (HSUS, 2026-10-30, extended 2026-11-16)

Source: module flyout text and page loads at `https://heartstreamworkshop.operations.dynamics.com/?cmp=HSUS`.

Use with `.cursor/skills/fno-sitemap-map/SKILL.md`.

## Navigation path template

`Modules → Fixed assets → <group> → <menu item>`

Groups (not pages): **Workspaces**, **Fixed assets**, **Journal entries**, **Budget**, **Inquiries and reports**, **Transaction reports**, **Periodic tasks**, **Setup**, **Fixed asset attributes**, **Fixed asset statement**, **Consumption depreciation**.

## Verified menu item (`mi`) map

| Menu item | `mi` | Browser title (without suffix) |
| --- | --- | --- |
| Fixed asset management | AssetWorkspace | Fixed asset management |
| Fixed assets | AssetTable | Fixed assets |
| Fixed assets parameters | AssetParameters | Fixed assets parameters |
| Fixed asset groups | AssetGroup | Fixed asset groups |
| Depreciation profiles | AssetDepreciationProfile | Depreciation profiles |
| Books | AssetBookTable | Books |
| Fixed asset posting profiles | AssetPosting | Fixed asset posting profiles |
| Fixed assets locations | AssetLocation | Fixed assets locations |
| Fixed assets workflows | WorkflowConfigurationFixedAssets | Fixed assets workflows |
| Fixed asset additions | AssetAddition | Fixed asset additions |
| Data management | DM_DataManagementWorkspaceMenuItem | Data management |
| Fixed asset budget journal | LedgerJournalTableAssetsBudget | Fixed asset budget journal |

**2026-11-16 gap-closure pass:** Direct URL `mi=DataManagementWorkspace` returned *menu item does not exist* in HSUS; use dashboard **Data management** tile. **2026-11-17:** valid workspace `mi=DM_DataManagementWorkspaceMenuItem` via dashboard tile.

Other Fixed assets leaves were enumerated in the module flyout on 2026-10-30; add `mi` and title rows here when each page is opened in a later pass (URL query `mi=` after navigation).

## Full leaf list by group

### Workspaces

- Fixed asset management

### Fixed assets

- Fixed assets
- Fixed assets not acquired
- Fixed assets acquired
- Fixed assets sold or scrapped
- Fixed assets intercompany transfer (preview)

### Journal entries

- Fixed assets journal
- Create acquisition proposal
- Create depreciation proposal
- Inventory to fixed assets journal

### Budget

- Fixed asset budget journal
- Create budget depreciation proposal
- Fixed assets budget register entries
- Future value of fixed assets report
- Delete fixed asset budgets

### Inquiries and reports

- Fixed asset transactions
- Fixed asset listing report
- Fixed asset listing (GER)

### Transaction reports

- Fixed asset roll forward
- Fixed asset acquisitions
- Fixed asset acquisitions (GER)
- Fixed asset disposals
- Fixed asset mid-quarter applicability
- Fixed asset basis
- Fixed asset transactions *(duplicate label — transaction report variant)*
- Fixed asset transactions (GER)
- Fixed asset movements
- Fixed asset movements (GER)
- Fixed asset balances
- Fixed asset book compare
- Fixed asset book compare (GER)
- Fixed asset statement
- Fixed asset note
- Fixed asset note (GER)
- Fixed asset reserve transactions
- Fixed asset lending report
- Fixed asset lending history report
- Fixed asset physical inventory worksheet  report
- Fixed asset additions report
- Fixed asset due for replacement report
- Fixed asset insurance report
- Fixed asset history (preview)

### Periodic tasks

- Mass transfer
- Mass update
- Delete transactions not posted to general ledger
- Reclassification
- Assign fixed asset number to bar code
- Fixed asset bar codes report
- Update replacement costs and insured values
- Check fixed assets with too long names

### Setup

- Fixed assets parameters
- Depreciation profiles
- Books
- Fixed asset posting profiles
- Fixed asset groups
- Special depreciation allowance
- Asset reasons
- Fixed assets workflows
- Add reporting currency amounts to fixed asset books
- Fixed assets intercompany transfer mapping (preview)

### Setup → Fixed asset attributes

- Major types
- Asset activity codes
- Property groups
- Fixed asset conditions
- Fixed assets locations
- Sorting
- Acquisition methods
- Fixed assets provision types

### Setup → Fixed asset statement

- Fixed asset statement rows
- Fixed asset statement rows report
- Fixed asset statement validation report

### Setup → Consumption depreciation

- Consumption factors
- Consumption units

## Naming collisions

| Label | Locations |
| --- | --- |
| Fixed asset transactions | **Inquiries and reports** (inquiry) and **Transaction reports** (report) |
| Fixed asset statement | **Transaction reports** (report) and **Setup** subgroup header |

Steps must include the group name when disambiguating.

## Process map (HSUS, pages opened 2026-10-30)

Commands below were visible. **New**, **Delete**, **Post**, **Create journal**, **OK** on delete/report dialogs, **Transfer**, and **Lend** were not clicked.

Page-option commands seen on **Inventory to fixed assets journal** only (do not copy them onto other pages): Always open for editing, Personalize this page, Add to workspace, Security diagnostics, Advanced filter or sort, Record info, Go to, Get a link, Create a custom alert, Manage my alerts.

| Menu | `mi` | Process class | Commands and fields that loaded |
| --- | --- | --- | --- |
| Fixed asset management | AssetWorkspace | View workspace | Tabs **My work**, **Analytics - all companies** (second tab not opened). Tiles **Not acquired**, **Acquired this year**, **Disposed this year**. Links **All fixed assets**, **Depreciation proposal**, **Fixed asset journal**. Find grid. Commands **Valuations**, **Books**, **Details**. Related links **Fixed asset transactions**, **Fixed asset basis report**, **Fixed asset movements report**, **Fixed asset balances report**. |
| Fixed assets | AssetTable | View, create, update, delete, copy, transfer, lend | **Edit**, **New**, **Delete**, **Books**, **Valuations**, **Copy fixed asset**, **Change fixed asset group**, **Lend**, **Transfer fixed assets**, **Review transfer history**, **Fixed asset additions**, **All projects**, **Electronic document properties**, **Fixed asset history (preview)**, **Attachments**. Columns: Fixed asset number, Name, Fixed asset group, Type, Location, Responsible. |
| Fixed assets not acquired | AssetTableNotAcquiredListPage | View, update, delete, copy, lend | **Edit**, **Fixed asset**, **Delete**, **Books**, **Valuations**, **Copy fixed asset**, **Change fixed asset group**, **Lend**, **Fixed asset additions**, **All projects**, **Attachments**. No **Transfer fixed assets** on this list. |
| Fixed assets acquired | AssetTableAcquiredListPage | View, update, delete, copy, transfer, lend | **Edit**, **Fixed asset**, **Delete**, **Books**, **Valuations**, **Copy fixed asset**, **Change fixed asset group**, **Lend**, **Transfer fixed assets**, **Review transfer history**, **Fixed asset additions**, **All projects**, **Attachments**. |
| Fixed assets sold or scrapped | AssetTableSoldOrScrappedListPage | View, update, delete, copy, transfer, lend | Same command set as **Fixed assets acquired**. |
| Fixed assets intercompany transfer (preview) | AssetIntercompanyTransferSource | View, create, update, delete, transfer | **Save**, **New**, **Delete**, **Transfer wizard**, **Linked journal**, **Attachments**. |
| Fixed assets journal | LedgerJournalTableAssets | View, create, update, delete, validate, post | **Save**, **New**, **Delete**, **Lines**, **Validate**, **Post**, **Approval**, **Inquiries**, **Print**, **Unlock this journal**, **Attachments**. Columns: Journal batch number, Name, Description, Posted, Posted on, Log, In use, In use by, Modified by, Rejected by. **Lines** was not opened, so journal-line commands are not recorded. |
| Create acquisition proposal | Action:AssetMultiJournalAcqProposal | Propose (dialog) | **Filter**, **Create journal**, **Cancel**. **Create journal** was not clicked. |
| Create depreciation proposal | Action:AssetMultiJournalDepProposal | Propose (dialog) | **Create journal**, **Cancel**. **Create journal** was not clicked. |
| Inventory to fixed assets journal | InventJournalTableAsset | View, create, update, delete, validate, post | **Edit**, **New**, **Delete**, **Validate**, **Post**, **Functions**, **Print**, **Attachments**. Columns: Journal, Name, Journal type, Description, Lines, Posted, In use. |
| Fixed asset budget journal | LedgerJournalTableAssetsBudget | View, create, update, delete, validate | **Save**, **New**, **Delete**, **Lines**, **Validate**, **Approval**, **Inquiries**, **Print**, **Attachments**. Columns: Journal batch number, Name, Description, Posted, Posted on, Log, In use, In use by. **Post** was not in the command set that loaded. **Lines** was not opened. |
| Fixed assets budget register entries | AssetBudget | View, create, update, delete, transfer | **Edit**, **New**, **Delete**, **Budget account entries**, **Transfer**, **Attachments**. Columns: Budget model, Fixed asset number, Book, Transaction type, Ledger account, Transaction date, Amount in transaction currency, Currency. |
| Delete fixed asset budgets | Dialog over the dashboard (menu-item name not kept on the URL) | Delete budgets (dialog) | **Parameters**, **Records to include**, **Run in the background**, **OK**. Fields: **Delete budget register entries in fixed assets** (value **No**), **Delete budget register entries in general ledger**. **OK** was not clicked. |

### Partially loaded

| Menu | What loaded | What did not |
| --- | --- | --- |
| Create budget depreciation proposal | Dialog buttons **Create journal** and **Cancel** | `mi` was still the dashboard when the dialog was read. Treat the menu item name as unconfirmed. |
| Future value of fixed assets report | Dialog buttons **OK**, **Cancel**, **Change** mixed with a previous **Create journal** dialog | Parameter fields were not isolated. Do not name report fields for this menu. |

### Leaves whose action pane was not recorded

These menu labels are on the Fixed assets flyout. Their forms or dialogs were not held open on 2026-10-30. The 2026-11-01 section below records the setup pages, report dialogs, and action-pane forms opened after that. Still unopened after 2026-11-01, and still unopened after the 2026-11-09 pass: purchase orders, the company list, the transfer form, the **Fixed asset disposals** report body, and the Data management **Import** page. Journal **Lines**, **Post**, and **Delete** on Fixed assets were opened on 2026-11-09.

## Opened 2026-11-01

The operator approved **New**, **Delete**, **Post**, **Create journal**, **Transfer**, and **Lend**. **Delete** and **Post** were not opened. **Transfer fixed assets** was clicked and the Fixed assets list stayed open.

| Menu or command | `mi` or form | What loaded |
| --- | --- | --- |
| Fixed asset groups | AssetGroup | **Edit**, **New**, **Delete**, **Books**. Fields **Fixed asset group**, **Name**, **Type**, **Major type**, **Capitalization threshold**. HSUS group **BUILDINGS** showed **1,000.00**. |
| Depreciation profiles | AssetDepreciationProfile | **Method** lookup: Straight line service life, Reducing balance, Manual, Factor, Consumption, Straight line life remaining, and 200/175/150/125% reducing balance. Rows included **SL_SERVICE**, **SL_REMAIN**, **CONSUMP**. |
| Books | AssetBookTable | Setup fields **Book**, **Calculate depreciation**, **Depreciation profile**. |
| Asset **Books** command | Form AssetBook, URL stays AssetTable | **Depreciation** fast tab: **Placed in service**, **Service life**, **Depreciation periods**, **Depreciation periods remaining**, **Expected scrap value**, **Depreciation convention**. No **Residual value** or **Depreciation rate** label. |
| Fixed asset posting profiles | AssetPosting | Columns **Book**, **Groupings**, **Account relation**, **Main account**, **Offset account**. |
| Fixed assets parameters | AssetParameters | **Capitalization threshold** 5,000.00, **Consider capitalization threshold** Yes, **Minimum depreciation amount** 0.01. Purchase-orders tab: **Allow asset acquisition from Purchasing**, **Create asset during product receipt or invoice posting**. |
| Fixed assets locations | AssetLocation | **Location**, **Name**, **Address**. Commands **Edit**, **New**, **Delete**, **Clear**, **Map**. |
| Fixed assets workflows | WorkflowConfigurationFixedAssets | Workflow list columns. No workflow rows loaded. |
| Fixed asset roll forward | Dialog SysOperationTemplateForm | **From date**, **To date**, **Currency**, **Format mapping**, **OK**, **Cancel**. Report body not opened. |
| Fixed asset additions report | Dialog SysOperationTemplateForm | **Destination**, **Records to include**, **OK**, **Cancel**. |
| Create depreciation proposal | Form AssetProposalDepreciation | **To date**, **Summarize depreciation**, **Post journals**, **Fixed asset number**, **Fixed asset group**, **Book**, **Create journal**. **Create journal** returned **Date is not in an open fiscal period.** |
| Fixed asset additions | AssetAddition | **Addition number**, **Acquisition date**, **Unit cost**, **Quantity**, **Total cost**. |
| **New** on Fixed assets | AssetTable detail | **Fixed asset group**, **Number**, **Name**, **Type**, **Quantity**, **Unit cost**, **Location**. |
| **Lend** | Form AssetLending | **Lending date**, **Loaned to**, **Location**, **Expected return date**, **Actual return date**. |
| Fixed asset journal | LedgerJournalTableAssets | **Open lines in Excel** is on the action pane. **Lines** was clicked and the lines page did not open. |
| Data management | DataManagementWorkspace | **Import**, **Export**, **Data entities**, **Copy into legal entity**, **All projects**. **Import** page not opened. |

## Opened 2026-11-09

Dummy asset **ITEQ-000000010** (**ZZ EXPLORE DUMMY**, group **IT Equip**) and dummy journal **HSUS-000246** were created and deleted in this pass.

| Command | What loaded |
| --- | --- |
| **New** on Fixed assets | Detail **New Record**. Group **IT Equip** assigned number **ITEQ-000000010**, major type **COMP**, location **HQ_1ST_FL**. **Search name** filled from **Name** on save. |
| **Books** | Book **SLLR**, status **Not yet acquired**, posting profile **ALL**. Status values: Not yet acquired, Open, Suspended, Closed, Sold, Scrapped. |
| **Transfer fixed assets** | No form. Message: books cannot be transferred until status is **Open** or **Closed**. Book named was **SLLR**. |
| **Lend** | Page **Lending**. Columns **Lending date**, **Loaned to**, **Location**, **Expected return date**, **Actual return date**. Tabs **Overview**, **Financial dimensions**. **Lending date** is required on a new row. |
| **Delete** on Fixed assets | Dialog: **You are about to delete a record in Fixed assets. Delete record?** **Yes** / **No**. |
| **Lines** on Fixed asset journal | Lines page for the journal batch. Columns include **Date**, **Voucher**, **Transaction type**, **Account**, **Book**, **Debit**, **Credit**, **Currency**, **Offset account type**, **Offset account**. Commands **New**, **Delete**, **Voucher**, **Financial dimensions**, **Post**, **Post in batch**. |
| **Post** | No confirmation dialog on an empty postable set. Messages: **Operation canceled: Validating and posting journal** and **No vouchers in the journal can be posted or checked.** |
| **Delete** on Fixed asset journal | Dialog: **Delete journal HSUS-000246 completely?** **Yes** / **No**. |

## Opened 2026-11-16 (gap-closure pass, tab **e2426e**, HSUS)

Dedicated locked tab; **Modules → Fixed assets** scope. Dummy asset **Name** **HS-MAP-FNO-20261116**, **Number** **ITEQ-000000012** (group **IT Equip**, location **HQ_1ST_FL**) was saved for transfer probe on the **not acquired** list (**AssetTableNotAcquiredListPage**), not on **AssetTable** acquired list.

## Opened 2026-11-17 (FA dummy filter + delete, tab **4f68a6**, HSUS)

| List | `mi` | Filter | Result |
| --- | --- | --- | --- |
| Fixed assets | AssetTable | **Show filters** → **Fixed asset number** **begins with** **ITEQ-000000012** → **Apply** | **No rows** (headers only) — same as prior pass |
| Fixed assets not acquired | AssetTableNotAcquiredListPage | Same filter (+ default **Status** = Not yet acquired) | **No rows** after delete |

Tour dummy **ITEQ-000000012** was located only on **Fixed assets not acquired**, opened via list row → **Edit** (form **ITEQ-000000012** / **HS-MAP-FNO-20261116**). **More** → **Delete** → dialog **Delete record?** → **Yes**. Post-delete list shows **ITEQ-000000010**, **ITEQ-000000011** only (workshop rows; not tour-tagged).

| Area | `mi` | What loaded |
| --- | --- | --- |
| Fixed asset management | AssetWorkspace | Tab **Analytics - all companies** opened (Power BI / cross-company shell; no entity grid). Tiles on **My work** unchanged. |
| Fixed assets | AssetTable | **New** / **Save** on dummy **HS-MAP-FNO-20261116**; **Transfer fixed assets** message for **Not yet acquired** book **SLLR** (no form). |
| Fixed asset budget journal | LedgerJournalTableAssetsBudget | List **Show** = Not posted, rows 0. **Lines** not opened. |
| Fixed assets parameters | AssetParameters | *(Prior passes)* Purchase orders fast tab documents PO acquisition settings; no separate flyout PO leaves. |

## Partial tour block 2 — opened 2026-11-17 (HSUS, tab **4f68a6**)

| Plan | Target | `mi` / entry | Recorded |
| --- | --- | --- | --- |
| F1 | Data management **Import** | Dashboard **Data management** → **Import** | Import page fields + **Selected entities** grid columns; commands **Import now**, **Add file** |
| F2 | **Disposals** report body | `Output:AssetDisposal` | **Destination** **Screen** → viewer **Fixed asset disposals**; **Back**, **Export**, **Reload**, **Options**, **Refresh** |
| F3 | **Roll forward** report body | `Output:AssetRollForward` | Params + **Format mapping** **Fixed asset roll forward**; OK → GER **AssetRollForward.xlsx** blob (pop-up toast in embedded browser) |
| F4 | **Purchase orders** from FA | `AssetParameters` | **Purchase orders** fast tab switches (acquisition from Purchasing, PR/invoice posting, line-entry check); no PO flyout leaves |

## Workshop cross-reference

HeartStream acquire-to-dispose workshop demos commonly use **Fixed asset groups**, **Depreciation profiles**, **Books**, **Fixed asset posting profiles**, **Fixed assets parameters**, **Fixed assets** master, **Fixed assets journal**, acquisition/disposal proposals, and **Fixed asset roll forward** (GER). Menu labels above match that demo vocabulary; behavior comes from workshop sources, not this navigation file.
