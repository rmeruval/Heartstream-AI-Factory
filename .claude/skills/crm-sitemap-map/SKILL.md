---
name: crm-sitemap-map
description: >-
  HeartStream workshop Dynamics 365 CRM navigation observed on 2026-10-27,
  2026-11-16, 2026-11-17, 2026-11-19, and 2026-12-03.
  Use when writing Dynamics 365 CRM Playwright steps or when naming Sales Hub,
  Customer Service Hub, Copilot Service workspace, or Resource Scheduling
  sitemap items, views, columns, or tabs.
  Field Service and Customer Insights were not Published Apps on 2026-12-03.
  Microsoft Learn MB-910 topic names are not HeartStream control names unless
  a tour section lists that same control.
---

# CRM sitemap map

Observed on 2026-10-27 in the signed-in browser at `https://heartstreamworkshop.crm.dynamics.com/`.

This skill records app, area, sitemap, view, search box, column, and tab names that loaded. A later Playwright step may name a button, view, column, or tab only when this skill lists it. When a default **My …** view for this session has no rows, switch to the view this skill names as the view with rows.

A later tour clicks every loaded control, including **New**, **New Case**, and **Save**, and records the page, dialog, or message.

## Shared start

1. Use the already signed-in session. The app launcher opens **Published Apps**.
2. Open **Sales Hub** (`appid` `ee7be923-bc99-f111-b8da-7ced8d70f0f9`) or **Customer Service Hub** (`appid` `a9bea9a8-a199-f111-b8da-7ced8d70f0f9`).
3. Expand **Site Map** before clicking a lower sitemap item. With the icon rail collapsed, the **Sales (change area)** control intercepts that click.
4. The sitemap search placeholder is **Filter by keyword**.
5. The open view name is the heading button. The grid search box name is **&lt;record&gt; Filter by keyword**.

Sales Hub area switcher labels seen: **Sales** (opened), **App Settings**, **Sales Insights settings**, **Personal settings**, **Help and Support**. On 2026-10-27 only **Sales** was opened. On 2026-11-16 the other four area labels were opened and were not saved. Those labels are in **Opened 2026-11-16**.

Customer Service Hub area switcher labels seen: **Service** (opened), **Scheduling** (opened), **Help and Support** (opened 2026-11-16 help pass).

## Sales Hub — area Sales

Sitemap groups seen:

- **My Work:** Sales accelerator, Activities, Dashboards, Sales Research Agent
- **Customers:** Accounts, Contacts, Parties
- **Sales:** Leads, Opportunities, Competitors
- **Collateral:** Quotes, Orders, Invoices, Products, Sales Literature, Installed Bases, Service Contracts
- **Marketing:** Marketing Lists, Campaigns, Quick Campaigns
- **Performance:** Goals, Forecasts
- **Service:** Cases

### Sales accelerator

- Group: My Work. Sitemap: **Sales accelerator**.
- Landing heading: **My work list**. Work items: 0.
- Activities, Dashboards, and Sales Research Agent were sitemap labels only on 2026-10-27. The pages that loaded on 2026-11-16 are in **Opened 2026-11-16**.

### Accounts

- Group: Customers. Sitemap: **Accounts**.
- Session default **My Active Accounts**: Rows 0. Empty state text: "We didn't find anything to show here."
- View with rows: **All Accounts**. Rows: 15. Every visible row had Company **HSUS** and Status **Active**.
- Search: **Account Filter by keyword**.
- Columns: Account Name, Company, Account Number, Main Phone, Address 1: City, Primary Contact, Email (Primary Contact), Status.
- Command **New** (**Create a new Account record.**) on **My Active Accounts**, confirmed 2026-11-19. The unsaved New Account form is under **Opened 2026-11-19**.
- Other view names in the view menu: Active Accounts, Customers, Inactive Accounts, Vendors and Suppliers.
- Visible account names: B2B Default Customer (HSUS-000021, Bothell), Cascade Regional Medical Center (ACC-US-003, Houston, +1 206 555 0101), Emerald Health Network (ACC-US-016), Emergency Care Center (ACC-US-007), Evergreen Hospital Alliance (ACC-US-011), Gulf Coast Emergency Care System (ACC-US-001, primary contact Olivia Reed), HSUS Demo Customer (C-000104), North Medical Provider (ACC-US-201), Northwest Medical Supply (ACC-US-012), Pacific MedTech Services Canada (ACC-US-004, Sophie Tremblay), Puget Cardiac Institute (ACC-US-018), Rainier Medical Partners (ACC-US-008, Olivia Turner), Seattle Community Health (ACC-US-013), Test SCM - 01 (HSUS-000101), West Coast Care Center (ACC-US-006, Marcus Doe).

Opened record: **Cascade Regional Medical Center**, id `7581d168-6cab-f111-aaac-7ced8d70f579`. Header owner: Ashwini Banerjee.

- Main tabs: Summary, Project Price Lists, Accounting, Details, More Tabs.
- Summary fields: Company **HSUS** (locked, required), Party ID **PAR-00001007**, Account Name, Account Number **ACC-US-003** (locked), Relationship Type **Customer**, Customer Group Id **50**, Parent Account, Ticker Symbol, Is One Time Customer, Product Price List.
- More Tabs entries seen: Scheduling, Associated Contacts, Addresses, Electronic Addresses, Postal Addresses, Activities, Social Profiles, Contacts, Connections, Audit History, Installed Bases, Entitlements, Quotes, Orders, Invoices, Leads, Cases, Marketing Lists, Opportunities, Projects.
- Contacts sit under More Tabs (**Associated Contacts** and **Contacts**). The main tab bar has no Contacts tab.
- The form has no tab named Order history, no tab named Performance, and no field named Preferred content type.
- **Audit History** was opened on 2026-11-18 from More Tabs. The selected tab is **Audit History**.
- Audit History columns: Changed Date, Changed By, Event, Changed Field, Old Value, New Value.

### Contacts

- Group: Customers. Sitemap: **Contacts**.
- View that loaded: **My Active Contacts**. Rows: 0. Empty state: **We didn't find anything to show here.**
- Search: **Contact Filter by keyword**.
- Columns (My Active Contacts): Full Name, Email, Company Name, Business Phone.
- **New** (**Create a new Contact record.**). Commands: Focused view, Show Chart, Share.
- Unsaved **New Contact** fields confirmed 2026-11-19 are under **Opened 2026-11-19**. The opened Abraham McCornick record above does not list those create-form fields.
- View with rows: **All Contacts**. Rows: 170. Same search box. Columns: Company, Full Name, Email, Company Name, Business Phone, Status.

Opened record: **Abraham McCornick**, id `782ee0f0-22d8-ea11-a816-000d3a30f195`.

- Main tabs: Summary, Details, Associated Contacts, Addresses, More Tabs.
- **Audit History** is under More Tabs. It was opened on 2026-11-18. The selected tab is **Audit History**.
- Filter: **Filter on**. The value that loaded was **All Fields**.
- Audit History columns: Changed Date, Changed By, Event, Changed Field, Old Value, New Value.

### Parties

- Group: Customers. Sitemap: **Parties**.
- View that loaded: **All Parties**. Rows: 1822.
- Search: **Party Filter by keyword**.
- Columns: Party Number, Party Type, Name, First Name, Last Name, Known as, Search Name, Language, Created On.
- Party types on the grid: Legal Entity, Organization, Person.
- Example row: **Heartstream US**, Party Number **000000001**, Party Type **Legal Entity**.
- Commands: Focused view, Show Chart, New ("Create a new Party record"), Share.

### Leads

- Group: Sales. Sitemap: **Leads**.
- View that loaded: **My Open Leads**. Rows: 0 before switching views.
- Default layout may show work-item cards. Command **Read Only Grid** restores the classic grid.
- Commands: Read Only Grid, Show Chart, **New** (**Create a new Lead record**), More commands for Lead, Share.
- View with rows: **All Leads** (Read Only Grid). Rows: 21.
- Search on classic grid: **Lead Filter by keyword** (when present).
- Columns (All Leads, Read Only Grid): Name, Topic, Owner, Status Reason, Created On.
- The lead form, header Lead Source, Qualify, Disqualify, Assign, Reactivate, and the duplicate dialog opened on 2026-11-17 are in **Opened 2026-11-17**.

### Opportunities

- Group: Sales. Sitemap: **Opportunities**.
- View that loaded: **My Open Opportunities**.
- Search: **Opportunity Filter by keyword**.
- Columns: Topic, Potential Customer, Est. close date, Est. revenue, Contact, Account, Probability, Rating, Email (Potential Customer).
- Rows on **My Open Opportunities**: 0. View with rows: **All Opportunities**. Rows: 24.
- **New** (**Create a new Opportunity record.**). Commands: Show As, Show Chart, Share.
- **Competitors** was a sitemap label only. No view or columns are recorded.

### Quotes

- Group: Collateral. Sitemap: **Quotes**.
- View that loaded: **My Project Service Quotes**. Rows: 0.
- Search: **Quote Filter by keyword**.
- Columns: Name, Status, Total amount, Potential Customer, Email (Potential Customer), Created On, Profitability, Adjusted Gross Margin (%), Competitive, Estimated Budget.
- Commands: Focused view, Show Chart, New.

### Orders

- Group: Collateral. Sitemap: **Orders**.
- View that loaded: **My Orders**. Rows: 0.
- Search: **Order Filter by keyword**.
- Columns: Name, Customer, Status Reason, Total Amount.
- Commands: Focused view, Show Chart, New ("Create a new Order record."), Share.

### Invoices

- Group: Collateral. Sitemap: **Invoices**.
- View that loaded: **My Invoices**. Rows: 0.
- Search: **Invoice Filter by keyword**.
- Columns: Company, Invoice Date, Invoice Number, Ledger Voucher, Name, Status Reason, Total Amount, Customer, Email (Customer).

### Products

- Group: Collateral. Sitemap: **Products**.
- View that loaded: **All Products, Families & Bundles**. Rows: 100.
- Search: **Product Filter by keyword**.
- Columns: Name, Product Number, Hierarchy Path, Valid From, Valid To, Status, Product Structure.
- Sales Literature, Installed Bases, and Service Contracts were sitemap labels only on 2026-10-27. The pages that loaded on 2026-11-16 are in **Opened 2026-11-16**.

### Marketing Lists

- Group: Marketing. Sitemap: **Marketing Lists**.
- View that loaded: **My Active Marketing Lists**. Rows: 0.
- Search: **Marketing List Filter by keyword**.
- Columns: Name, Type, Marketing List Member Type, Last Used On, Purpose.

### Campaigns

- Group: Marketing. Sitemap: **Campaigns**.
- View that loaded: **My Campaigns**. Rows: 0.
- Search: **Campaign Filter by keyword**.
- Columns: Name, Template, Status Reason, Created On.

### Quick Campaigns

- Group: Marketing. Sitemap: **Quick Campaigns**.
- View that loaded: **My Quick Campaigns**. Rows: 0.
- Search: **Quick Campaign Filter by keyword**.
- Columns: Subject, Activity Type, Total Members, No. of Successes, No. of Failures, Status Reason, Created On, Owner.

### Goals

- Group: Performance. Sitemap: **Goals**.
- View that loaded: **My Goals for This Period**. Rows: 0.
- Search: **Goal Filter by keyword**.
- Columns: Name, Target, Percentage Achieved, Actual, In-Progress, Goal Metric, Parent Goal.

### Forecasts

- Group: Performance. Sitemap: **Forecasts**.
- The sitemap click opened page title **Dynamics 365 Sales Forecasting Grid**.
- On 2026-10-27 the page showed **Error loading control**. No view heading, search box, columns, or rows loaded that day.
- On 2026-11-16 the same sitemap item loaded a forecast grid. Use **Opened 2026-11-16** for that grid. The 2026-10-27 error is the earlier observation.

### Cases (Sales Hub sitemap)

- Group: Service. Sitemap label **Cases** is present in Sales Hub.
- The Cases grid and case form below were opened in Customer Service Hub. Use that section for the view, columns, and form.

## Customer Service Hub — area Service

Sitemap labels seen:

- **My Work:** Dashboards, Activities
- **Customers:** Accounts, Installed Bases, Contacts, Parties, Social Profiles
- **Service:** Cases, Queues
- **Insights:** Customer Service historical analytics, Knowledge analytics
- **Knowledge:** Knowledge Articles, Knowledge Search
- **Customer Assets:** IoT Alerts, Customer Assets
- **Templates:** Email templates, Email signatures

Home, Recent, and Pinned are sitemap chrome. They are not entity modules. Pages opened on 2026-11-16 are in **Opened 2026-11-16**.

### Tier 1 Dashboard

- Landing dashboard id `d201a642-6283-4f1d-81b7-da4b1685e698`.
- The 2026-12-03 tour of this same dashboard is in **Opened 2026-12-03**. Use that section for the command bar, dashboard list, visual filter, sort fields, and card layout.
- Filter: **Created On**, **This Quarter**, 10/1/2026–12/31/2026.
- Card text: **Number of Active Cases records: 23**.
- Case titles on the dashboard: Test AED product SLA, Issue with AED device, Battery drains too fast, Pediatric use eligibility, Issue with AED, Test SLA case, High priority case 2.
- Other headings on the page: My Resolved Cases, My Draft Emails, My Activities.
- Copilot text on this landing: **Suggestions unavailable**.

