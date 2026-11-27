# MSD test-case extraction — BPM 14 Opportunity to Close

| Field | Value |
|-------|-------|
| Date | 2026-11-18 |
| Source | `OOB BPM 14 - Opportunity‑to‑Close Orchestration (UpsellCross‑sellRelationship Nurture) Business Process USs.csv` |
| Stories | 11 |
| Cases | 21 |
| Rulebook | `docs/intake/msd-test-case-rulebook.yaml` |

Intake-safety on the CSV returned exit 2 on the phrase `override rules` (User Story 116919, line 5). The operator removed that phrase. The rescan returned exit 0. `DQ-TC-INTAKE-001` is answered with that removal.

No consultant workbook, clarification file, workshop knowledge base, or transcript was attached.

User Story ids on the cases are the `ID` values in the source CSV. No parent Feature title was on the extracted stories, so no Feature id is linked.

## Cases

| Case | Story | Path | Playwright gap |
|------|-------|------|----------------|
| TC01-P01 | 83014 | Discount limited to an opportunity, quote, or product, with dates, value, and approval details saved | Product line items include Manual Discount Amount, and the Quotes tab includes Effective from and Effective to. Neither grid has an approval-detail column. |
| TC01-N01 | 83014 | Additional discount triggers an approval email | Those product line item and quote columns have no approval-email control. Activities can create an Email, and that command is not a discount-approval email. |
| TC02-P01 | 116917 | Opportunity created from an existing account and linked to the account and primary contact | The opportunity summary has Contact and Account. It has no Selling Partner, ZINFI Opportunity / Deal ID, Market Segment, or Vertical field. Market segment and Vertical are on the Installed Base form. The Sales Hub sitemap has no item named ZINFI. |
| TC02-N01 | 116917 | Lead information is not required | None. New opportunity required fields are Topic, Currency, and Company. |
| TC03-P01 | 116918 | Global stages in order, shared by direct and partner opportunities, ZINFI stage sync, date stamp | The stage bar and the Active for header are on the opportunity. The Sales Hub sitemap has no item named ZINFI, so a partner stage change made in ZINFI is not on this page. |
| TC03-N01 | 116918 | Authorized partners move opportunities through Order Promised | Order Promised is on the stage bar and is locked. The Sales Hub sitemap has no item named ZINFI, so the partner move is not on this page. |
| TC04-P01 | 116919 | Required information defined; stage advances after mandatory checks | The stage bar shows Move to the next stage. That button was not clicked, so no required-information check was shown. |
| TC04-N01 | 116919 | Missing information identified before advance | Move to the next stage was not clicked, so no missing-information notice was shown. |
| TC05-P01 | 116920 | Close Won or Lost; retain final stage, close date, and owner | None. Close as won and Close as lost dialogs are in the PS steps. |
| TC05-N01 | 116920 | Lost records require a reason and lost revenue | None. Status reason and Actual revenue are in the PS steps. |
| TC05-N02 | 116920 | Competitor details when relevant | None. Competitor is on Close opportunity. |
| TC06-P01 | 116921 | Competitor products linked to the competitor and mapped to a HeartStream product or product group | Competitor Products columns are Name, Product Number, Description, and Status. No column is named product group. |
| TC07-P01 | 116922 | Eligible partner owns the opportunity in ZINFI; CRM keeps visibility | The opportunity header shows Owner. The form has no owning-partner field. The Sales Hub sitemap has no item named ZINFI. |
| TC07-N01 | 116922 | Handover and reassignment are auditable | Audit History is under Related on the opportunity. The Sales Hub sitemap has no item named ZINFI, so the partner handover record is not on this page. |
| TC08-P01 | 116931 | Pipeline view of stage, close timing, deal count, and revenue; visual item opens the list | Sales Activity Dashboard shows My Open Opportunities as a Sales Pipeline chart with no data, and My Goals for This Period. Its commands are Share, Refresh, View Records, and Expand Chart. It has no stage, deal count, expected close timing, or expected revenue figure, and no owner, region, channel, product, or period filter. |
| TC08-N01 | 116931 | Users see only opportunities within their access | Sales Activity Dashboard commands are Share, Refresh, View Records, and Expand Chart. None of them is an access filter. All Opportunities is a view heading, not an access filter. |
| TC09-P01 | 116935 | 12-month partner forecast from ZINFI or Excel, compared with pipeline and orders | Forecasts opens Dynamics 365 Sales Forecasting Grid, a virtual configuration for the current month (My FY2026 November forecast, Nov 01, 2026 to Nov 30, 2026). Columns are User, Quota, Won, Committed, Best case, Pipeline, Lost, and Omitted. That is not a 12-month partner forecast. The Sales Hub sitemap has no item named ZINFI or Excel. |
| TC10-P01 | 116936 | Contract end date and owner; extension or renewal action | Service contract HSSC/202610/0004 shows Service Contract No., Contract Start Date, Contract End Date, and Status. Related shows Audit History, Installed Bases, and Background Processes. The form has no responsible owner, extension, or renewal control. |
| TC10-N01 | 116936 | Reminders at agreed intervals before expiry | That service contract form has no reminder control. |
| TC10-N02 | 116936 | Reminders stay separate from quotation creation unless a quote is needed | None. Quotes and New are in the PS steps. |
| TC11-P01 | 116937 | Activities on the opportunity, Teams workspace, recent-activity summary | Recorded opportunity tabs are Summary, Product line items, Quotes, Files, and Related. None is a notes control or an opportunity timeline. Enter a note and Search timeline are on the lead form. |

CRM Playwright steps use Sales Hub navigation from `.cursor/skills/crm-sitemap-map/SKILL.md`. Confirm steps use the stored view heading, column headers, stage bar, close dialog, product line items, competitor Products, Audit History tab, Quotes, Appointment, and Chat in Teams right here.

## Unmatched exception

Positive case only. No constraint was stated on the story.

- 116921 Capture products against competotors
- 116935 Partners submit a 12-month rolling forecast.
- 116937 Opportunity communication is visible in one collaboration timeline.

## Provenance

Each case cites the source CSV row in `provenance.source_locator`. Confidence is explicit. Acceptance-criteria sentences are copied onto the BS step and expected result. Supplemental consultant, clarification, and transcript sources were not used.
