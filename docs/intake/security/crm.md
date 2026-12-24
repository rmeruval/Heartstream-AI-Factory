# CRM security structure

Source: `C:/Users/314653/Documents/Heartstream-AI-Factory/inputs/design/CRM/SEC/UST-SP-HS - Security Structure Design - Draft.xlsx`
SHA-256: `f054f88126b97db56470575b45951001af66f875772eb4c5da6847acf379f6a2`
Status: Draft
Built: 2026-12-24T13:58:07Z

The workbook is a Draft. Only visible sheets are used. A hidden sheet is not a source. A conflict is not resolved here.

## Visible sheets

- Entities
- v2 Business Units
- v2 Personas
- v2 Security Matrix
- v2 BU Structure

## Access principles

- Sales users (SAM, DM) can edit records in their own region (e.g. US) and view records in every NA region.
- Sales Leaders and Commercial Operations can view and edit everything in their area (e.g. all of NA).
- Inside Sales (NA only) works across all NA regions.
- Marketing and Service sit in the Sales, Marketing & Service BU: they can view everything but can't change sales records.
- Nobody in Sales can delete records.

## Personas

| Persona | Security role | Placement | Access scope | Unsettled |
|---|---|---|---|---|
| Sales Leader | Sales Manager – OOB | Regional BU: NA, EMEAI or APAC | Full access to everything in their region BU (e.g. all of NA for the NA Sales Leader) | No |
| Commercial Operations | Sales Manager – OOB (assumed, same as Sales Leader) | Regional BU: NA, EMEAI or APAC + Com Ops team | Same as Sales Leader, plus creates orders entered by hand (no Opportunity) | Yes |
| Strategic Account Manager | Strategic Account Manager – Custom | Country BU: US, CAN or LATAM | Edit: own region only Read: all of NA | No |
| Partner Account Manager | Partner Account Manager – Custom | NA: Country BU (US, CAN or LATAM) + NA Sales – Read team EMEAI PAMs: EU BU + H&P / Pro PAM Teams | NA: edit own region, read all of NA EMEAI PAMs: edit own region, read across EMEAI (TBC) | Yes |
| District Manager | Partner Account Manager – Custom | NA: Country BU (US, CAN or LATAM) + NA Sales – Read team EMEAI PAMs: EU BU + H&P / Pro PAM Teams | NA: edit own region, read all of NA EMEAI PAMs: edit own region, read across EMEAI (TBC) | Yes |
| Inside Sales Representative | Inside Sales Representative – Custom | NA BU + Inside Sales Team | All of NA | No |
| Customer Service Manager | Customer Service Manager – OOB | Sales, Marketing & Service BU | Read all sales records (org) | No |
| Service Manager | Service Manager – Custom | Sales, Marketing & Service BU | Read all sales records (org) | No |
| Customer Service User | Customer Service Representative – OOB | Sales, Marketing & Service BU | Read all sales records (org) | No |
| Service Representative | Service Representative – Custom | Sales, Marketing & Service BU | Read all sales records (org) | No |
| Marketing Manager | Marketing Manager – OOB | Sales, Marketing & Service BU | Read all sales records (org) | No |
| Marketing User | Marketing Professional – OOB | Sales, Marketing & Service BU | Read all sales records (org) | No |
| CRM Administrator | System Administrator – OOB | HS CRM (root) | Full org | No |
| CRM Configurator | System Customizer – OOB | HS CRM (root) | Customisation | No |
| Order Management | Role to be defined (same order access as Commercial Operations) | NA BU (TBC) + Order Management (TBC) team | Creates and edits orders entered by hand (no Opportunity); reads all | Yes |

## Business units

- HS CRM (parent (root)): CRM Administrator. Root business unit; no parent.
- Sales & Service (parent HS CRM): Service users and Customer Manster. Customer master (Accounts, Contacts). Parent of NA, EMEAI and APAC. Service users: view all sales records, no edit.
- North America (NA) (parent Sales & Service): NA Sales Leader, NA Commercial Operations, Inside Sales Reps. Sales Leader / Com Ops / Inside Sales: full access to everything under NA.
- EMEAI (parent Sales & Service): EMEAI Sales Leader (holder TBC), Commercial Operations (Sales Operations Leader EMEAI). Sales Leader / Com Ops: full access to everything under EMEAI.
- APAC (parent Sales & Service): APAC Sales Leader, Commercial Operations – APAC, Pro APAC / H&P Sales. Sales Leader / Com Ops: full access to everything under APAC.
- Marketing (parent HS CRM): Marketing users. Read across all records (org), no edit of sales records.

## Conflicts