### Cases

- Sitemap: **Cases**.
- On 2026-12-03 the grid column is **Brief Summary**. **Active Cases** also shows **Owner**. Use **Opened 2026-12-03** for the case views, the unsaved **New Case** form, and the saved-case commands.
- Session default **My Active Cases**: Rows 0.
- View with rows: **Active Cases**. Rows: 24.
- Search: **Case Filter by keyword**.
- Columns: Case Title, Case Number, Priority, Origin, Customer, Status Reason, Created On.
- Other view names in the view menu: All Cases, My Cases, Resolved Cases.
- Command is **New Case**, plus Show As and Show Chart.
- Sample rows: Amber status light meaning / Northwest Medical Supply, Annual maintenance visit / Emerald Health Network, Battery drained prematurely / B2B Default Customer, Battery drains too fast / Cascade Regional Medical Center, Battery storage guidance / Rainier Medical Partners, Firmware upgrade / Pacific MedTech Services Canada, Issue with AED / Evergreen Hospital Alliance, Issue with AED device, Pad expiry alert stuck, Install base Case, High priority case.

Opened record: **Issue with AED device**, id `f6faf820-1d6f-4abb-85c0-d4db1134393a`. Page title: **Case: Case for Interactive experience: Issue with AED device**. The form also showed **Active for 7 days**.

- Tabs: Summary, Details, Case Relationships, SLA, Related. Also present: Recent cases and Entitlements, Knowledge, Similar Cases.
- Fields: Case Title, Case Number, Subject, Customer, Origin, Product, Entitlement, Description.

### Queues

- Sitemap: **Queues**.
- View that loaded: **Entity Queues**. Rows: 332.
- The links are personal and user queues. No person name from this grid is test data.

### Knowledge Articles

- Sitemap: **Knowledge Articles**.
- View that loaded: **My Active Articles**. Rows: 0.
- Search: **Knowledge Article Filter by keyword**.
- Columns: Article Public Number, Title, Status, Creation Mode, Major Version Number, Minor Version Number, Knowledge Article Views, Modified On, Language.
- The view menu includes All Articles, Published Articles, Active Articles, and Draft Articles.
- View **All Articles** loads heading **All Articles** with the same columns. Rows: 31 on 2026-11-16 gap-closure pass. **New** is present on the grid.

## Customer Service Hub — area Scheduling

Sitemap labels seen: Facilities/Equipment, Resource Groups, Services, Service Activities, Scheduling, Settings, Sites, Business Closures.

### Facilities/Equipment

- This is the page that loaded for the Scheduling area.
- View that loaded: **Local Facilities/Equipment**.
- Search: **Facility/Equipment Filter by keyword**.
- Columns: Name, Business Unit.
- **New** creates a Facility/Equipment record.
- Rows on **Local Facilities/Equipment**: 0 (2026-11-16 gap-closure pass).
- Resource Groups, Services, Service Activities, Scheduling, Settings, Sites, and Business Closures were sitemap labels only on 2026-10-27. The pages that loaded on 2026-11-16 are in **Opened 2026-11-16**.

## Customer Insights

On 2026-10-27 the published apps page listed 23 apps. **Customer Insights** was not among them. The app launcher recheck on the same date also had no Customer Insights tile.

On 2026-11-16 Published Apps listed 24 apps. **Customer Insights** was still not among them. No sitemap is recorded for Customer Insights.

## Opened 2026-11-16

Signed-in browser at `https://heartstreamworkshop.crm.dynamics.com/`. This section records pages opened that day, including prefixed dummy rows that were created and removed. **New**, **New Case**, and **Save** may be used on mapping and Playwright execution tours when a case or gap needs them; use prefix `HS-MAP-20261116` (or the run date) and delete dummy rows before finishing unless the gap documents a blocking error.

Published Apps listed 24 tiles. **Customer Insights** was not one of them.

### Sales Hub — area Sales

The sitemap also showed group **Product Configuration**: Products, Product Categories, Price Lists, Price List Items.

#### Dashboards

- Group: My Work. Sitemap: **Dashboards**.
- Page title: **Sales Activity Dashboard - Dynamics 365**. Heading: **Sales Activity Dashboard**.
- Page text: **This dashboard has 6 components.**
- Visible components: **My Open Opportunities** (Sales Pipeline, **No data available.**) and **My Goals for This Period** (Percentage Achieved, **No data available.**).
- Commands on those components: Share, Refresh, View Records, Expand Chart.
- No **New**, **Save**, or **Delete**.

#### Activities

- Group: My Work. Sitemap: **Activities**.
- View: **My Activities**. Search: **Activity Filter by keyword**.
- Columns: Activity Type, Subject, Regarding, Priority, Start Date, Due Date.
- Filters: Due, Activity Type.
- Empty text: **We didn't find anything to show here.** Rows: 0 before the dummy, and 0 after it was deleted.
- There is no command named **New**. Create commands in the overflow: Task, Email, Appointment, Phone Call, Letter, Fax, Service Activity, Campaign Response, Other Activities.
- Other commands: **CC_AnchorShellGridControl_DisplayName**, More commands for Activity, Share, Show Chart, Delete (**Delete these Activities. This action cannot be undone.**), Refresh, Email a Link, Run Flow, Run Report, Excel Templates, Export to Excel, Import from Excel, Open Dashboards.
- Task form: tabs TASK, Related. Required: Subject. Fields: Subject, Description, Regarding, Duration (default **30 minutes**). Header after save: Priority Normal, Due, Activity Status Open, Owner.
- Task commands used: Save, then More commands for Task → Delete. Confirm text: **Do you want to delete this Task? You can't undo, but you can request an admin attempt to recover the Task if needed.**
- Dummy subject `HS-MAP-20261116`. Description was changed to `HS-MAP-20261116 updated` and saved. The row was deleted. Prefix search was empty.

#### Sales Research Agent

- Group: My Work. Sitemap: **Sales Research Agent**.
- Page control name: `msdyn_ProjectSophiaControl.ProjectSophiaControl`.
- Heading: **Sales Research Agent**. Welcome text includes the signed-in first name (e.g. **Hi Santhosh, welcome to the Sales Research Agent**). Subtext: **Your AI-powered research canvas**.
- Prompt: **What would you like assistance with?** Pill buttons: **Pipeline exploration**, **Sales operations**; edit (pencil) control beside the pills.
- Topic cards (carousel): **Review current pipeline and evaluate progress**, **Research opportunities for growth**, **Review funnel** (additional cards via carousel arrows and dots).
- Header icons: Information, profile, Help. Content renders inside an embedded iframe (coordinate clicks required for topic cards).
- No **New**, **Save**, or **Delete**. No entity grid, view selector, or column headers.

#### Competitors

- Group: Sales. Sitemap: **Competitors**.
- View: **All Competitors**. Search: **Competitor Filter by keyword**.
- Columns: Name, Website. Existing row left untouched: Stryker Corporation.
- Commands: Focused view, Show Chart, **New** (**Create a new Competitor record.**), Delete, Refresh, Visualize this view, Email a Link, Run Flow, Run Report, Excel Templates, Export to Excel, Import from Excel.
- Form **New Competitor**. Required: Name. Fields: Website, Street 1, Street 2, Street 3, City, State/Province, ZIP/Postal Code, Country/Region. Tabs: COMPETITOR, OPPORTUNITIES, Related. Header: Ticker Symbol, Reported Revenue.
- Dummy name `HS-MAP-20261116`. Website `https://hs-map-20261116.example`. Deleted from the form. Grid returned to the existing row. Prefix absent.

#### Sales Literature

- Group: Collateral. Sitemap: **Sales Literature**.
- View: **All Sales Literature**. Search: **Sales Literature Filter by keyword**.
- Columns: Title, Subject, Type. Existing row left untouched: HeartStart FRx AED Public Access Sales Guide, Default Subject, Product Sheet.
- Commands: Focused view, Show Chart, **New** (**Create a new Sales Literature record.**), Delete, Refresh, Visualize, Email a Link, Flow, Run Report, Excel Templates, Export to Excel, Import from Excel.
- Form tab General, section INFORMATION. Required: Title, Subject. Type default **Policies And Procedures**. Field: Description. Header: Expiration Date, Employee Contact.
- Subject lookup text used: **Default Subject**.
- After save, tabs General, Related. Dummy title `HS-MAP-20261116`. Deleted. Existing literature row remained. Prefix absent.

#### Installed Bases

- Group: Collateral. Sitemap: **Installed Bases**. Entity `hscrm_installedbase`.
- View: **Active Installed Bases**. Search: **Installed Base Filter by keyword**.
- Columns: Installed Base ID, Serial Number, Product, Distributor or Partner, Warranty Start Date, Warranty End Date, Lifecycle Status, Created On.
- Commands: Show Chart, **New** (**Create a new Installed Base record.**), Delete, Refresh, Excel Templates.
- Form tabs: Summary, Ownership & Location, More Tabs. More Tabs was not expanded.
- Sections: Identification and product, Lifecycle and Status, Software Details, Warranty or Contracts, Data Quality.
- Installed Base ID is read-only. The created id was `HSIB/202611/0008`. Required: Serial Number.
- Other fields on the form: Product, Product Family/Business Line, Manufacture Date, Legacy IB ID, Ownership Stage, Market segment, Vertical, Sales Channel.
- Dummy serial `HS-MAP-20261116`. Legacy IB ID was changed to `HS-MAP-20261116 updated` and saved. The row was deleted. `HSIB/202611/0008` was absent afterward. Rows returned to 17.

#### Service Contracts

- Group: Collateral. Sitemap: **Service Contracts**. Entity `hscrm_servicecontract`.
- View: **Active Service Contracts**. Search: **Service Contract Filter by keyword**.
- Columns: Service Contract No., Contract Start Date, Contract End Date, Status, Created On.
- Commands: Focused view, Show Chart, **New**, Delete, Refresh, Excel Templates.
- Form tab General, then Related after save. Service Contract No. is required and read-only. The created number was `HSSC/202611/0005`.
- Fields: Contract Start Date, Contract End Date (placeholder **M/d/yyyy**), Status.
- Contract Start Date was set to `11/16/2026` and saved. That number was deleted. `HSSC/202611/0005` was absent afterward.

#### Product Categories

- Group: Product Configuration. Sitemap: **Product Categories**. Entity `msdyn_productcategory`.
- View: **Active Product Categories**. Search: **Product Category Filter by keyword**.
- Columns: Category Code, Name, Parent Code, Level, Sort Order, URL Key, Featured Product Number. Rows: 932.
- Commands: Focused view, Show Chart, **New**, Delete, Refresh, Excel Templates.
- Form tab General. Required: Name, Owner, Hierarchy. Fields: Friendly Category Name, Parent Code, Description, Parent Product Category, Keywords, Is Tangible Product (default No).
- Hierarchy lookup title: **Product Category Hierarchies**. The selected value was **AED Device Hierarchy**. The page said **AED Device Hierarchy added.**
- First save text: **Hierarchy: Required fields must be filled in.**
- After the hierarchy was selected, save showed a Business Process Error: **Dual Write core application error**, **Unable to write to Finance and Operations apps**, **Write failed for entity Product categories with unknown exception**, **Root node already exists**.
- The unsaved form was discarded. No `HS-MAP-20261116` category remained.

#### Price Lists

- Group: Product Configuration. Sitemap: **Price Lists**.
- View: **Active Price Lists**. Search: **Price List Filter by keyword**.
- Columns: Name, Currency, Start Date, End Date. Rows before the dummy: 8. Existing rows were not edited.
- Commands: Focused view, Show Chart, **New**, Delete, Refresh, Excel Templates.
- Form tabs: General, Role prices, Role price markups. Required: Name, Context (default Sales), Currency (US Dollar).
- Dummy name `HS-MAP-20261116`. Description was changed to `HS-MAP-20261116 updated` and saved. Deleted. Rows returned to 8. Prefix absent.

#### Price List Items

- Group: Product Configuration. Sitemap: **Price List Items**.
- View: **All Price List Items**. Search: **Price List Item Filter by keyword**.
- Columns: Product Number, Name (Price List), Amount, Currency, Unit. The last header was an icon with no text name.
- Rows: 18. Existing rows were not opened or deleted.
- Grid commands: Focused view, Show Chart, More commands for Price List Item, Delete, Refresh, Visualize, Email a Link, Run Flow, Run Report, Excel Templates, Export to Excel, Import from Excel, Share, Edit columns, Edit filters.
- No **New** on the Price List Item command bar. Global header **More commands → New → Create a new record** opens a multi-entity quick-create list that does not include Price List Item (2026-11-16 gap-closure pass).

#### Forecasts

