---
name: crm-sitemap-map
description: >-
  HeartStream workshop Dynamics 365 CRM navigation observed on 2026-10-27.
  Use when writing Dynamics 365 CRM Playwright steps or when naming Sales Hub
  or Customer Service Hub sitemap items, views, columns, or tabs.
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

Sales Hub area switcher labels seen: **Sales** (opened), **App Settings**, **Sales Insights settings**, **Personal settings**, **Help and Support**. Only **Sales** was opened.

Customer Service Hub area switcher labels seen: **Service** (opened), **Scheduling** (opened), **Help and Support**. **Help and Support** was not opened.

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
- Activities, Dashboards, and Sales Research Agent were sitemap labels only. No view or columns are recorded for them.

### Accounts

- Group: Customers. Sitemap: **Accounts**.
- Session default **My Active Accounts**: Rows 0. Empty state text: "We didn't find anything to show here."
- View with rows: **All Accounts**. Rows: 15. Every visible row had Company **HSUS** and Status **Active**.
- Search: **Account Filter by keyword**.
- Columns: Account Name, Company, Account Number, Main Phone, Address 1: City, Primary Contact, Email (Primary Contact), Status.
- Other view names in the view menu: Active Accounts, Customers, Inactive Accounts, Vendors and Suppliers.
- Visible account names: B2B Default Customer (HSUS-000021, Bothell), Cascade Regional Medical Center (ACC-US-003, Houston, +1 206 555 0101), Emerald Health Network (ACC-US-016), Emergency Care Center (ACC-US-007), Evergreen Hospital Alliance (ACC-US-011), Gulf Coast Emergency Care System (ACC-US-001, primary contact Olivia Reed), HSUS Demo Customer (C-000104), North Medical Provider (ACC-US-201), Northwest Medical Supply (ACC-US-012), Pacific MedTech Services Canada (ACC-US-004, Sophie Tremblay), Puget Cardiac Institute (ACC-US-018), Rainier Medical Partners (ACC-US-008, Olivia Turner), Seattle Community Health (ACC-US-013), Test SCM - 01 (HSUS-000101), West Coast Care Center (ACC-US-006, Marcus Doe).

Opened record: **Cascade Regional Medical Center**, id `7581d168-6cab-f111-aaac-7ced8d70f579`. Header owner: Ashwini Banerjee.

- Main tabs: Summary, Project Price Lists, Accounting, Details, More Tabs.
- Summary fields: Company **HSUS** (locked, required), Party ID **PAR-00001007**, Account Name, Account Number **ACC-US-003** (locked), Relationship Type **Customer**, Customer Group Id **50**, Parent Account, Ticker Symbol, Is One Time Customer, Product Price List.
- More Tabs entries seen: Scheduling, Associated Contacts, Addresses, Electronic Addresses, Postal Addresses, Activities, Social Profiles, Contacts, Connections, Audit History, Installed Bases, Entitlements, Quotes, Orders, Invoices, Leads, Cases, Marketing Lists, Opportunities, Projects.
- Contacts sit under More Tabs (**Associated Contacts** and **Contacts**). The main tab bar has no Contacts tab.
- The form has no tab named Order history, no tab named Performance, and no field named Preferred content type.

### Contacts

- Group: Customers. Sitemap: **Contacts**.
- View that loaded: **My Active Contacts**.
- Columns and row count were not recorded. Do not name a column or a row count for this view.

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
- View that loaded: **My Open Leads**.
- Commands: Read Only Grid, Show Chart, New ("Create a new Lead record"), Share.
- Columns and row count were not recorded.

### Opportunities

- Group: Sales. Sitemap: **Opportunities**.
- View that loaded: **My Open Opportunities**.
- Search: **Opportunity Filter by keyword**.
- Columns: Topic, Potential Customer, Est. close date, Est. revenue, Contact, Account, Probability, Rating, Email (Potential Customer).
- Row count was not recorded. **New** creates an Opportunity.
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
- Sales Literature, Installed Bases, and Service Contracts were sitemap labels only. No view or columns are recorded for them.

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
- The page showed **Error loading control**. No view heading, search box, columns, or rows loaded. Treat the Forecasts view as not opened.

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

Home, Recent, and Pinned are also on the sitemap. Lists other than the sections below were not opened, so they have no view or columns here.

### Tier 1 Dashboard

- Landing dashboard id `d201a642-6283-4f1d-81b7-da4b1685e698`.
- Filter: **Created On**, **This Quarter**, 10/1/2026–12/31/2026.
- Card text: **Number of Active Cases records: 23**.
- Case titles on the dashboard: Test AED product SLA, Issue with AED device, Battery drains too fast, Pediatric use eligibility, Issue with AED, Test SLA case, High priority case 2.
- Other headings on the page: My Resolved Cases, My Draft Emails, My Activities.
- Copilot text on this landing: **Suggestions unavailable**.

### Cases

- Sitemap: **Cases**.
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
- Columns: Article Public Number, Title, Status, Creation Mode, Major/Minor Version Number, Knowledge Article Views, Modified On, Language.
- The view menu includes All Articles, Published Articles, Active Articles, and Draft Articles.
- A click on **All Articles** left the grid on **My Active Articles** with Rows 0. No row count is recorded for All Articles.

## Customer Service Hub — area Scheduling

Sitemap labels seen: Facilities/Equipment, Resource Groups, Services, Service Activities, Scheduling, Settings, Sites, Business Closures.

### Facilities/Equipment

- This is the page that loaded for the Scheduling area.
- View that loaded: **Local Facilities/Equipment**.
- Search: **Facility/Equipment Filter by keyword**.
- Columns: Name, Business Unit.
- **New** creates a Facility/Equipment record.
- Row count was not recorded.
- Resource Groups, Services, Service Activities, Scheduling, Settings, Sites, and Business Closures were sitemap labels only. No view or columns are recorded for them.

## Customer Insights

On 2026-10-27 the published apps page listed 23 apps. **Customer Insights** was not among them. The app launcher recheck on the same date also had no Customer Insights tile.

No sitemap, view, column, or tab is recorded for Customer Insights. Append those names in this section only after that app is opened.