- v2 Security Matrix Account Write for Strategic Account Manager is None, and the same row notes say SAM / DM edit Accounts in own region.
- v2 Security Matrix Account Write for District Manager is None, and the same row notes say SAM / DM edit Accounts in own region.
- v2 Security Matrix Account Write for Partner Account Manager is None, and the same row notes say SAM / DM edit Accounts in own region.
- v2 Security Matrix Account Write for Inside Sales is None, and the same row notes say Inside Sales edit Accounts across all of NA.

## Visible unsettled items

- 1 [v2 Personas] Commercial Operations: Commercial Operations (one per region) Sales Manager – OOB (assumed, same as Sales Leader) Regional BU: NA, EMEAI or APAC + Com Ops team Same as Sales Leader, plus creates orders entered by hand (no Opportunity)
- 2 [v2 Personas] Partner Account Manager: District Manager (NA) / Partner Account Manager (EMEAI) Partner Account Manager – Custom NA: Country BU (US, CAN or LATAM) + NA Sales – Read team
EMEAI PAMs: EU BU + H&P / Pro PAM Teams NA: edit own region, read all of NA
EMEAI PAMs: edit own region, read across EMEAI (TBC)
- 3 [v2 Personas] District Manager: District Manager (NA) / Partner Account Manager (EMEAI) Partner Account Manager – Custom NA: Country BU (US, CAN or LATAM) + NA Sales – Read team
EMEAI PAMs: EU BU + H&P / Pro PAM Teams NA: edit own region, read all of NA
EMEAI PAMs: edit own region, read across EMEAI (TBC)
- 4 [v2 Personas] Order Management: Order Management (future team, TBC) Role to be defined (same order access as Commercial Operations) NA BU (TBC) + Order Management (TBC) team Creates and edits orders entered by hand (no Opportunity); reads all
- 5 [v2 Business Units] EMEAI: EMEAI EMEAI Sales Leader (holder TBC), Commercial Operations (Sales Operations Leader EMEAI) Sales Leader / Com Ops: full access to everything under EMEAI.
- 6 [v2 Security Matrix] Sales Order: Orders from an Opportunity / Quote: sales roles create and edit, nothing locked. Orders with no Opportunity (entered by hand): Com Ops and Order Management (TBC) only, enforced by configuration, not by the privilege level. All roles read orders and status.
- 7 [v2 Security Matrix] Installed Base: Read only for all sales roles (TBDs resolved; Inside Sales to confirm). Inside Sales and Sales Leader / Com Ops sit at the NA / EMEAI / APAC BU, so read is Parent Child BU (covers the regional BUs below). SAM / DM sit in the regional BU, so BU depth = own region.
- 8 [v2 Security Matrix] Task: Users manage own tasks; view tasks in own region (all NA via team). Inside Sales view all NA tasks (NA BU placement). EMEAI PAMs view all EMEAI via EMEAI Sales – Read team (TBC).
- 9 [v2 Security Matrix] Team Chat: Collaboration chat linked to a CRM record (e.g. a Case). Follows the parent Case: sales roles read only; service users create and edit own. Proposed, to be confirmed.
- 10 [v2 Security Matrix] External Communication: Email communications with people outside the organization, logged against the related Case. Follows the Case: sales roles read only; service users create and edit own. Proposed, to be confirmed.
- 11 [v2 Security Matrix] Return Order: Return Order privilege cells are blank or misaligned on the v2 matrix.
- 12 [v2 Security Matrix] Matrix header: Module Business Entity Strategic Account Manager District Manager (NA) / Partner Acct Mgr Inside Sales Rep (NA only, placed at NA BU) Sales Leader / Commercial Operations (full access to own region BU: NA, EMEAI or APAC) NA Sales Read – team role (NA Sales – Read team) EMEAI Sales Read – team role (EMEAI Sales – Read team, TBC) Customer Service Representative (Sales & Service BU) CSR Manager users (Sales & Service BU) Marketing users (Marketing BU) HS Admin Users( Root BU) Notes
- 13 [v2 BU Structure] BU structure: • Commercial Operations – NA (full access to NA)
• NA Sales – Read (SAM & DM view all NA regions)
• Inside Sales Team (works across NA)
• Sales teams: East, West (members: SAM)
• District teams (members: DM): East → Northeast, Southeast;  West → Northwest, Southwest, West • Commercial Operations – EMEAI (full access to EMEAI): Sales Operations Leader, POMs, Export Contracts Sr Mgr (TBC)
• EMEAI Sales – Read (new, TBC: PAMs view all EMEAI)
• Sales teams: H&P PAM Teams, Pro PAM Teams
• Note: Export Contracts also covers LATAM (NA BU) – TBC • Commercial Operations – APAC (full access to APAC)
• Pro APAC / H&P Sales