- Group: Performance. Sitemap: **Forecasts**.
- Page title: **Dynamics 365 Sales Forecasting Grid**.
- Page text: **Either you don't have access to any forecast configuration or your organization has not configured it. Below shown in the list is a virtual forecast configuration for the current month.**
- Heading: **My FY2026 November forecast**. Period: **FY2026 November (Nov 01, 2026 - Nov 30, 2026)**.
- Columns: User, Quota, Won, Committed, Best case, Pipeline, Lost, Omitted.
- One row, amount columns **$0.00**.
- Commands: Learn more, Edit columns. No **New**, **Save**, or **Delete**.

### Sales Hub — other areas

These areas were opened and not saved.

#### App Settings

- Area button opened page title **Overview**.
- Sitemap labels: Home, Recent, Pinned, General Settings, Overview, Dynamics 365 AI hub, Copilot, Lead + opportunity management, Productivity tools, Chat and collaborate, Teams Meetings (preview), Linkedin integration, Org chart, Visual hierarchy, Sales usage reports, Teams calls, Opportunity pipeline view, SMS providers, Data improvement, Duplicate detection, Email validation, Sales Administration, Sales Territories, Marketing Settings, Product Catalog, Product Catalog Settings, Families and products, Discount Lists, Price Lists, Unit Groups, Performance management, Goal Settings, Goals, Goal Metrics, Rollup Queries, Forecast configurations, App Extensions, Partner Apps.
- Main text: **Sales settings**, **Find the settings you need**.
- Cards: Dynamics 365 AI hub (badge **New**), Copilot, Lead + opportunity scoring, Forecasting.
- The **New** badge was not clicked. No record was saved.

#### Sales Insights settings

- Page title: **Sales Insights settings - Overview - Microsoft Dynamics 365**.
- Sitemap: Home, Recent, Pinned, Sales Insights, Global settings.
- Also listed: Overview, Sales accelerator, Workspace, Sequences, Work assignment, Assistant studio, Insight cards, Productivity, Conversation intelligence, Insights (preview), Auto capture, Email engagement.
- Text: **Sell smarter with AI-driven insights**.
- Not saved.

#### Personal settings

- Area button: **Personal settings (change area)**.
- Sitemap chrome: Home, Recent, Pinned.
- Sitemap labels: Personal settings, Insights, Email templates, Email signatures, Calendar, Text message templates, Sales agents.
- 2026-11-16 help pass: switching to **Personal settings** does not set a distinct browser title. Click **Insights** under this area.
- Page title after **Insights**: **Sales Insights settings - Assistant - Insight cards - Microsoft Dynamics 365**.
- Tabs: **Insight cards**, **Conversation intelligence**.
- **Insight cards** heading: **Manage insight cards**. Search placeholder: **Search**.
- Commands: **Turn off cards**, **Turn on cards**.
- Grid columns: toggle column, **Card name**, **High priority**.
- Sample card names on the grid: Recent meeting, Missed closed date, Close date coming soon, Email opened, Upcoming meeting, No activity with account.
- Section text: **Undo toast notification**; field **The undo notification will appear for**.

#### Help and Support

- Area button: **Help and Support (change area)**.
- Sitemap chrome: Home, Recent, Pinned.
- Sales Hub sitemap labels: **Resources**, **Help Center**, **Dynamics 365 Community**, **Submit an Idea**.
- In-app pane: **Resources** and **Help Center** clicks did not replace the prior main pane (e.g. Leads grid or Insight cards) in the same tab.
- **Help Center** opened a new browser tab: page title **Dynamics 365 Sales documentation | Microsoft Learn**, URL `https://learn.microsoft.com/en-us/dynamics365/sales/`. External docs controls include **Open search**, **Welcome to Dynamics 365 Sales**, **Manage leads**, **Manage opportunities**.

#### Customer Service Hub — Help and Support

- Area button: **Help and Support (change area)** on Customer Service Hub (`a9bea9a8-a199-f111-b8da-7ced8d70f0f9`).
- Sitemap labels: **Resources**, **Help Center**, **Community**, **Ideas**, **Support**, **Learning Path**, **Content Library** (Sales Hub uses **Dynamics 365 Community** and **Submit an Idea** instead of **Community** and **Ideas**).
- After area switch the content pane stayed on **Tier 1 Dashboard** until a leaf opens external help (not toured).

### Customer Service Hub — area Service

Live sitemap: Home, Recent, Pinned, My Work (Dashboards, Activities), Customers (Accounts, Installed Bases, Contacts, Parties, Social Profiles), Service (Cases, Queues), Insights (Customer Service historical analytics, Knowledge analytics), Knowledge (Knowledge Articles, Knowledge Search), Customer Assets (IoT Alerts), Templates (Email templates, Email signatures).

Home, Recent, and Pinned are chrome. There was no separate sitemap item named **Customer Assets** besides that group.

**Dashboards** opened **Tier 1 Dashboard**, already recorded above.

#### Activities

- View: **My Activities**. Search: **Activity Filter by keyword**. Rows: 0.
- Columns: Activity Type, Subject, Regarding, Priority, Start Date, Due Date.
- No second activity dummy. The Sales Hub task was the one dummy for this entity.

#### Accounts

- View: **My Active Accounts**. Search: **Account Filter by keyword**. Rows: 0.
- Columns: Account Name, Company, Account Number, Main Phone, Address 1: City, Primary Contact, Email (Primary Contact).
- No second account dummy.

#### Installed Bases

- View: **Active Installed Bases**. Search: **Installed Base Filter by keyword**. Rows: 17. Prefix absent.
- Columns match the Sales Hub grid. No second installed-base dummy.

#### Contacts

- View: **My Active Contacts**. Search: **Contact Filter by keyword**. Rows: 0.
- Columns: Full Name, Email, Company Name, Business Phone.

#### Parties

- View: **All Parties**. Search: **Party Filter by keyword**. Rows: 1882.
- Columns: Party Number, Party Type, Name, First Name, Last Name, Known as, Search Name, Language, Created On.
- Existing party rows were not opened.

#### Social Profiles

- View: **Active Social Profiles**. Search: **Social Profile Filter by keyword**.
- Columns: Social Channel, Profile Name, Customer, Blocked, Influence Score. Rows: 0.
- Empty text: **We didn't find anything to show here.**
- Commands: Show Chart, Refresh, Delete, Excel Templates. No **New**.

#### Customer Service historical analytics

- Page title: **Customer Service historical analytics - Insights - Dynamics 365**.
- Embedded report iframe title: **Summary Report**.
- No **New**.

#### Knowledge analytics

- Page title: **Knowledge analytics - Insights - Dynamics 365**.
- Embedded report iframe title: **Search term insights Report**.
- No **New**.

#### Knowledge Search

- Page title: **Knowledge search - Knowledge - Microsoft Dynamics 365**.
- Controls: **Search knowledge articles**, **Filter applied. Select to open or close filter pane.**, **Sort search results by**.
- No **New** and no column headers.

#### IoT Alerts

- View: **Primary alerts**. Search: **IoT Alert Filter by keyword**.
- Columns: Description, Alert Type, Alert Time, Alert Status, Customer Asset, Account (Customer Asset). Rows: 0 before the dummy.
- Empty text: **We didn't find anything to show here.**
- Commands: Focused view, Show Chart, **New** (**Create a new IoT Alert record.**), Delete, **Open processes**, Refresh, Excel Templates.
- Form: Owner, process **IoT Alert to Case Process**. Required: Description. Alert Type default **Anomaly**. Fields: Alert Token, Alert Time, Alert URL, Customer Asset, Device ID, Hierarchy, Alert Data.
- Dummy description and Alert Token `HS-MAP-20261116`. Description was changed to `HS-MAP-20261116 updated` and saved. Deleted. Rows: 0. Prefix absent. **Create Case** was not clicked.

#### Email templates

- Sitemap label **Email templates**. Page: **Email Templates All Email Templates**.
- Search: **Email Template Filter by keyword**.
- Columns: Title, Template Type, Viewable By, Language, Reply Rate, Open Rate, Sent email count, Recommended. Rows: 49.
- Commands: Show Chart, Delete, Refresh, Excel Templates. No **New**. Existing templates were not deleted.

#### Email signatures

- Page: **Email Signatures My Email Signatures**.
- Search: **Email Signature Filter by keyword**.
- Columns: Title, Is Default, Viewable By, Language, Owner. Rows: 0.
- Empty text: **We didn't find anything to show here.**
- Commands: Show Chart, **New** (**Create a new Email Signature record.**), Delete, Refresh, Excel Templates.
- Form: Name required, Language required (default **English (United States)**), Set as default (left **No**), Owner, Signature editor.
- Dummy name `HS-MAP-20261116`. Editor text `HS-MAP-20261116 updated`. Deleted. Rows: 0. Prefix absent.

### Customer Service Hub — area Scheduling

Area button: **Scheduling (change area)**.

Sitemap: Home, Recent, Pinned, group **Scheduling** (Facilities/Equipment, Resource Groups, Services, Service Activities, group **Tools**), group **Settings** (Sites, Business Closures).

**Tools** is a group. Its item is **Scheduling**, which opened the Service Calendar below. **Settings** is a group. Its items are **Sites** and **Business Closures**. No settings form loaded. Facilities/Equipment was already recorded and was not opened again.

#### Resource Groups

- View: **Local Resource Groups**. Search: **Resource Group Filter by keyword**.
- Columns: Name, Business Unit. Rows: 0.
- Commands: Show Chart, **New** (**Create a new Resource Group record.**), Delete (**Delete these Resource Groups. This action cannot be undone.**).
- Form required: Name, Business Unit Id. Field: Description.
- Business Unit selected from the lookup: **HSUS**. The page said **HSUS added.**
- Dummy name `HS-MAP-20261116`. Description was changed to `HS-MAP-20261116 updated` and saved. Deleted. Confirm text: **Do you want to delete this Resource Group?** Rows: 0. Prefix absent.

#### Services

- View: **Active Services**. Search: **Service Filter by keyword**.
- Columns: Name, Duration. Rows: 0 before the dummy.
- Commands: Show Chart, **New** (**Create a new Service record.**), Delete (**Delete these Services. This action cannot be undone.**).
- Form required: Name, Initial Status Reason (value **Reserved**). Fields: Description, Default Duration, Start Activities Every.
- After the first save the page said: **Required resources have not been selected for one or more selection rules. To complete the rules, click Required Resources.**
- Dummy name `HS-MAP-20261116`. It was deleted after the service activity below. Active Services then showed Rows: 0. Prefix absent.

#### Service Activities

- View: **My Service Activities**. Search: **Service Activity Filter by keyword**.
- Columns: Subject, Regarding, Customers, Resources, Service, Site, Priority, Scheduled Start, Scheduled End. Rows: 0.
- There is no command named **New**. Overflow create commands: Task, Email, Appointment, Phone Call, Letter, Fax, Service Activity, Campaign Response, Other Activities. Also: Delete, Refresh, Email a Link, Flow, Run Report, Excel Templates, Export to Excel, Import from Excel.
- Form **New Service Activity**. Required: Subject, Service, Status, Start Time, End Time.
- The form filled Start Time `11/16/2026` `7:00 AM` and End Time `11/16/2026` `8:00 AM`. Service selected: `HS-MAP-20261116`. The page said **HS-MAP-20261116 added.**
- Save showed **Scheduling Alerts** and **No resources have been selected for this activity.** The button used was **Ignore And Save**.
- Location was changed to `HS-MAP-20261116 updated` and saved. Deleted from More commands for Service Activity. Confirm applied to that titled record. Rows: 0. Prefix absent.

#### Scheduling

- Sitemap item under **Tools**. Page title: **Service Calendar - Dynamics 365**.
- Web resource `Service/ServiceCalendar/index.html`.
- Calendar controls: **Filters**, **Service Activity**, **Appointment**, **Previous date range**, **Select date**, **Next date range**, **View mode**, **Hourly view**, **Legend**, **Refresh**, **Sort**.
- Selected date range text: **Currently selected date range is from 11/16/2026 to 11/22/2026**.
- Pager text: **Currently displaying records 1 through 50 of 384**.
- Day headings included **Monday - 11/16/2026** through **Sunday - 11/22/2026**.
- No command named **New**, **Save**, or **Delete**. Existing calendar rows were not opened.

#### Sites

- View: **All Sites**. Search: **Site Filter by keyword**.
- Columns: Name, Main Phone. Rows: 0.
- Commands: Focused view, Show Chart, **New** (**Create a new Site record.**), Delete (**Delete this Site. This action cannot be undone.**).
- Form required: Name. Fields: Main Phone, Other Phone, Fax, Email.
- Dummy name `HS-MAP-20261116`. Email was changed to `hs-map-20261116@example.com` and saved. Deleted. Rows: 0. Prefix absent.

#### Business Closures

