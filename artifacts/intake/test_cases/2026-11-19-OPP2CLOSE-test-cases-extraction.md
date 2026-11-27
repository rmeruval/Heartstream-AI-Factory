# User Story Excel → OPP2CLOSE test case extraction

> From `/generate-test-cases-from-user-stories`. Intake-safety exit 0. MSD rulebook only.

## Metadata

| Field | Value |
|-------|-------|
| User Story Excel | `OOB BPM 14 - Opportunity‑to‑Close Orchestration (UpsellCross‑sellRelationship Nurture) Business Process USs.csv` |
| MSD rulebook | `docs/intake/msd-test-case-rulebook.yaml` |
| Source story rulebook | `docs/intake/user-story-csv-rulebook.yaml` |
| Iteration | 1 |
| Date | 2026-11-19 |
| Stories | 11 |
| Cases | 19 (11 positive, 8 exception) |

## Supplemental inputs

No consultant workbook, clarification file, workshop knowledge base, or transcript was supplied. `DQ-TC-ENRICH-001` records that absence. Case text comes from the user-story CSV.

## Story plan

| Scenario | User Story | Positive | Exception |
|----------|------------|----------|-----------|
| 1 | 83014 | Discount limited to an opportunity, quote, or product, with dates, value, and approval details saved | Additional discount triggers an Approval email |
| 2 | 116917 | Create an opportunity from an existing account and link the account and primary contact, including Selling Partner, ZINFI Opportunity / Deal ID, and Market Segment / Vertical | Lead information is not required on a direct create |
| 3 | 116918 | Agreed stages in order, same core stages for direct and partner, ZINFI stage changes on the CRM stage bar, date stamp | Authorized partners move opportunities up to and including Order Promised |
| 4 | 116919 | Required information per stage, and a stage advances only after mandatory checks pass | Missing information is identified before a user advances |
| 5 | 116920 | Close as Won or Lost, competitor details when relevant, retain final stage, close date, and owner | Lost records require a reason and lost revenue |
| 6 | 116921 | Authorized users maintain competitor products and map them to a HeartStream product or product group | No failure path stated |
| 7 | 116922 | Select an eligible partner, set the owning partner, ZINFI sees the record, CRM keeps ownership, status, and updates | Handover and reassignment are auditable |
| 8 | 116931 | Pipeline shows stage, expected close, deal count, and expected revenue; filters; a visual item opens the list | Users see only opportunities within their access |
| 9 | 116935 | 12-month forecast by partner, product group, month, quantity, and value, from ZINFI or Excel, compared with pipeline and orders | No failure path stated |
| 10 | 116936 | Contract end date and owner, reminders, extension or renewal | Reminders stay separate from quotation creation unless a quote is needed |
| 11 | 116937 | Chronological activities, create emails, calls, meetings, notes, and tasks, Teams workspace, recent-activity summary | No failure path stated |

## Application / ISV

Tokens are the ones the story cites. Area path `Day 2\CRM\...` cites CRM. ZINFI, Excel, and Teams are cited only on the stories that name them.

| Token | Where cited |
|-------|-------------|
| CRM | Area path on stories other than 116922, and the CRM sentences on 116918, 116922, and 116931 |
| ZINFI | 116917 field name, 116918 stage sync, 116922 handover, 116935 forecast load |
| Excel | 116935 standard Excel template |
| Teams | 116937 Teams collaboration and Teams workspace |

## Playwright

`Application / ISV` matched CRM to `.cursor/skills/crm-sitemap-map/SKILL.md` and `.cursor/skills/ps-step-improviser/SKILL.md`. ZINFI, Excel, and Teams have no sitemap in `playwright_execution.applications`. `TS` steps use Sales Hub controls the CRM skill records. Each gap below is also `playwright_gap` on that case, written to Comments on the last step only.

| Case | Gap |
|------|-----|
| TC01-P01 | Neither grid has an approval-detail column, and no control limits a discount to one opportunity, quote, or product |
| TC01-N01 | Opportunities has no approval email |
| TC02-P01 | Opportunities Summary has Contact and Company. It has no Primary contact, Selling Partner, ZINFI Opportunity / Deal ID, or Market Segment / Vertical. ZINFI is not on the sitemap |
| TC02-N01 | Opportunities Summary has no field named Lead |
| TC03-P01 | Opportunity stage bar shows Develop, Propose, Order Promised, Order Booked, and Sales Recognized. Commit, Won, and Lost are not on that bar. Identify and Qualify are on the lead. Propose shows a duration. ZINFI is not on the sitemap |
| TC03-N01 | Order Promised is Locked on the opportunity stage bar. ZINFI is not on the sitemap |
| TC04-P01 | Closed. Develop and Propose steps are on the stage flyout |
| TC04-N01 | Opportunities has no missing-information message before Move to the next stage |
| TC05-P01 | Close opportunity includes Competitor, Close date, and Description. The opportunity header shows Owner. The dialog was cancelled, so a retained final stage was not saved |
| TC05-N01 | Close as lost Status reason options are Canceled and Out-Sold. The dialog names Actual revenue and has no field named lost revenue |
| TC06-P01 | Competitor Products has Name, Product Number, Description, and Status. It has no product group column |
| TC07-P01 | Opportunities has no owning partner field. ZINFI is not on the sitemap |
| TC07-N01 | Opportunity Audit History did not finish loading. ZINFI is not on the sitemap |
| TC08-P01 | Sales Activity Dashboard Sales Pipeline has View Records and Expand Chart. It has no owner, region, channel, product, or period filter. Opportunity columns have Est. close date and Est. revenue and have no stage or deal count |
| TC08-N01 | Closed. Check Access pane opened |
| TC09-P01 | Forecasts is a virtual configuration only. ZINFI is not on the sitemap. Forecasts has no partner, product group, month, quantity, or value column and no Excel template load |
| TC10-P01 | Service Contracts has Contract End Date and has no responsible owner, extension, renewal, or reminder |
| TC10-N01 | Service Contracts has no reminder and no quotation link |
| TC11-P01 | Activities has Task, Email, Appointment, and Phone Call, and has no command named Meeting or Notes. Chat in Teams right here pane was not opened |

## Provenance

Each case `behavior_id` is `TC-<test case id>`. `source_path` is the user-story CSV. `source_locator` is the CSV row. Exception locators add the acceptance-criterion anchor. Confidence is `explicit`.

No nearest Feature title was on the extracted rows. User Story ids are the CSV `ID` values.