- Page title: **Business Closure - Dynamics 365**.
- Heading: **Business Closures**. Columns: Name, Start, End, Duration.
- Empty text before the dummy: **No data available.** **0 - 0 of 0**. Also shown: **Refresh related HolidayWrapper and no data is available**.
- Command: **New** (**Create a new business closure record.**).
- Dialog title: **Schedule a Business Closure**. Text: **Specify the name and select the time of the business closure. During this closure, resources cannot be scheduled. However, resources with the 'Do not observe' option selected for 'Business Closures' can be scheduled.**
- Fields: Name, All Day Event, Start, End, Duration. Start was **11/16/2026**. End was **11/17/2026**. Duration was **1 day**.
- The saved row was name `HS-MAP-20261116`, start **11/16/2026 12:00 AM**, end **11/17/2026 12:00 AM**, duration **1 day**.
- With that row selected, commands included **Edit** (**Edit this business closure.**) and **Delete** (**Delete this business closure. This action cannot be undone.**).
- Confirm text: **Do you want to delete this business closure? You can't undo this action.**
- After the prefixed row was removed, reload showed **No data available.** and **0 - 0 of 0**. Prefix absent.

### Gap-closure pass 2026-11-16 (browser re-tour)

Signed-in browser. Prefix policy **HS-MAP-20261116**. No new durable dummy rows were saved on this pass (Price List Item create path absent; Product Categories not re-attempted).

Closed mapping gaps (recorded in main sections and above):

- Sales Hub **Contacts** columns and row counts (My Active 0; All Contacts 170).
- Sales Hub **Leads** columns and **All Leads** row count 21 after **Read Only Grid**.
- Sales Hub **Opportunities** row counts (My Open 0; All Opportunities 24).
- Customer Service Hub **Knowledge Articles** view **All Articles** (Rows 31).
- Scheduling **Facilities/Equipment** row count (Rows 0).
- **Customer Assets** sitemap: group only; leaves **IoT Alerts** and (on 2026-11-16 CS sitemap) a second **Customer Assets** label with no separate entity grid.
- **Settings** sitemap group: leaves **Sites** and **Business Closures** only (no generic settings form).

Still open (see `artifacts/intake/mapping-gaps.xlsx` CRM rows):

- Price List Items: no grid **New**; global quick create excludes Price List Item.
- Product Categories: Dual Write save error on new category.
- Forecasts: virtual forecast configuration only.
- Social Profiles and Email templates: no grid **New**.
- Knowledge Search: search UI only, no article grid.
- Customer Insights: not in Published Apps (24 tiles, 2026-11-16).
- Sales Research Agent: canvas controls mapped; not an entity list for Playwright column steps.

Closed on 2026-11-16 help pass (sitemap recorded; not gap rows):

- Sales Hub and Customer Service Hub **Help and Support** area labels and leaves.
- Sales Hub **Personal settings** area **Insights → Insight cards** grid controls.

Dummy deleted: **yes** (no HS-MAP rows created on this pass).

### Opened 2026-11-18

Signed-in Sales Hub. No records were created or saved.

- Account **Cascade Regional Medical Center**: **More Tabs** → **Audit History**. Columns: Changed Date, Changed By, Event, Changed Field, Old Value, New Value.
- Contact **Abraham McCornick**: **More Tabs** → **Audit History**. Filter **Filter on** loaded **All Fields**. Columns match the account grid.
- The Audit History grid does not show a retention period or an access-policy setting.

## Opened 2026-11-17

Signed-in browser at `https://heartstreamworkshop.crm.dynamics.com/`. Prefix `HS-MAP-20261117`. Sales Hub (`ee7be923-bc99-f111-b8da-7ced8d70f0f9`) was already open. The supplied Customer Service Hub link opened **Tier 1 Dashboard**. ZINFI was not opened. The Customer Service Hub sitemap leaves matched the 2026-11-16 list. No sitemap item was named ZINFI.

### Sales Hub — Lead form

**New** on Leads opens **New Lead**. Form name control: **Lead Form**. Tabs: **Summary**, **Details**, **Files**. After save, **Related** is also on the tab bar.

Summary sections: **Contact**, **Company**, **Up next**, **Timeline**, **Who Knows Whom**.

Summary fields: Topic (required), Type, First Name, Last Name (required), Job Title, Business Phone, Mobile Phone, Email, Company (lookup, required), Account Name, Website, Street 1, Street 2, Street 3, City, State/Province, ZIP/Postal Code, Country/Region, **Get Directions**.

Type options: **---**, **Item based**, **Work based**. Type tooltip: **Whether the Opportunity created when qualifying this Lead is for an Item- based or a Work-based sale**.

Details sections: **Lead information**, **Marketing information**, **Contact method**.

Lead information fields: Description, Industry, Annual Revenue, No. of Employees, SIC Code, Currency. Currency on the new lead was **US Dollar**.

Industry options: **---**, Accounting, Agriculture and Non-petrol Natural Resource Extraction, Broadcasting Printing and Publishing, Brokers, Building Supply Retail, Business Services, Consulting, Consumer Services, Design, Direction and Creative Management, Distributors, Dispatchers and Processors, Doctor's Offices and Clinics, Durable Manufacturing, Eating and Drinking Places, Entertainment Retail, Equipment Rental and Leasing, Financial, Food and Tobacco Processing, Inbound Capital Intensive Processing, Inbound Repair and Services, Insurance, Legal Services, Non-Durable Merchandise Retail, Outbound Consumer Service, Petrochemical Extraction and Distribution, Service Retail, SIG Affiliations, Social Services, Special Outbound Trade Contractors, Specialty Realty, Transportation, Utility Creation and Distribution, Vehicle Retail, Wholesale.

Marketing information fields: **Source Campaign** (lookup), **Marketing materials**, **Last Campaign Date**. Marketing materials options: **Send**, **Do Not Send**.

Contact method fields: Preferred, Email, Follow email, Bulk email, Phone, Mail. Preferred options: **---**, **Any**, **Email**, **Phone**, **Fax**, **Mail**. Email, Follow email, Bulk email, Phone, and Mail options: **Allow**, **Do Not Allow**.

**More Header Editable Fields** flyout: **Lead Source**, **Rating**, **Status**, **Owner** (required). On a new lead, Rating was **Warm**, Status was **New**, Owner was the signed-in user.

Lead Source options: **---**, Advertisement, Employee Referral, External Referral, Partner, Public Relations, Seminar, Trade Show, Web, Word of Mouth, Other.

Rating options: **---**, **Hot**, **Warm**, **Cold**.

Status options on the unsaved lead: **New**, **Contacted**.

Unsaved command bar: **Save (CTRL+S)** (**Save this Lead.**), **Save & Close**, **New** (**Create a new Lead record.**), **Run Flow**.

Saved lead command overflow (**More commands for Lead**): New, Delete (**Delete this Lead. This action cannot be undone.**), Refresh, **Check Access**, **Process** (**Process Control Menu.**), **Sequences**, **Disqualify**, **Assign**, **Add to Marketing List**, Follow, Run Flow, Word Templates, Run Report.

**Process** adds **Qualify** and **Switch Process** (**Switches the process.**).

Qualify label: **Create a new opportunity with an account or a contact using information from this lead. When the lead is converted, it is saved as qualified in the Closed Leads view.**

Disqualify label: **Disqualify the lead and close it. When the lead is converted, it is saved as disqualified in the Closed Leads view.** Disqualify opens a submenu: **Lost**, **Cannot Contact**, **No Longer Interested**, **Canceled**. Choosing **Canceled** set Status to **Canceled**.

Assign dialog title: **Assign Lead**. Text: **You have selected 1 Lead. To whom would you like to assign it?** Controls: **Assign to Me**, **User or team**. Buttons: **Assign**, **Cancel**.

After Status is **Canceled**, the overflow shows **Reactivate Lead** (**Reactivate this lead to make it active and continue working on it.**). Reactivate set Status back to **New**.

Saved lead also shows **Stakeholders** and **Competitors** on Summary, a Copilot **Summary** with **See full summary**, and timeline controls **Enter a note...**, **Create activity**, **Search timeline**. One timeline row was **Auto-post**.

The lead form that loaded has no field named Budget, Purchase Timeframe, Purchase Process, Partner, Region, or Score. Those purchase and forecast fields are on the opportunity form below.

### Qualify

Dialog title: **Qualify lead**. Text: **Create or link related records for this lead.**

On the dummy lead the dialog showed:

- Account: **No Account will be created upon qualification**
- Contact: **HS-MAP-20261117**. **Contact will be automatically created as per org settings.**
- Opportunity: **Opportunity 1** / **HS-MAP-20261117**. **Opportunity will be automatically created as per org settings.**

Buttons: **Close**, **Qualify**.

After **Qualify**, the pane title was **Lead qualified**. Text: **The following records have been linked.** Linked rows: Contact **HS-MAP-20261117** and Opportunity **HS-MAP-20261117**. Button: **Finish**.

### Opportunity opened from that qualification

Title **HS-MAP-20261117**. Business process: **Project Service - Opportunity Sales Process**. Stages: **Develop** (current), **Propose**, **Order Promised** (**Locked**), **Order Booked** (**Locked**), **Sales Recognized**. Stage moves: **Move to the previous stage** (Disabled on Develop), **Move to the next stage**.

Tabs: **Summary**, **Product line items**, **Quotes**. The unsaved new-opportunity form also showed **Files**.

Summary fields: Topic (required), Contact, Budget Amount, Currency (required, **US Dollar**), Purchase Timeframe, Purchase Process, Forecast Category (value **Pipeline**), Company (required, **HSUS**), Description.

Header flyout: Account, Est. Close Date, Est. Revenue, Owner (required).

Purchase Timeframe options: **---**, Immediate, This Quarter, Next Quarter, This Year, Unknown.

Purchase Process options: **---**, Individual, Committee, Unknown.

Forecast Category options: **---**, Pipeline, Best case, Committed, Omitted, Won, Lost.

Command overflow: New, **Close as won** (**Close this opportunity as won and update the status reason.**), **Close as lost** (**Close this opportunity as lost and update the status reason.**), **Copy opportunity**, **Recalculate**, Sequences, Word Templates, Check access, Refresh, Delete (**Delete (CTRL+D) Delete these Opportunities. This action cannot be undone.**), Process, Run Flow, Assign, Follow, Run Report.

Quotes tab subgrid: **No data available**, **0 - 0 of 0**. Overflow: **New Quote** (**Create a new Quote record.**), **Add New Quote** (**Add a related Quote to this record.**), Run Flow, Excel Templates, **Export Quotes**, **See all the entity records you have access to**.

Clicking **New Quote** on that subgrid loaded **New Opportunity** (`etn=opportunity`, no id). That form was not saved.

### Quotes grid and Project Quote form

Quotes grid view: **My project service quotes**. **New** is in **More commands for Quote**: **Create a new Quote record.** Also: Delete, Refresh, Visualize this view, Email a Link, Run Flow, Run Report, Excel Templates, Export to Excel, Import from Excel, Open Dashboards, Show As, Show Chart.

**New** opens form **Project Quote Information**, title **New Quote**. Tabs: **Details**, **Project lines**, **Pricing**, **Analysis**.

Details fields: Name (required), Customer (lookup), Account manager, Product price list, Currency (required, **US Dollar**), Status reason, Requested date, Expiration date. Status reason on the new quote: **In Progress**.

Customer lookup results listed **Accounts**. **Contacts** was disabled. The lookup was cancelled. No quote was saved.

Unsaved quote commands: Save, Save & Close, New, and overflow **Look Up Address** (**Select an address and mark it as Bill To, Ship To, or both.**), Run Flow. **Create Order** was not on this command bar.

### Duplicate detection

Saving a second lead with email `hs-map-20261117@example.com` opened **Duplicate records found**.

Text: **Merge to an existing record by choosing a record from matched list and clicking merge. To proceed without merging, click Ignore and save.**

Current record columns: Name, Account Name, Email, Business Phone. Matched section: **Duplicates found: Lead (1)**. Matched columns: Name, Email, Modified On. Buttons: **Ignore and save**, **Merge**, **Cancel**. **Ignore and save** kept the second lead.

App Settings sitemap **Duplicate detection** (`MscrmControls.LeadHygiene.LeadHygieneSettingsControl`) title area **Duplicate detection**. The switch was **Off**. Banner: **There is another duplicate detection setting activated at Settings > Data management > Duplicate detection rules. It is recommended to keep one such setting enabled at a time for optimal user experience.**

Note on that page: **This feature currently works only with standard Dataverse columns and with Dataverse search.** Rules listed under the Off switch: **Same email address**, **Same phone number**, **Similar name and company name**, **Similar name and the same email domain**. The switch was not changed.

### Sequences

**Sequences** on the lead opens **Connect lead to sequence**. Text: **Select the sequence that you want to connect to the lead.** Labels: **Sequences**, **Connected sequences**, **Create new sequence**, **Refresh**. Columns: Name, Record type, Max. steps, Owner, Last modified, Modified by, Tags. Rows that loaded: **Channel Partners Lead Followup** (Lead, 2 steps) and **AED Opportunity Discovery & Qualification** (Lead, 6 steps; text **The goal of this sequence is to meet prospects and understand their needs and requirements.**). Footer: **Select a sequence for preview**. Buttons: **Connect**, **Cancel**. Cancel was used. No sequence was connected.

### Check Access

**Check Access** on the lead opens a pane with **User details**, **Who has access**, and **Overall Access** **Read, Write, Create, Delete, Append, AppendTo, Assign, Share**. Columns: Role name, Access summary, Related record, Team, Business unit, Access level. Roles listed for the signed-in user, each **Directly assigned** on business unit **heartstreamworkshop** with that same access: **Sales Manager**, **System Administrator**, **System Customizer**, **Customer Service Representative**. Button: **Ok**. No field named Region was on this pane.

### App Settings — Lead + opportunity management

Page title **Lead + opportunity management**. Tabs: **Lead qualification**, **Opportunity management**.

Lead qualification: **Try the new lead qualification experience.** Switch was Yes. **Choose who creates related records during lead qualification.** Record types Account, Contact, and Opportunity were **Automatic** (Seller unchecked). **Lead qualification details**: **Once a seller qualifies a lead, let Copilot summarize its key info.** That checkbox was checked. Buttons: Save, Cancel. Nothing was saved.

Opportunity management: **Copy Opportunity** / **Show ´Copy opportunity´ button** was Yes. **Opportunity Closing** / **Custom fields on closing form** was No. Nothing was saved.

### App Settings — Lead + opportunity scoring

Overview card **Lead + opportunity scoring**. Card text: **Harness the power of AI to insights of deals most likely to close.** Expanded card text: **1500 scored records per month are included with your plan.** Links: **Quick setup**, **See how it works**.

**Quick setup** pane title: **Lead and opportunity scoring quick setup**.

**Predictive lead scores**: **You need at least 40 qualified and 40 disqualified leads that were created in the past 2 years to enable predictive lead scoring.** **Create and publish** was disabled. Link: **Go to advanced lead score settings**.

**Predictive opportunity scores**: **You need at least 40 opportunities closed as won and 40 closed as lost that were created in the past 2 years to enable predictive opportunity scoring.** **Create and publish** was disabled. Link: **Go to advanced opportunity score settings**.

Note: **Lead and opportunity scores appear automatically in the sales accelerator work list and in the predictive score component on the Sales Insights forms. To see the component on other forms, you'll need to add it in the Power Apps form designer.**

The advanced lead link opened **Sales Insights settings - Lead scoring**. Heading **Predictive lead scoring**. Fields: **New model name**, **Business process flow** (**None**), **State option set** (**Status(statecode)**), **Qualified Value** (**Qualified (statecode=1)**), **Disqualified Value** (**Disqualified (statecode=2)**), **Filter column** (**None**), **Filter values**, **Train with leads from the past** (**2 years**). Train-window options: **3 months**, **6 months**, **1 year**, **18 months**, **2 years**. Text: **You need at least 40 qualified and 40 disqualified leads that were created in the past 2 years to create a model.** Button: **Get started**. **Get started** was not clicked. No control on this page was named Sales Ready, Nurture, Low Priority, or a 70 / 40 score band.

### Customer Service Hub dashboard from the supplied link

URL dashboard id `d201a642-6283-4f1d-81b7-da4b1685e698`. Page title **Tier 1 Dashboard - Dynamics 365**. Heading **Tier 1 Dashboard**. Commands: **Show Visual Filter**, **Share**. Stream text: **Tier 1 Dashboard, Stream view has views and queues for Cases, filtered by Created On for This Quarter**. Visible components: **Active Cases** (Filtered 21), **My Resolved Cases**, **My Draft Emails**, **My Activities**, **Copilot**.

### Dummy rows

Created and removed: two leads (topics `HS-MAP-20261117` and `HS-MAP-20261117-DUP`), the qualified opportunity `HS-MAP-20261117`, and the contact `HS-MAP-20261117`. Reopening those record ids showed **Record Is Unavailable** / **The requested record was not found.** All Leads filtered by `HS-MAP-20261117` showed **no data available**.

The qualification also created party **PAR-00001291**, entity `msdyn_party`, id `58dd129f-76e2-f111-84e8-6045bd03d461`, Party Type **Person**, name **HS-MAP-20261117**. Delete from the grid and from the form both returned **Business Process Error** / **Dual Write core application error** / **Unable to write to Finance and Operations apps** / **Write failed for entity DirPartyContactV3Entity** / **Field 'Party ID' must be filled in.** The party row was still on **All Parties** after that error. It was not deleted. No quote was saved. **Get started** on lead scoring was not clicked.

## Opened 2026-11-19

Signed-in Sales Hub. No records were saved. Close dialogs were cancelled.

Opened opportunity **AED Expansion Project Cascade Medical Center**, id `c2c29c46-6b2c-42ed-8ad4-97bc36101995`. Header: Account **Cascade Regional Medical Center**, Est. Close Date **10/31/2026**, Est. Revenue **$4,945.00**, Owner **Ashwini Banerjee**.

Business process **Project Service - Opportunity Sales Process**. Header **Active for 37 days**. Stages in order: **Develop**, **Propose** (current, duration **(37 D)**), **Order Promised** (locked), **Order Booked** (locked), **Sales Recognized**. Button **Move to the next stage**.

Summary fields: Topic (required), **Contact** (**Wilson Chew**), Budget Amount, Currency (required, **US Dollar**), Purchase Timeframe **This Quarter**, Purchase Process **Committee**, Forecast Category **Committed**, Company (required, **HSUS**). There is no field named Lead, Primary contact, Selling Partner, ZINFI Opportunity / Deal ID, Market Segment, or Vertical.

Tabs: **Summary**, **Product line items**, **Quotes**, **Files**, **Related**.

**Product line items** columns: Product name, Property Configuration, Unit, Price per unit, Quantity, **Manual Discount Amount**, Extended amount. Command **Add product** (**Add a related Product to this opportunity**).

**Quotes** tab columns: Company, Quote Number, Name, Status, Total amount, **Effective from**, **Effective to**, Created On. Command **New Quote** (**Create a new Quote record.**).

**Related** includes **Audit History**. The Audit History tab was selected. Its grid did not finish loading, so no Audit History columns are recorded for the opportunity.

Command overflow includes **Close as won** and **Close as lost**. Both open dialog **Close opportunity**. Text: **Provide the following information about why this opportunity is being closed.** Fields: **Status reason** (required), **Actual revenue** (required), **Close date** (required), **Competitor**, **Description**. Buttons: **OK**, **Cancel**. **Cancel** was used.

Close as won **Status reason** option: **Won**. Close as lost **Status reason** options: **Canceled**, **Out-Sold**.

Button on the opportunity: **Chat in Teams right here**. That pane was not opened.

Opened competitor **Stryker Corporation**, id `2b15a3a5-f9c2-f111-aaaf-7ced8d701aad`. Tabs: **COMPETITOR**, **OPPORTUNITIES**, **Related**. **Related** includes **Products**. Products columns: Name, Product Number, Description, Status. No rows loaded. No column named product group.

Service contract **HSSC/202610/0004** fields remain Service Contract No., Contract Start Date, Contract End Date, and Status. **Related** includes **Audit History**, **Installed Bases**, and **Background Processes**. No responsible owner, extension, renewal, or reminder control loaded.

### New Contact and New Account

Signed-in Sales Hub. No records were saved. The unsaved forms were left without Save.

**Contacts** opened on view **Active Contacts**. Search: **Contact Filter by keyword**. Columns on that view: Company, Full Name, Email, Company Name, Business Phone. Command **New** (**Create a new Contact record.**). **All Contacts** remains the view with the Status column recorded above.

Unsaved form title: **New Contact**. Commands: **Save** (**Save this Contact.**), **Save & Close** (**Save and close this Contact.**), **New**, **Flow** (**Run a flow for this Contact.**). Header owner is the signed-in user.

Tabs: **Summary**, **Details**, **Associated Organizations**, **Addresses**, **More Tabs**. More Tabs on this unsaved form: **Postal Addresses**, **Electronic Addresses**. **Audit History** was not in that menu. Audit History stays recorded on the saved contact under More Tabs.

Summary section **CONTACT INFORMATION**: **Company** (lookup, value **Heartstream US**), **Party ID**, **First Name**, **Last Name** (required), **Job Title**, **Is Customer** (**No**), **Is Vendor** (**No**), **Is Prospect** (**No**), **Preferred Method of Contact** (**Any**), **Address 1: Street 1**. There is no visible field labeled Account, Country/Region, or business role. A hidden `parentcustomerid` control had no label. The address composite did not show a country label.

**Details** sections: **PERSONAL** (Gender, Marital Status, Spouse/Partner Name, Birthday, Anniversary), **PERSONAL NOTES** (Description), **CONTACT DETAILS** (**Business Phone**, **Mobile Phone**, **Email**), **MARKETING** (**Contact point preferences**), **CONTACT PREFERENCES**, **BILLING**, **SHIPPING**. Contact preference checkbox captions were not read.

The Contacts command bar had no quick create for an account, opportunity, or lead.

**Accounts** command **New** (**Create a new Account record.**) on **My Active Accounts**. Grid columns on that view: Account Name, Company, Account Number, Main Phone, Address 1: City, Primary Contact, Email (Primary Contact).

Unsaved form title: **New Account**. Commands: **Save** (**Save this Account.**), **Save & Close** (**Save and close this Account.**), **New**, **Flow** (**Run a flow for this Account.**). Header owner is the signed-in user.

Tabs: **Summary**, **Project Price Lists**, **Accounting**, **Details**, **More Tabs**. More Tabs on this unsaved form: **Scheduling**, **Associated Contacts**, **Addresses**, **Electronic Addresses**, **Postal Addresses**.

Summary section **ACCOUNT INFORMATION**: **Company** (required, **Heartstream US**), **Party ID**, **Account Name** (required), **Account Number** (required), **Relationship Type**, **Parent Account**, **Ticker Symbol**, **Product Price List**, **Currency** (**US Dollar**). Section **ADDRESS** was present. No source field. No field named legal name. No **Merge** on this command bar. **ZINFI** is not a Sales Hub sitemap item.

**Relationship Type** options: Competitor, Consultant, Customer, Investor, Partner, Influencer, Press, **Prospect**, Reseller, Supplier, Vendor, Other. There is no Accounts view named Prospect.

### Gap-closure pass 2026-11-19

Same signed-in Sales Hub. No records were saved. The opportunity **AED Expansion Project Cascade Medical Center** was opened again. Propose was the current stage and showed **(38 D)**. The stage bar still shows **Develop**, **Propose**, **Order Promised** (locked), **Order Booked** (locked), and **Sales Recognized**.

**Product line items** totals, on that tab: **(-) Discount (%)** and **(-) Discount**. Those labels are Opportunity Discount (%) and Opportunity Discount Amount.

Develop step controls on the form: **Identify Contact**, **Identify Account** (required), **Purchase Timeframe**, **Estimated Budget**, **Purchase Process**, **Identify Decision Maker**, **Capture Summary**. The open Propose flyout shows **Status Reason** and **Total Amount**, and the button **Next Stage**. **Move to the next stage** stays on the stage bar. Order Promised, Order Booked, and Sales Recognized stayed locked. Their flyouts were not opened.

Summary section **Notes pane** contains **Timeline**. The control type is a timeline wall and it is visible.

Opportunity command overflow also includes **Copy opportunity**, **Recalculate**, **Sequences**, **Word Templates**, **Check access**, **Delete**, **Process**, **Run Flow**, **Assign**, **Follow**, and **Run Report**. **Close as lost** was already recorded.

**Check access** opens the pane **Check Access**. Tabs: **User details**, **Who has access**. Field: **User or team**. Columns: **Access summary**, **Related record**, **Team**, **Business unit**, **Access level**. Rows seen for the signed-in user: Sales Manager, System Administrator, and System Customizer are **Directly assigned** in business unit **heartstreamworkshop** with access level Read, Write, Create, Delete, Append, Append to, Assign, Share. Customer Service Representative is **Directly assigned** in the same business unit with access level Read, Share. Buttons: **Close**, **Ok**. **Ok** was used.

**Chat in Teams right here** is a tab on the opportunity. That pane was not opened.

Service contract **HSSC/202610/0004**, form **Information**. Visible fields: Service Contract No., Contract Start Date, Contract End Date, Status. **Owner** is on the form and is hidden. No extension, renewal, or reminder control loaded.
<<<<<<< HEAD
=======

## Opened 2026-12-03

Signed-in Customer Service Hub (`appid` `a9bea9a8-a199-f111-b8da-7ced8d70f0f9`) from the supplied dashboard URL. Dashboard id `d201a642-6283-4f1d-81b7-da4b1685e698`. Page title **Tier 1 Dashboard - Dynamics 365**. Signed-in account manager **# Santhosh Madhavan Andarpillai Krishnakumari**. No record was saved. No Copilot prompt was sent. **Resolve Case**, **Cancel Case**, **Assign**, **Add to Queue**, **Create Child**, **Convert To**, and **To Knowledge Article** were opened only as menu labels and were not run.

### Tier 1 Dashboard

Stream text: **Tier 1 Dashboard, Stream view has views and queues for Cases, filtered by Created On for This Quarter**.

Command bar: **Show Visual Filter** (toggles to **Hide Visual Filter**), **More commands**, **Share**.

**More commands**: **Show Global Filter**, **Switch to Tile View**, **New** (**Create a dashboard.**). That item opens **Create a Dynamics 365 Dashboard** and **Back To Previous Menu**. Also **Set As Default** and **Refresh All**. No dashboard was created.

**Share**: **Email link**, **Copy link**. Neither was used.

Dashboard switcher listbox **Select a view.** Options: **Connected Customer Service Dashboard**, **Customer Service Manager Dashboard**, **Customer Service Operations Dashboard**, **Customer Service Performance Dashboard**, **Customer Service Representative Dashboard**, **Customer Service Representative Social Dashboard**, **Knowledge Manager**, **My Knowledge Dashboard**, **Tier 1 Dashboard** (selected), **Tier 2 Dashboard**. The selected dashboard was not changed.

Date filter button: **Created On : This Quarter 10/1/2026 To 12/31/2026**. Options: **Today**, **Yesterday**, **This Week**, **Last Week**, **This Month**, **Last Month**, **Month To Date**, **This Quarter**, **Last Quarter**, **Custom Time Frame**. The filter was not changed.

**Show Visual Filter** charts that loaded:

- **Cases by Priority**. Doughnut chart with 2 doughnuts: **P1-High** 2, **P2-Medium** 22. **Show Previous** was disabled. **Show Next** did not add another doughnut.
- **Case Mix (By Origin)**. Pie chart. Legend: **(blank)**, **(blank)**, **B2B Portal**, **CFMS**, **Zinfi**. Chart text included **Active Cases** and the sequence **6 3 5 4 6**. Series toggles were pressed for those legend items.

Streams: **Active Cases** (**Filtered**, **Number of Active Cases records: 24**), **My Resolved Cases** (**No data available.**), **My Draft Emails** (**No data available.**), **My Activities** (**No data available.**), **Copilot**.

Active Cases sort control **Sort Records By Modified On**. The loaded order text was **Descending order** / **Modified On**. Sort listbox **Sort**: **Sort by Priority**, **Sort by Case Type**, **Sort by Owner**, **Sort by Brief Summary**, **Sort by Contact**, **Sort by Customer**, **Sort by Status**, **Sort by Modified On**, **Sort by Resolve By SLA Status**, **Close Sort Popup**. The sort was not changed.

Card controls: **Select multiple records to perform bulk actions**, owner link, **More options**, case title link, **Expand list card**. The four cards that loaded:

- **P2-Medium**, case type **Report a device problem, repair or service event**, customer **CFMS**, owner **# Ansar Ali Shaik**, title **Install base Case regarding ALS**, status **On Hold**. The description rendered as stored HTML source. Readable phrases in that source: **Any other problem found on this device? YES** and **Type of service activity * TDE-203**.
- **P1-High**, case type **Get technical help from Heartstream (PSE / Tier 3)**, owner **# Ansar Ali Shaik**, title **High priority case 2**, status **In Progress**.
- **P2-Medium**, case type **Report a device problem, repair or service event**, customer **Zinfi**, owner **# Md Ashif Hussain**, title **Query regarding equipment**, status **In Progress**.
- **P2-Medium**, case type **Something else**, owner **# Anil Kumar Meda**, title **Device is not working**, status **In Progress**.

Right rail tabs: **Chat in Teams right here** (collapsed), **Copilot** (opened, then collapsed). Copilot heading **Customer Support**. Tabs **Ask a question** and **Write an email**. Agent **Agent: Customer Support**. **Intent-based suggestions**: **Suggestions unavailable.** Prompt buttons: **Summarize**, **Ask**, **Discover**, **View prompts**. Text box **Describe what you need** (**2,000 characters remaining**). **Send**. Links **Learn more** and **Read terms**. Banner before it was closed: **Connect Copilot to your organization's knowledge for tailored insights.**

Area switcher **Service (change area)** radios: **Service** (checked), **Scheduling**, **Help and Support**. The area was not changed.

Sitemap leaves on this pass match the 2026-11-16 Service list, including a second **Customer Assets** label under the **Customer Assets** group. Global command **Search** label: **Search for records across multiple entities sorted by relevance.** The search flyout was not opened.

### Cases grid

Sitemap **Cases** opens entity `incident`. Session view **My Active Cases** is marked **Default**. Rows: 0. Empty text: **We didn't find anything to show here.** Status text: **Refresh related Case and no data is available**. Search: **Case Filter by keyword**. Columns: **Brief Summary**, **Case Number**, **Priority**, **Origin**, **Customer**, **Status Reason**, **Created On**. Commands: **Show As**, **Show Chart**, **More commands for Case**, **Share**, **Edit columns**, **Edit filters**.

**More commands for Case** on the grid: **New Case** (**Create a new Case record.**), **Delete** (**Delete these Cases. This action cannot be undone.**), **Refresh**, **Run Report**, **Email a Link**, **Visualize this view** (**Visualize this view in Power BI**), **Run Flow**, **Excel Templates**, **Export to Excel**, **Import from Excel**, **Open Dashboards**.

View search: **Search views 26 results found**. Views: **Active Cases**, **Active Cases from IoT Alert**, **Active Cases Opened in the Last 7 days**, **Active Cases with Parent Child Status**, **Agent Supervisor**, **All Cases**, **All Cases from IoT Alerts**, **Case introduction message view**, **Cases Being Followed**, **Cases for Recent Records**, **Cases I Follow**, **Cases Opened in the Last 7 days**, **Cases Resolved By Me in the last 7 days**, **Cases Resolved in the last 7 days**, **Enhanced Active Cases**, **My Active Cases** (**Default**, checked on arrival), **My Active Cases from IoT Alert**, **My Active Cases Opened in the Last 7 days**, **My Active Cases with Parent Child Status**, **My Cases**, **My Cases for Recent Records**, **My Connections**, **My Resolved Cases**, **My Team Members' Resolved Cases**, **Recent Cases**, **Resolved Cases**, **Manage and share views**.

**Active Cases** status text: **Refresh related Case and found 25 records**. Columns add **Owner** after **Customer**. Visible rows included Amber status light meaning (CAS-01014-Q7M4B5, Northwest Medical Supply), Annual maintenance visit (CAS-01012-P3S7G6, origin **CFMS**, Emerald Health Network), azaz (CAS-01000-K1L6Z0, Alexis Fry, owner Charulata Bendale), Battery drained prematurely (CAS-01013-T6L1H5, origin **Zinfi**, B2B Default Customer), Battery drains too fast (CAS-01025-D8X8H4, origin **Zinfi**, Cascade Regional Medical Center), Battery storage guidance (CAS-01015-Z5R1J6, origin **B2B Portal**, Rainier Medical Partners), Device is not working (CAS-01033-V9H1P6, Air India Company pvt ltd, owner **# Anil Kumar Meda**), Firmware upgrade (CAS-01011-N4M7G3, origin **CFMS**, Pacific MedTech Services Canada), High priority case 2 (CAS-01022-R1Y4K1, **P1-High**, Cascade Regional Medical Center, owner **# Ansar Ali Shaik**), Install base Case (CAS-01003-T2B7S7, B2B Default Customer).

### New Case

**New Case** opens **Case: Case for Interactive experience: New Case**. Form was not saved. Back returned to **My Active Cases**.

Commands: **Save (CTRL+S)** (**Save this Case.**), **Save & Close**, **Save & Route** (**Save and route this case based on the active routing rule set.**), **New** inside **More commands for Case**, **Run Flow**. Also **Open in new window** and **Show form fill assist toolbar**.

Header **More Header Editable Fields**: **Priority** (default **P2-Medium**), **Created On** (read-only, **---**), **Status** (default **In Progress**), **Owner** (required, the signed-in user). Priority options: **--Select--**, **P1-High**, **P2-Medium**, **P3-Low**. Status options: **Investigation**, **In Progress**, **On Hold**, **Waiting for Details**.

Business process **Case Process**. Text **Active for less than one minute**. Stages: **Identify** (current, **(< 1 Min)**), **Investigate**, **Resolve**. **Move to the previous stage** was **Disabled** on Identify. **Move to the next stage** was present.

**Identify** flyout: **Find Customer** (required), **Find Contact**.

**Investigate** flyout: heading **Inactive**, **Escalated?** **No**, **Assign to Others** (required, signed-in user).

**Resolve** flyout: heading **Inactive**, **Pin the stage flyout. Stage: Resolve.**, **Close**. No extra field label loaded in that flyout.

Tabs: **Summary**, **Details**, **Case Relationships**, **SLA**. Side tabs: **Recent cases and Entitlements**, **Knowledge**, **Similar Cases**.

Summary fields: **Brief Summary** (required), **Case Number** (read-only), **Subject** (**Look for subject**), **Customer** (required lookup), **Origin**, **Product** (lookup), **Entitlement** (lookup), **Description**. Timeline text: **Almost there**, **Select Save to see your timeline.**, **To enable this content, create the record.**

**Origin** options: **--Select--** (selected), **Zinfi**, **CFMS**, **B2B Portal**, **B2C portal**, **Phone**, **Email**, **Web**.

**Details** section **CASE DETAILS**: **Brief Summary** (required), **ID** (read-only), **Customer** (required), **Subject**, **Origin**, **Contact** (lookup), **Product**, **Entitlement**. Further section headings: **DESCRIPTION**, **ADDITIONAL DETAILS**, **APPLICABLE SLA**, **SOCIAL DETAILS**. **SLA** tab heading: **SLA KPI INSTANCES**. **Case Relationships** was selected and did not show a subgrid label on the unsaved form.

### Saved case High priority case 2

Opened from **Active Cases**. Id `2722ba25-e9aa-45a1-966e-5dc83ef14be4`. Title **High priority case 2**. Header **Saved**. Priority **P1-High**. Created On **10/19/2026 10:30 PM**. Status **In Progress**. Owner **# Ansar Ali Shaik**. Customer **Cascade Regional Medical Center**. Origin **---**.

**Case Process**. **Active for 44 days**. Current stage **Investigate** **(14 D)**. **Identify** showed a completed mark. **Resolve** follows. **Move to the previous stage** was available. **Move to the next stage** was available.

SLA text on the form: **First response in** **Expired**. **Resolve in** **15d 14h 10m 6s** **Nearing Expiry**. That timer is a live value from this pass.

**Recent cases** for the customer, **1 - 7 of 7**: High priority case 2 (**Active**), Test AED product SLA (**Active**), High priority case (**Cancelled**), Test SLA case (**Resolved**), Battery drains too fast (**Active**), Issue with AED device (**Active**), AED product issue 2 (**Resolved**). **Entitlements**: **No data available**, **0 - 0 of 0**.

Tabs: **Summary**, **Details**, **Case Relationships**, **More Tabs**. **More Tabs**: **SLA**, **Activities**, **Connections**, **Audit History**, **Case Management Agent for case closure Activities**, **Case Management Agent for case closure Monitoring**, **AI Agent Statuses**, **Case Coaching Results**, **Email Coaching Results**, **Next Actions**, **Swarms**, **Originating Queue Mappings**.

Saved-case overflow: **Save**, **Save & Close**, **Save & Route**, **Refresh**, **New**, **Resolve Case** (**Close this case as resolved. All related activities must be closed before this case can be closed.**), **Cancel Case** (**Cancel this case. After it is canceled, it can no longer be assigned. You can reactivate a canceled case.**), **Assign** (**Make someone else the owner of these Cases. If you want to keep ownership of the Cases, yet let someone else work with them, select Share instead.**), **Add to Queue**, **Queue Item Details**, **Create Child** (**Create a child case for a parent case.**), **Delete**, **Don't decrement entitlement terms.**, **Process**, **Convert To**, **Follow**, **Run Flow**, **Word Templates**, **Run Report**, **Check Access**.

**Process** submenu: **Switch Process** (**Switches the process.**), **Abandon** (**Abandon the process.**).

**Convert To** submenu: **To Knowledge Article** (**Convert this case to a knowledge article. The case is automatically closed, and can be viewed in the new knowledge article record in the Closed cases section.**). It was not clicked.

## MB-910 out-of-box topics (Microsoft Learn)

These names come from the educator path [Prepare to teach MB-910](https://learn.microsoft.com/en-us/training/paths/prepare-teach-mb-910-microsoft-dynamics-365-fundamentals/), the module [Get tips and tricks for teaching MB-910](https://learn.microsoft.com/en-us/training/modules/get-tips-tricks-teach-mb-910-dynamics-365-fundamentals/), and the study guide that unit **Explore objective domains** names as the current breakdown: [Study guide for Exam MB-910](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/mb-910). The study guide says the exam was retired on December 31, 2025, and lists skills measured as of December 17, 2024.

A Playwright step must not use a name from the study-guide list below unless a HeartStream tour lists that same control. The 2026-12-03 topic tour is the next section. Customer Insights and Field Service were not Published Apps on that tour. `msdynmkt_journey` and `msdyn_workorder` each returned **Entity descriptor is not available**.

Teaching-module objective domains:

- Module 1 **Core Capabilities**: navigate Dynamics 365 customer engagement apps; common activities and integration options; Microsoft Dataverse.
- Module 2 **Dynamics 365 Marketing**: Customer insights click-through; event management click-through.
- Module 3 **Dynamics 365 Sales**: sales lifecycle; difference between a quote and an invoice; Sales Insights; LinkedIn Sales Navigator; reasons a lead or opportunity is qualified or disqualified.
- Module 4 **Dynamics 365 Customer Service**: case lifecycle; create and route cases with queues and routing rules; service level agreements; knowledge management. The module demo title on that page is **Connected field service**.
- Module 5 **Dynamics 365 Field Service**: work order lifecycle; scheduling; asset and inventory management; resource, location, and inventory on a work order. The module demo title on that page is **Connected field service**.

Study-guide skill areas, as published:

- **Customer Insights - Journeys**: lead generation and qualification, marketing forms, segments, email marketing, customer journeys, event management, Microsoft 365 Copilot.
- **Customer Insights - Data**: unified customer profiles, measures, segments, predictions.
- **Sales**: leads and qualifying leads, opportunity management, quote lifecycle, order management and invoice management, guided selling and business process flows, product catalog, price lists, unit groups, Sales accelerator, pipeline and forecasting, Sales Insights, LinkedIn Sales Insights, Sales mobile app, Microsoft 365 Copilot for Sales.
- **Customer Service**: cases, basic routing rulesets (basic queues), Unified Routing, inbox for agents, knowledge management, case lifecycle, service-level agreements, entitlements, Copilot, Omnichannel, reporting and data visualization, agent productivity tools.
- **Field Service**: work order lifecycle, inspections, Field Service mobile app, Copilot, resource management and scheduling, asset management and customer assets, Connected Field Service.
- **Shared customer engagement**: customers and activities, search and filters, dashboards, charts, and views, Microsoft Teams, Outlook, Excel and Word, SharePoint, Microsoft Dataverse, Power Platform, navigation inside customer engagement apps.

## Opened 2026-12-03 — MB-910 topics

Signed in as Account manager **# Santhosh Madhavan Andarpillai Krishnakumari**. No record was saved, created, deactivated, assigned, published, or deleted on this pass. A control listed here loaded. A study-guide name that is not repeated here is not a HeartStream control.

### Published Apps (24)

Page **Apps - Dynamics 365**. Search box **Search my apps...**. Commands **Create new App**, **Refresh**, **Filter**. **Published Apps (24)**. **Apps Being Edited (0)**.

Tiles, in the order loaded: **(Production ready Preview) Expense Entry Agent Workflow**, **Asset Management**, **Authentication & Anti-Fraud**, **Business performance analytics**, **Business performance planning**, **Channel Integration Framework**, **Copilot Service admin center**, **Copilot Service workspace**, **Customer Service Hub**, **Dataverse Accelerator App**, **Demand Planning**, **Dynamics 365 App for Outlook**, **Finance and Operation Package Manager**, **Invoice capture**, **Power Pages Management**, **Power Platform Environment Settings**, **Project**, **Project Operations**, **Project Operations Team Member**, **Resource Scheduling**, **Sales Hub**, **Sales Team Member**, **Solution Health Hub**, **Test**.

There was no **Field Service** tile and no **Customer Insights** tile. **Sales Hub** app id `ee7be923-bc99-f111-b8da-7ced8d70f0f9`. **Customer Service Hub** app id `a9bea9a8-a199-f111-b8da-7ced8d70f0f9`. **Copilot Service workspace** app id `b6c4c3f4-c299-f111-b8da-7ced8d70f0f9`. **Resource Scheduling** app id `52925553-1b9a-f111-b8db-7ced8d6fba94`.

### Sales

Sales Hub areas, unchanged: **Sales**, **App Settings**, **Sales Insights settings**, **Personal settings**, **Help and Support**.

**Sales** sitemap, in order: **Home**, **Recent**, **Pinned**, **My Work** (**Sales accelerator**, **Activities**, **Dashboards**, **Sales Research Agent**), **Customers** (**Accounts**, **Contacts**, **Parties**), **Sales** (**Leads**, **Opportunities**, **Competitors**), **Collateral** (**Quotes**, **Orders**, **Invoices**, **Products**, **Sales Literature**, **Installed Bases**, **Service Contracts**), **Product Configuration** (**Product Categories**, **Price Lists**, **Price List Items**), **Marketing** (**Marketing Lists**, **Campaigns**, **Quick Campaigns**), **Performance** (**Goals**, **Forecasts**), **Service** (**Cases**).

**Sales accelerator** opened on **My work list**. Text: **Activities will appear here**. **Create sequences to populate the work items.** **Create sequences**. **0 items**. **Last updated at 8:28 AM**. View selector **Choose your sales accelerator view**. Commands: **Search work items**, **Filter work items**, **Sort work items**, **More options**.

**Filter work items**: **Clear**, **Unopened**, **Followed**. **Due by**: **Today**, **From tomorrow**, **Overdue**. **Record type**: **Leads**, **Opportunities**, **Accounts**, **Contacts**. **Activity type**: **Tasks**, **Email Messages**, **Phone Calls**, **Appointments**, **LinkedIn**, **Text message**. The filter was not applied.

**Sort work items**: **Sort by** **Due date** (selected), **Score**, **Name**, **Activity type**, **Record type**, **Sequence name**. **Sort order**: **Due first on top** (selected), **Due last on top**. The sort was not changed.

**More options**: **Bulk email**, **Refresh** (**Refresh work list**), **Settings**. **Bulk email** was not clicked.

**App Settings** sitemap, in order: **Home**, **Recent**, **Pinned**, **General Settings** (**Overview**, **Dynamics 365 AI hub**, **Copilot**, **Lead + opportunity management**, **Productivity tools**, **Chat and collaborate**, **Teams Meetings (preview)**, **Linkedin integration**, **Org chart**, **Visual hierarchy**, **Sales usage reports**, **Teams calls**, **Opportunity pipeline view**, **SMS providers**, **Data improvement**, **Duplicate detection**, **Email validation**), **Sales Administration** (**Sales Territories**), **Marketing Settings**, **Product Catalog** (**Product Catalog Settings**, **Families and products**, **Discount Lists**, **Price Lists**, **Unit Groups**), **Performance management** (**Goal Settings**, **Goals**, **Goal Metrics**, **Rollup Queries**, **Forecast configurations**), **App Extensions** (**Partner Apps**). No setting was changed.

**Sales Insights settings** sitemap: **Home**, **Recent**, **Pinned**, **Sales Insights**, **Global settings**. The page title was **Sales Insights settings - Overview**. Left navigation:

- **Overview**
- **Sales accelerator**: **Workspace**, **Sequences**, **Work assignment**
- **Assistant studio**: **Home**, **Insight cards**
- **Productivity**: **Conversation intelligence**, **Insights (preview)**, **Auto capture**, **Email engagement**

**Overview** cards: **Assistant (premium)**, **Notes analysis**, **Relationship analytics**, **Who knows whom**, **Predictive lead scoring**, **Predictive opportunity scoring**, **Premium forecasting**, **Conversation intelligence**. **Try Premium** and **I agree to the terms and conditions** were not clicked.

**Workspace** heading **Sales accelerator workspace**. The page text names **Manage permissions**, **Use sequences**, and **Customize workspace**. **Quick setup** and **Watch intro** were not clicked.

**Sequences**. Commands: **Learn about sequences**, **New sequence**, **Tag manager**, **Settings**, **Edit columns**. Columns: **Name**, **Status**, **Record type**, **Max. steps**, **Owner**, **Last modified**, **Modified by**, **Tags**. Rows:

- **Acc renewal**. Description **The goal of this sequence is to remind account executives about upcoming renewal and recommend steps. You can customize the templates and steps.** **Inactive**. Record type **Account**. Max. steps **0**. Owner **Ashwini Banerjee**.
- **Opportunity Qualification**. Description **This inbound sequence helps you get a meeting with users who have requested for a product demo.** **Active**. Record type **Opportunity**. Max. steps **6**. Owner **Ashwini Banerjee**.
- **Channel Partners Lead Followup**. **Active**. Record type **Lead**. Max. steps **2**. Owner **Ashwini Banerjee**.
- **AED Opportunity Discovery & Qualification**. Description **The goal of this sequence is to meet prospects and understand their needs and requirements.** **Active**. Record type **Lead**. Max. steps **6**. Owner **Ashwini Banerjee**.

Selecting **AED Opportunity Discovery & Qualification** showed **View sequence**, **Create a copy**, **Edit tags**, **Assign**, **Deactivate**, **Delete**. **View sequence** was opened. The other five were not clicked.

**Create a sequence** dialog, then **Cancel**: **Filter**, **6 results were found**, templates **Follow up when contacts don't show up**, **High volume outbound prospecting**, **Invite to an upcoming event**, **Meeting for product demo requests**, **Upcoming account renewal**, **Webinar follow up**. Buttons **Details**, **Start from blank**, **Use a template**, **Cancel**. No sequence was created.

**AED Opportunity Discovery & Qualification** designer. Status **Active**. Commands: **Edit tags**, **Properties**, **Exit criteria**, **Deactivate**, **Create a copy**, **Edit sequence**. Tabs **Designer**, **Connected leads**. Banners: **Email engagement must be turned on to add email engagement conditions**. **LinkedIn integration must be turned on to add LinkedIn steps**. **Wait for automated emails will not wait with email engagement disabled.** **Edit and create a new version of this sequence to enable the detailed analytics experience.** Designer steps, in order: **Sequence start** / **Sequence starts here**; **Send an email** / **Automated introductory email**; **Set wait time** / **Wait for 4 hours**; **Make a phone call** / **Call the customer**; **Advanced phone condition** with **Yes** **Complete a task** / **Setup a meeting and move to the next stage** and **No** **Set wait time** / **Wait for 2 days**; **Send an automated email** / **Automatic follow up email**; **Set wait time** / **Wait for 3 days**; **Make a phone call** / **Follow up call**; **Advanced phone condition** with the same **Yes** task and **No** **Set wait time** / **Wait for 2 days**; **Make a phone call** / **Last call attempt**; **Advanced phone condition** with **Yes** **Complete a task** / **Setup a meeting and move to the next stage** and **No** **Complete a task** / **Disqualify the lead**. **Edit sequence** was not clicked.

**Work assignment**. Record type selector **Select record type to view segments** showed **Leads (2)**. It was not changed. Pivots **All**, **Created by me**. Commands: **New segment**, **Monitor leads**, **Add assignment rule**, **Edit columns**, **Settings**. Columns: **Priority**, **Segment name**, **Status**, **Assignment rules**, **Previously-segmented records**, **Sequence connected**, **Unassigned records**, **Run schedule**, **Last modified**, **Owner**, **Created on**. Rows: **Partner Leads** (**Active**, **None**, **Not allowed**, sequence **Channel Partners Lead Followup**, unassigned **5**, owner **Ashwini Banerjee**); **Default segment for leads** with the line **All leads that don’t meet other segment conditions** (**Active**, **1 rule**, **Not allowed**, sequence **None**, owner **SYSTEM**). A coach mark **Categorize better with segments**, **1 of 3**, **Next** was closed. No segment or rule was added.

**Insight cards** text: **You’ve got Premium!** **Go to the assistant studio**. That button was not clicked.

**Auto capture** text: **Capture emails and meetings from Outlook to simplify data entry for your sellers.** Requirements listed on the page: **Connect Dynamics 365 to Exchange Online (server-side sync)**, **Approve each user's email address manually**, **Enable basic auto capture**. The enable control was not clicked.

**Email engagement** text: **Enable read receipts and follow-up reminders to help sellers keep track of engagement with customers.** Button **Enable email engagement**. It was not clicked.

**Conversation intelligence**. Sections: **Microsoft Teams call recordings**, **Call recording storage** (**Microsoft storage**, **90 day retention policy**), **Business settings** (**Tracking 2 competitors**, **Tracking 1 keywords**), **Data consent and privacy**, **New and upcoming features**. Buttons **Publish**, **Clear changes**. Neither was clicked.

**Insights (preview)**. Banner **Please enable Sales Accelerator before enabling Insights.** Sections: **Configure access** (**Configure**), **Set up how insights will be generated** (**Set up a rule-based framework**, **Connect a custom model**), **Assign insights to sellers** (**Change assignment rules**), **Recommended next steps** (**Create a Sequence**, **Create a Segment**, **Configure filters**), **Enable**. **Enable** was not clicked.

### Customer Insights

No Customer Insights app was published. Opening `msdynmkt_journey` from Sales Hub showed **Error** / **Something has gone wrong.** / **Entity descriptor is not available**. **OK** closed the dialog.

The Sales Hub **Marketing** group is the marketing surface that did load.

**Marketing Lists**. Default view **My Active Marketing Lists**, **Rows: 0**. Columns: **Name**, **Type**, **Marketing List Member Type**, **Last Used On**, **Purpose**. Views: **Active Marketing Lists**, **Campaign Marketing Lists**, **Inactive Marketing Lists**, **Lists Associated With The Owner**, **Marketing Lists Used in Last 6 Months**, **My Active Marketing Lists** (Default), **My Connections**, **Unused Marketing Lists**. **Active Marketing Lists** was also **Rows: 0**.

**Campaigns**. Default view **My Campaigns**, **Rows: 0**. Columns: **Name**, **Template**, **Status Reason**, **Created On**. Views: **All Campaigns and Campaign Templates**, **All Campaigns for Current Fiscal Year**, **Campaign Templates**, **Inactive Campaigns**, **Launched Campaigns**, **List campaigns**, **My Campaigns** (Default), **My Connections**. **All Campaigns and Campaign Templates** had **Rows: 1**: **abc**, Template **No**, Status Reason **Proposed**, Created On **11/17/2026 8:36 AM**.

Campaign **abc**. Page **Campaign: Campaign: abc**. Header **Saved**. **Template** **No**. **Estimated Revenue** **$0.00**. **Status Details** **Proposed**. **Owner** **# Anil Kumar Meda**. Commands on the bar: **Save**, **Save & Close**, **Share**. Overflow: **New**, **Deactivate**, **Delete**, **Refresh**, **Check Access**, **Copy as Campaign**, **Copy as Template**, **Process**, **Assign**, **Flow**, **Word Templates**, **Run Report**. **Process** submenu: **Switch Process**. None of those overflow commands were used.

Tabs: **Summary**, **Details**, **Related**. **Summary** section **CAMPAIGN**: **Name** (required), **Campaign Code** (read-only), **Currency** (required, **US Dollar**), **Campaign Type** **Advertisement**, **Expected Response(%)**. **Campaign Type** options: **---**, **Advertisement**, **Direct Marketing**, **Event**, **Co-branding**, **Other**. The value stayed **Advertisement**. Section **SCHEDULES**: **Proposed Start**, **Proposed End**, **Actual Start**. Section heading **OFFER**. **Details** sections: **FINANCIALS** (**Activity Cost**, **Misc. Cost**, **Allocated Budget**, **Total Cost** read-only), **ADMINISTRATION** (**Owner** required **# Anil Kumar Meda**, **Modified By**, **Created On**, **Modified On**), **RESPONSES**, **DESCRIPTION**. **Related** groups: **Related - Common** (**Planning Activities**, **Campaign Activities**, **Campaign Responses**, **Connections**, **Audit History**), **Related - Sales** (**Target Products**, **Sales Literature**, **Opportunities**), **Related - Marketing** (**Target Marketing Lists**, **Related Campaigns**, **Leads**), **Related - Process Sessions** (**Background Processes**).

### Customer Service

Customer Service Hub cases, the Tier 1 Dashboard, and the case form from earlier on 2026-12-03 stay in **Opened 2026-12-03**. This pass opened **Copilot Service workspace**.

Home session **Customer Service Representative Dashboard**. Text **This dashboard has 3 components**. **Share**.

- **My Active Cases**. Columns **Brief Summary**, **Case Number**, **Priority**, **Origin**, **Customer**, **Status Reason**, **Created On**. **Rows: 0**.
- **Cases Available to Work On**. Columns **Title**, **Entered Queue**, **Queue**, **Worked By**. **Rows: 1**: **Issue with AED device**, Entered Queue **10/19/2026 10:35 PM**, Queue **Global Service Queue**.
- The third component's columns were **Activity Type**, **Subject**, **Regarding**, **Priority**, **Start Date**, **Due Date**. Its heading was not read.

Sitemap, under **Service**: **Dashboards**, **Customer Service historical analytics**, **Knowledge analytics**, **Cases**, **Real-time analytics for record routing**, **Personalization**, **Social Profiles**, **Conversations**, **Queues**, **Activities**, **Contacts**, **Accounts**, **Installed Bases**, **Service Contracts**, **Knowledge Articles**, **Knowledge Search**, **Email Templates**, **Email Signatures**, **Evaluations**, **Evaluation Criteria**, **Evaluation Plans**, **Governance**, **IoT Alerts**, **Maintenance Assets**, **Service Activities**, **Scheduling**, **Screen Recordings**. **Recent** and **Pinned** were collapsed. Also on the shell: **Home**, **Copilot**, **Copilot workload**, **Inbox views panel - No unread items**, presence **Available**.

Presence menu: **Available** (current), **Appear away**, **Busy**, **Do not disturb**, **Offline**. It was not changed. Side tools on the knowledge article session: **Copilot**, **Timeout Rules**, **Agent scripts**, **Knowledge search**. Copilot prompts on that session: **Summarize**, **Ask**, **Discover**, **View prompts**. No prompt was sent.

**Queues** opened **Queue Items** view **Items I am working on** (Default), **Rows: 0**. Columns: **Title**, **Entered Queue**, **Type**, **Queue**. Queue filter **Select a queue filter**, input title **Queues I'm a member of**. The filter list did not open. Views: **All Cases in Selected Queues**, **All Items**, **Cases Available to Work On**, **Cases I am Working On**, **Items available to work on**, **Items I am working on** (Default), **Manage and share views**. **Items available to work on** was **Rows: 0**. Commands: **Show Chart**, **Refresh**, **Share**, **More commands for Queue Item**, **Edit columns**, **Edit filters**.

**Knowledge Articles**. Default **My Active Articles**, **Rows: 0**. Columns: **Article Public Number**, **Title**, **Status**, **Creation Mode**, **Major Version Number**, **Minor Version Number**, **Knowledge Article Views**, **Modified On**, **Language**. Views: **Active Articles**, **All Articles**, **All Published Translations**, **All Versions for Active Articles**, **Approved Articles**, **Archived Articles**, **Articles created by copilot**, **Articles drafted by Copilot**, **Articles Expiring This Month**, **Articles to revise**, **Copilot generated draft articles**, **Discarded Articles**, **Draft Articles**, **Draft Articles Needs Review**, **Expired Articles Needs Review**, **External Articles**, **Highest Rated Articles**, **Internal Articles**, **Knowledge Articles Being Followed**, **Knowledge Articles I Follow**, **Most Popular Articles**, **My Active Articles** (Default), **My Articles Expiring This Month**, **My Expired Articles**, **My Published Articles**, **Proposed Articles**, **Published Articles**, **Scheduled Articles**, **Manage and share views**.

**Published Articles**, **Rows: 2**. Columns add **Expiration Date** and omit **Status** and **Creation Mode**. Rows: **KA-01058** **HeartStream AED Installation Checklist**, major **1**, minor **0**, views **4**, Modified On **10/8/2026 7:16 AM**, **English - United States**; **KA-01059** **Tempus ALS Emergency Care Monitor/Defibrillator Overview**, major **1**, minor **0**, views **0**, Modified On **10/21/2026 9:24 PM**, **English - United States**.

Article **HeartStream AED Installation Checklist**. Header **Saved**. Form **Knowledge Article for Interactive experience**. **Language** **English - United States**. **Status Reason** **Published**. Business process **New Process**, **Active for 56 days**. Stages **Author**, **Review**, **Publish**. The bar showed **Author** **(56 D)**. **Move to the previous stage** was **Disabled**. Commands: **Save (CTRL+S)**, **Save & Close**, **New**, **Share**, **More commands for Knowledge Article**. Overflow: **New From Template**, **Add to Queue**, **Refresh**, **Check Access**, **Process**, **View version history**, **Create major version**, **Create minor version**, **Associate Category**, **Translate**, **Archive**, **Send to Trash**, **Revert to Draft**, **Update**, **Relate Article**, **Relate Product**, **Mark Internal**, **Queue Item Details**, **Follow**, **Flow**, **Run Report**. **Process** submenu: **Switch Process**, **Abandon**. None of those were used.

Tabs: **Content**, **Summary**, **Analytics**, **Related**. **Content** section **ARTICLE CONTENT**: **Title** (required), **Keywords**, **Description**, **CONTENT**. **Summary** showed **RELATED INFORMATION** / **Related Versions**: **English - United States**, major **1**, minor **0**, **1 - 1 of 1**. **Analytics**: **Views**, **Last updated: 12/3/2026 1:21 PM**, **Views by day and location** columns **Day**, **Knowledge Article View**, **Location**. Rows: **10/26/2026** **2** **Internal**; **10/21/2026** **2** **Internal**. Subtabs **Feedback**, **Cases**. **Related**: **Related - Common** (**Activities**, **Connections**, **Audit History**, **Feedback**, **Training Assignment Items**, **Training Knowledge Checks**, **Copilot knowledge interactions**, **Harvest Work Items**, **Interim Update Knowledge Articles**, **Knowledge Article Custom Entities**, **Bulk Harvest Run Logs**, **Knowledge Article Images**, **Intent Solution Maps**, **Intent Family Solution Maps**), **Related - Process Sessions** (**Background Processes**).

### Field Service

No Field Service app was published. Opening `msdyn_workorder` showed **Error** / **Something has gone wrong.** / **Entity descriptor is not available**. **OK** closed the dialog. The scheduling app that did load is **Resource Scheduling**.

**Resource Scheduling** area. Sitemap: **Home**, **Recent**, **Pinned**, **Scheduling** (**Resource Requirements**, **Bookings**, **Resources**, **Requirement Groups**), **Tools** (**Schedule Board**).

**Active Resource Requirements**. View id `887aa16c-c5cd-4447-90b5-113de222d73e`. **Rows: 0**. Columns: **Name**, **From Date**, **To Date**, **Duration**, **Priority**, **Time From Promised**, **Time To Promised**, **Status**, **Created On**.

**Settings** area sitemap: **Home**, **Recent**, **Pinned**, **Resource** (**Resources**, **Roles**, **Characteristics**, **Rating Models**, **Organizational Units**, **Work Hours Templates**), **Scheduling** (**Administration**, **Requirement Priorities**, **Requirement Statuses**, **Booking Statuses**, **Fulfillment Preferences**, **Business Closures**, **Requirement Group Templates**). No setting was changed.

**Schedule Board**. Tab **Initial public view**. Commands: **New schedule board tab**, **Filters**, time scale **Hourly**, **Details panel**, **Booking Alerts**, **Open Map View**, **Focus mode**, **More Options**, **Sort resources by**. Time scale menu: **Hourly** (selected), **Daily**, **Weekly**, **Monthly**. It was not changed. **More Options**: **What's new**, **Legend**, **Scheduler settings**, **Copy link**. **Scheduler settings** was not opened.

**Filters** panel **Resource filters**: **Characteristics - rating**, **Roles**, **Territories**, **Organizational units**, **Resource types**, **Pool types**, **Teams**, **Business units**, **Apply**. **Apply** was not clicked. The board date was **Thursday - 12/3/2026**. Visible hours started at **8:00 AM** and **9:00 AM**. Page **1 - 30 of 81**. Each visible resource line read **(0m booked) 0%**. Names on that first page included **Abraham McCormick**, **Allison Dickson**, **Ashley Chinn**, **Bernadette Foley**, **Bob Kozak**, **Brady Hannon**, **Cheri Castaneda**, **Christal Robles**, **Christie Dawson**, **Clarence Desimone**, **Davis Flournoy**, **Dawn Phelps**, **Dianna Woodward**, **Dick Cowley**.

**Legend**: **Booking Status** **Canceled**, **Committed**, **Hard**, **Proposed**, **Soft**. **Timeline** **Non-working hours**.

**Open Requirements** panel. **No data available.** **0 - 0 of 0**. Columns: **Name**, **From Date**, **To Date**, **Duration**, **Proposed Duration**, **Fulfilled Duration**, **Remaining Duration**, **Priority**, **Territory**, **Time From Promised**, **Time To Promised**, **Status**, **Created On**. A **Project** panel was also on the board.

**Bookable Resources**, view **Active Bookable Resources**. Status **Refresh related Bookable Resource and found 81 records.** Columns: **Name**, **Resource Type**. The loaded rows were **Resource Type** **Contact**, including **Abraham McCormick**, **Allison Dickson**, **Ashley Chinn**, **Bernadette Foley**, **Bob Kozak**, **Brady Hannon**, **Cheri Castaneda**, **Christal Robles**, **Christie Dawson**, **Clarence Desimone**, **Davis Flournoy**, **Dawn Phelps**, **Dianna Woodward**, **Dick Cowley**, **Edgar Dominquez**, **Efrain Schreiner**, **Eva Dawson**, **Faith Charles**, **Faith Ratliff**. Overflow: **Focused view**, **Show Chart**, **New**, **Delete**, **Refresh**, **Visualize this view**, **Email a Link**, **Flow**, **Run Report**, **Excel Templates**, **Export to Excel**, **Import from Excel**. **New** and **Delete** were not clicked.

**Bookable Resource Bookings**, view **Active Bookable Resource Bookings**. **Rows: 0**. Columns: **Resource**, **Start Time**, **End Time**, **Duration**, **Booking Type**, **Booking Status**, **Created On**. **Show As** menu: **CC_Calendar_Name**, **Focused view**. The view was not switched.
>>>>>>> 15ba1a333b9ae651e0253d661233a5ef1368b891
