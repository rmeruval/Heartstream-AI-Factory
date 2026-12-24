# Authoring context - Lead_Scoring - 2026-12-24

Application: CRM (Area Path Node2 CRM). Library: `.cursor/skills/d365-crm-oob-recipes/SKILL.md`; sitemap: `.cursor/skills/crm-sitemap-map/SKILL.md`. Supplements: FDD-001 = `C:\Users\314653\Documents\Heartstream-AI-Factory\inputs\design\CRM\FDD\67-Lead_Scoring_Qualification_FDD_V 01.docx`; SDD-001 = `C:\Users\314653\Documents\Heartstream-AI-Factory\inputs\design\CRM\SDD\HeartStream_D365_CRM_SDD.docx` (excerpts only). Feature: 67 - Lead Scoring & Qualification (id 115273). No OOB recipe matched any action (`matched_recipe` count 0); `named_sitemap` labels are listed per story. Every requirement-gap row was WAIVED by the operator: a waived gap = that branch is a blocked shell (`Execution Status: Blocked - Pending Clarification`, step expected 'To be confirmed for TC-{id}.', Security Role 'Not Confirmed'). Waived DQ-TC-CLICK-008 (lead score criterion, story 110471 AC-01): that case is a blocked shell. No clarification answered; clarification register and derived rules are empty of rules.

Registers: clarifications=0, derived rules=7.


## Story 110464 - Capture Complete Lead Inquiry Details for Consistent Qualification

- source_locator: `Lead_Scoring.xlsx#row-3`; area_path: `Day 2\CRM\Lead to Opportunity\Sales`; nearest feature: 67 - Lead Scoring & Qualification (115273)
- Description:
  As an Inside Sales user, 
  I want to create leads with customer, location, contact, product, Est. Revenue, source, budget, quantity, and timeline details 
  so that each inquiry can be qualified consistently.
- Acceptance criteria (corpus ids):
  - `AC-110464-01`: 1. Required inquiry details can be entered and saved. / 2. Mandatory fields are checked before qualification.  / 3. Authorized users can view the saved information.  / 4. Fields to be captured for qualification are marked mandatory in the attached data dictionary - HS D365CE_Business_Data_Dictionary.xlsx  / This applies globally and would be followed consistently across all regions.  /  Please highlight any regional variations or exceptions that should be considered
- FDD-001 facts for this story (verbatim, from `67-Lead_Scoring_Qualification_FDD_V 01.docx`):
  - UST® is a registered service mark of UST Global In
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - Project ID
- SDD-001 excerpts (verbatim):
  - Approval261
  - Appendix A – Recommended workshop questions262
  - Appendix B – Solution design decision log template262
  - Document control
  - Dynamics 365 CRM solution design document
  - Partner & Channel Management • Customer & Account Management • Marketing & Customer Engagement • Lead & Opportunity Management • Quotation & Commercial Management • SalesOrder Management• Customer Service & Case Management • Installed Base, Warranty & Entitlements • Service & Support Management • Kn
- Sitemap labels named by the sources for this story: Information
- Waived gap rows touching this story (each => blocked-shell branch, quote the question in Comments):
  - GAP-001 (missing_business_rule): Which fields are mandatory before qualification?
  - GAP-002 (missing_security): Which roles or permissions apply to "It is used to restrict qualification to the path that applies to that lead type."?
  - GAP-003 (missing_validation): What should the tester observe when qualification is prevented because a mandatory field is missing?

## Story 110465 - Configure Standardized Lead Sources for Tracking and Reporting

- source_locator: `Lead_Scoring.xlsx#row-4`; area_path: `Day 2\CRM\Lead to Opportunity\Sales`; nearest feature: 67 - Lead Scoring & Qualification (115273)
- Description:
  As a sales user, 
  I want to create leads and select a standardized lead sources such (Website Inquiry (CFMS), Trade Show/Event, Marketing Campaign, Referral, Manufacturer Representative, and Email/Phone Inquiry) 
  so that lead origin can be tracked and reported.
- Acceptance criteria (corpus ids):
  - `AC-110465-01`: Users can manually create leads in D365 CRM and capture relevant lead details, including the lead source.  / Users select a lead source from the agreed list:  / Website Inquiry (CFMS), Trade Show/Event, Marketing Campaign, Referral, Manufacturer Representative, and Email/Phone Inquiry  /  A lead source is required before a lead can be qualified.  / Leads can be filtered by lead source in views, and reports show lead volume grouped by source.  / This applies globally and would be followed consistently across all regions.  /  Please highlight any regional variations or exceptions that should be considered
- FDD-001 facts for this story (verbatim, from `67-Lead_Scoring_Qualification_FDD_V 01.docx`):
  - UST® is a registered service mark of UST Global In
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - Project ID
- SDD-001 excerpts (verbatim):
  - Lead & Opportunity Management (WS-CE-07, 07A)149
  - 9.1 Lead capture (cover WS-CE-07 in this title)149
  - Overview149
  - Process149
  - Data149
  - Configuration149
- Sitemap labels named by the sources for this story: Lead Source

## Story 110466 - Qualify Leads Using Mandatory Budget, Timeline, Buyer, Quantity, and Purchase-Intent Criteria

- source_locator: `Lead_Scoring.xlsx#row-5`; area_path: `Day 2\CRM\Lead to Opportunity\Sales`; nearest feature: 67 - Lead Scoring & Qualification (115273)
- Description:
  As an Inside Sales or district manager user, 
  I want qualification fields and mandatory checks for budget, timeframe, buyer, and purchase intent 
  so that leads are converted consistently.
- Acceptance criteria (corpus ids):
  - `AC-110466-01`: 1. Below fields are visible and mandatory on the lead. / Industry / Mobile Phone / Product of Interest / Market Segment / Vertical / 2. Qualification is blocked when required fields are missing. / 3. A qualified lead creates or links the opportunity and contact with the qualifying lead
- FDD-001 facts for this story (verbatim, from `67-Lead_Scoring_Qualification_FDD_V 01.docx`):
  - UST® is a registered service mark of UST Global In
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - Project ID
- SDD-001 excerpts (verbatim):
  - Approval261
  - Appendix A – Recommended workshop questions262
  - Appendix B – Solution design decision log template262
  - Document control
  - Dynamics 365 CRM solution design document
  - Partner & Channel Management • Customer & Account Management • Marketing & Customer Engagement • Lead & Opportunity Management • Quotation & Commercial Management • SalesOrder Management• Customer Service & Case Management • Installed Base, Warranty & Entitlements • Service & Support Management • Kn
- Sitemap labels named by the sources for this story: Mobile Phone
- Waived gap rows touching this story (each => blocked-shell branch, quote the question in Comments):
  - GAP-004 (missing_security): Which roles can create?
  - GAP-005 (missing_security): Which roles can approve, create?

## Story 110467 - Assign Leads to the Correct District Manager by Geography and Coverage

- source_locator: `Lead_Scoring.xlsx#row-6`; area_path: `Day 2\CRM\Lead to Opportunity\Sales`; nearest feature: 67 - Lead Scoring & Qualification (115273)
- Description:
  As an Inside Sales user, 
  I want to assign qualified leads to the appropriate district manager based on geography and coverage 
  so that the correct sales owner can complete partner selection.
- Acceptance criteria (corpus ids):
  - `AC-110467-01`: 1. User/ Inside sales team is able to assign leads to District manager (DM) or Strategic Account Manager (SAM) basis geography and coverage (region info) manually.
- FDD-001 facts for this story (verbatim, from `67-Lead_Scoring_Qualification_FDD_V 01.docx`):
  - UST® is a registered service mark of UST Global In
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - Project ID
- SDD-001 excerpts (verbatim):
  - Approval261
  - Appendix A – Recommended workshop questions262
  - Appendix B – Solution design decision log template262
  - Document control
  - Dynamics 365 CRM solution design document
  - Partner & Channel Management • Customer & Account Management • Marketing & Customer Engagement • Lead & Opportunity Management • Quotation & Commercial Management • SalesOrder Management• Customer Service & Case Management • Installed Base, Warranty & Entitlements • Service & Support Management • Kn
- Sitemap labels named by the sources for this story: none

## Story 110468 - District Managers select and Assign the Best-Fit Distributor Partner to Each Lead

- source_locator: `Lead_Scoring.xlsx#row-7`; area_path: `Day 2\CRM\Lead to Opportunity\Sales`; nearest feature: 67 - Lead Scoring & Qualification (115273)
- Description:
  As a district manager, 
  I want to manually select a distributor based on geography, and product/portfolio. 
  so that partner allocation remains a controlled business decision.
- Acceptance criteria (corpus ids):
  - `AC-110468-01`: Eligible partners can be lookup on a lead record.  /  Only the active accounts of Account Type = Partner are available for selection.  /  The district manager can select a partner.  /  The chosen partner remains visible on the lead.  /  This applies globally and would be followed consistently across all regions. Please highlight any regional variations or exceptions that should be considered
- FDD-001 facts for this story (verbatim, from `67-Lead_Scoring_Qualification_FDD_V 01.docx`):
  - UST® is a registered service mark of UST Global In
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - Project ID
- SDD-001 excerpts (verbatim):
  - Partner & Channel Management35
  - 6.1 Partner/reseller account representation in CRM35
  - 6.2 ZINFI/CRM ownership boundary55
  - 6.3 Partner onboarding integration69
  - 6.4 Lead sharing/assignment83
  - 6.5 Opportunity synchronization94
- Sitemap labels named by the sources for this story: Available
- Waived gap rows touching this story (each => blocked-shell branch, quote the question in Comments):
  - GAP-002 (missing_security): Which roles or permissions apply to "It is used to restrict qualification to the path that applies to that lead type."?
  - GAP-006 (missing_validation): What should the tester observe when the record is approved?
  - GAP-007 (missing_security): Which roles or permissions apply to "The partner is visible on the lead and record ownership does not change."?

## Story 110469 - Send Assigned Partner Leads and Handoff Details from Dynamics 365 to B2B portal

- source_locator: `Lead_Scoring.xlsx#row-8`; area_path: `Day 2\ISV\Zinfi`; nearest feature: 67 - Lead Scoring & Qualification (115273)
- Description:
  As a district manager, 
  I want assigned partner leads and required handoff details sent from Dynamics 365 to B2B 
  so that partners can work the lead in their portal.
- Acceptance criteria (corpus ids):
  - `AC-110469-01`: 1. Only approved partner assignments are sent to B2B. / 2. The agreed lead and handoff fields are transferred once. / 3. Success and failure are logged.
- FDD-001 facts for this story (verbatim, from `67-Lead_Scoring_Qualification_FDD_V 01.docx`):
  - Partner and integration key
  - Lead: Assigned Partner; ZINFI Lead ID
  - Custom fields.
- SDD-001 excerpts (verbatim):
  - Approval261
  - Appendix A – Recommended workshop questions262
  - Appendix B – Solution design decision log template262
  - Document control
  - Dynamics 365 CRM solution design document
  - Partner & Channel Management • Customer & Account Management • Marketing & Customer Engagement • Lead & Opportunity Management • Quotation & Commercial Management • SalesOrder Management• Customer Service & Case Management • Installed Base, Warranty & Entitlements • Service & Support Management • Kn
- Sitemap labels named by the sources for this story: none
- Waived gap rows touching this story (each => blocked-shell branch, quote the question in Comments):
  - GAP-008 (missing_integration): How should synchronization failures be handled?

## Story 110470 - [B2B] - Sync Partner Lead Status, Conversion, Loss, and Win/Loss Updates from B2B to Dynamics 365

- source_locator: `Lead_Scoring.xlsx#row-9`; area_path: `Day 2\Commerce`; nearest feature: 67 - Lead Scoring & Qualification (115273)
- Description:
  As a district manager, 
  I want key status, conversion, loss, and win-loss updates returned from B2B to Dynamics 365 
  so that I can monitor partner progress without duplicate entry.
- Acceptance criteria (corpus ids):
  - `AC-110470-01`: 1. Agreed B2B statuses map to D365 crm lead statuses. / 2. Updates show the source and last-sync time. / 3. Failed or unmatched updates are logged for review.
- FDD-001 facts for this story (verbatim, from `67-Lead_Scoring_Qualification_FDD_V 01.docx`):
  - ZINFI Integration
  - Share partner lead status and conversion or loss updates with Dynamics 365.
  - 7.4 Partner Accountability
  - After receiving a lead, the partner works and maintains it in ZINFI, and records its conversion or loss there.
  - The district manager remains involved and tracks partner status.
  - Dynamics 365 receives the important ZINFI status updates.
  - The partner works the lead in ZINFI and records conversion or loss.
  - LSQ-BR-16
  - A qualified lead handed to a partner is worked and maintained in ZINFI, and the partner records conversion or loss there.
  - Partner-side processes inside ZINFI beyond the status, conversion and loss updates received by Dynamics 365.
- SDD-001 excerpts (verbatim):
  - CRM Reporting & Analytics253
  - 16.1 Sales pipeline reporting253
  - 16.2 Lead/conversion reporting253
  - 16.3 Opportunity reporting253
  - 16.4 Customer/account reporting253
  - 16.5 Campaign performance253
- Sitemap labels named by the sources for this story: none
- Waived gap rows touching this story (each => blocked-shell branch, quote the question in Comments):
  - GAP-010 (missing_business_rule): Which status values are mapped?
  - GAP-011 (missing_integration): Which data elements must be synchronized, and how should synchronization failures be handled?

## Story 110471 - Score and Prioritize Leads Using Configurable Business Criteria

- source_locator: `Lead_Scoring.xlsx#row-10`; area_path: `Day 2\CRM\Lead to Opportunity\Sales`; nearest feature: 67 - Lead Scoring & Qualification (115273)
- Description:
  As a inside sales user, 
  I want an adjustable lead score based on timeframe, budget, urgency, installed base, account relationship, deal volume, region, segment, and portfolio 
  so that I can prioritize manual follow-up.
- Acceptance criteria (corpus ids):
  - `AC-110471-01`: 1. Each lead receives a score from the approved criteria and weights. / 2. Scores place leads into 1 to 5 scoring basis the mentioned criteria / 3. The score recalculates when relevant data changes.
- FDD-001 facts for this story (verbatim, from `67-Lead_Scoring_Qualification_FDD_V 01.docx`):
  - UST® is a registered service mark of UST Global In
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - Project ID
- SDD-001 excerpts (verbatim):
  - Customer & Account Management115
  - 7.1 Account management115
  - Configuration116
  - Security Consideration117
  - Integration117
  - Migration117
- Sitemap labels named by the sources for this story: none
- Waived click path ACT-008 (AC-01): blocked shell for that criterion.
- Waived gap rows touching this story (each => blocked-shell branch, quote the question in Comments):
  - GAP-012 (missing_security): Which roles or permissions apply to "The score supports manual triage and follow-up; ownership and partner selection remain manual."?

## Story 110473 - Restrict Lead Access and Editing by Region, Role, and Authorization

- source_locator: `Lead_Scoring.xlsx#row-11`; area_path: `Day 2\CRM\Lead to Opportunity\Sales`; nearest feature: 67 - Lead Scoring & Qualification (115273)
- Description:
  As a sales leader, 
  I want lead visibility and access controlled by BU, role, and record ownership 
  so that users can access and manage leads according to the agreed security model.
- Acceptance criteria (corpus ids):
  - `AC-110473-01`: Role and Regional Scope  / Corporate
  - `AC-110473-02`: Account Managers and Sales Leaders operate across NA, EMEA and APAC,
  - `AC-110473-03`: subject to their assigned security privileges.  / District
  - `AC-110473-04`: Managers operate in NA, with the equivalent Partner Account Manager role
  - `AC-110473-05`: applicable to EMEA and APAC.  / Inside
  - `AC-110473-06`: Sales Representatives operate in NA only.  /  Lead Access and Permissions  / Corporate
  - `AC-110473-07`: Account Managers and Inside Sales Representatives can create leads and
  - `AC-110473-08`: view or update leads within their Business Unit hierarchy.  / District
  - `AC-110473-09`: Managers/Partner Account Managers can create and update leads they own and
  - `AC-110473-10`: view leads within their Business Unit hierarchy.  / Sales
  - `AC-110473-11`: Leaders can create, view, update, reassign and share leads within their Business
  - `AC-110473-12`: Unit hierarchy.  / Corporate
  - `AC-110473-13`: Account Managers, District Managers/Partner Account Managers and Inside
  - `AC-110473-14`: Sales Representatives can reassign and share leads they own.  /  Restrictions  / Sales
  - `AC-110473-15`: users cannot delete lead records.  /  Regional Applicability  / The
  - `AC-110473-16`: security model applies globally across all regions. Any
  - `AC-110473-17`: regional exceptions must be identified and approved before implementation.
- FDD-001 facts for this story (verbatim, from `67-Lead_Scoring_Qualification_FDD_V 01.docx`):
  - The design applies globally across direct and partner-led business.
  - 1.2 Objective
  - The objective is to keep low-quality and duplicate records out of the pipeline and to apply one consistent lead-to-opportunity process across direct and partner business.
  - North America receives approximately 300 leads per month from campaigns, trade shows, web inquiries and leads created by district managers, with less than 5% direct lead volume.
  - It is used to restrict qualification to the path that applies to that lead type.
  - Rank
  - Requirement
  - Recommended OOB Field
  - Proposed Approach
  - 1 – Awareness
  - Initial interest or potential business
  - Default score on lead creation
  - Track newly identified leads.
  - Inside Sales and district managers keep assignment discretion regardless of score.
- SDD-001 excerpts (verbatim):
  - Approval261
  - Appendix A – Recommended workshop questions262
  - Appendix B – Solution design decision log template262
  - Document control
  - Dynamics 365 CRM solution design document
  - Partner & Channel Management • Customer & Account Management • Marketing & Customer Engagement • Lead & Opportunity Management • Quotation & Commercial Management • SalesOrder Management• Customer Service & Case Management • Installed Base, Warranty & Entitlements • Service & Support Management • Kn
- Sitemap labels named by the sources for this story: Business unit
- Waived gap rows touching this story (each => blocked-shell branch, quote the question in Comments):
  - GAP-002 (missing_security): Which roles or permissions apply to "It is used to restrict qualification to the path that applies to that lead type."?
  - GAP-007 (missing_security): Which roles or permissions apply to "The partner is visible on the lead and record ownership does not change."?
  - GAP-013 (missing_security): Which roles can view, create, edit, assign, and delete leads within each region?
  - GAP-014 (missing_security): Which roles or permissions apply to "<div><b>As a</b> sales leader,  </div><div><br> </div><div><b>I want</b> <span style="font-family:"Segoe UI";">lead visibil
  - GAP-015 (missing_security): Which roles or permissions apply to "<div><span></span> </div><div> </div><div><div><ol><li>Role and Regional Scope </li><ol style="list-style:lower-alpha;"><li
  - GAP-016 (missing_security): Which roles can assign?
  - GAP-017 (missing_security): Which roles or permissions apply to "Managers operate in NA, with the equivalent Partner Account Manager role"?
  - GAP-018 (missing_security): Which roles or permissions apply to "Sales Representatives operate in NA only. </li> </ol><li>Lead Access and Permissions </li><ol style="list-style:lower-alpha
  - GAP-019 (missing_security): Which roles or permissions apply to "Sales Representatives can reassign and share leads they own. </li> </ol><li>Restrictions </li><ol style="list-style:lower-a
  - GAP-020 (missing_security): Which roles or permissions apply to "security model applies globally across all regions. Any"?
  - GAP-022 (missing_security): Which roles or permissions apply to "Out of Scope
Lead visibility, edit rights and security roles, which are governed by the separate security design."?

## Story 110475 - Strategic account managers can manage, Assign to partners, and Collaborate on Enterprise Leads

- source_locator: `Lead_Scoring.xlsx#row-12`; area_path: `Day 2\CRM\Lead to Opportunity\Sales`; nearest feature: 67 - Lead Scoring & Qualification (115273)
- Description:
  As a Strategic Account Manager, I want to own and triage enterprise global leads, assign the appropriate partner, and collaborate with District Managers, 
  so that complex deals have clear accountability.
- Acceptance criteria (corpus ids):
  - `AC-110475-01`: User/ Inside sales team is able to assign leads to Strategic account manager basis the deal size manually.  /  A strategic account manager can own leads.  / They can select and assign a partner (using "Assigned Partner field") from the list of partners onboarded through Zinfi.  / SAM's can view all leads across teams and districts within their region.  / SAM can share the lead with District managers for collaboration purpose.  / The District manager is able to work on lead basis the shared edit access provided by the SAM
- FDD-001 facts for this story (verbatim, from `67-Lead_Scoring_Qualification_FDD_V 01.docx`):
  - UST® is a registered service mark of UST Global In
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - Project ID
- SDD-001 excerpts (verbatim):
  - 2.2 In scope
  - CRM / CE Area
  - Description
  - Customer & Account Management
  - Accounts, contacts, customer onboarding, customer master/data quality, segmentation, Customer 360, interaction history
  - Lead & Opportunity Management
- Sitemap labels named by the sources for this story: All Leads
- Waived gap rows touching this story (each => blocked-shell branch, quote the question in Comments):
  - GAP-008 (missing_integration): How should synchronization failures be handled?
  - GAP-023 (missing_validation): What should the tester observe when the record is assigned?

## Story 110476 - Configure Standardized Lead Disqualification Reasons for Consistent Reporting

- source_locator: `Lead_Scoring.xlsx#row-13`; area_path: `Day 2\CRM\Lead to Opportunity\Sales`; nearest feature: 67 - Lead Scoring & Qualification (115273)
- Description:
  As a sales user, 
  I want standardised reasons such as Lost, Cannot Contact, No Longer Interested, and Cancelled. 
  so that lost-lead reporting is consistent.
- Acceptance criteria (corpus ids):
  - `AC-110476-01`: 1. Users select a reason from the list. / 2. A reason is required when a lead is disqualified. / 3. Disqualified leads can be reported by reason, owner, source, and region.  / 4. This applies globally and would be followed consistently across all regions.
  - `AC-110476-02`: Please highlight any regional variations or exceptions that should be considered
- FDD-001 facts for this story (verbatim, from `67-Lead_Scoring_Qualification_FDD_V 01.docx`):
  - UST® is a registered service mark of UST Global In
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - Project ID
- SDD-001 excerpts (verbatim):
  - CRM Reporting & Analytics253
  - 16.1 Sales pipeline reporting253
  - 16.2 Lead/conversion reporting253
  - 16.3 Opportunity reporting253
  - 16.4 Customer/account reporting253
  - 16.5 Campaign performance253
- Sitemap labels named by the sources for this story: Followed
- Waived gap rows touching this story (each => blocked-shell branch, quote the question in Comments):
  - GAP-024 (missing_security): Which roles can reactivate?
  - GAP-025 (missing_validation): What should the tester observe when the record is blocked?

## Story 110477 - Reactivate Disqualified Leads and Return Them to Nurture

- source_locator: `Lead_Scoring.xlsx#row-14`; area_path: `Day 2\CRM\Lead to Opportunity\Sales`; nearest feature: 67 - Lead Scoring & Qualification (115273)
- Description:
  As a sales user, 
  I want to reactivate disqualified leads and return them to nurture 
  so that renewed interest can be progressed without recreating the record.
- Acceptance criteria (corpus ids):
  - `AC-110477-01`: 1. An authorized user can reactivate a disqualified lead. / 2. Previous status, reason, notes, and activities are retained.
- FDD-001 facts for this story (verbatim, from `67-Lead_Scoring_Qualification_FDD_V 01.docx`):
  - UST® is a registered service mark of UST Global In
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - Project ID
- SDD-001 excerpts (verbatim):
  - Lead & Opportunity Management (WS-CE-07, 07A)149
  - 9.1 Lead capture (cover WS-CE-07 in this title)149
  - Overview149
  - Process149
  - Data149
  - Configuration149
- Sitemap labels named by the sources for this story: Activities
- Waived gap rows touching this story (each => blocked-shell branch, quote the question in Comments):
  - GAP-026 (missing_security): Which roles can reactivate?

## Story 110478 - Detect and Review Duplicate Leads Using email, phone number Information

- source_locator: `Lead_Scoring.xlsx#row-15`; area_path: `Day 2\CRM\Lead to Opportunity\Sales`; nearest feature: 67 - Lead Scoring & Qualification (115273)
- Description:
  As an Inside Sales user, 
  I want duplicate lead creation restricted using status, email and existing active contact. 
  so that duplicate lead creation is minimized and existing records can be reviewed.
- Acceptance criteria (corpus ids):
  - `AC-110478-01`: 1. A warning appears when email, phone, contact, customer details match an existing record. / 2. Users can review the possible match before saving. / 3. Users can continue when the lead is genuinely unique.
- FDD-001 facts for this story (verbatim, from `67-Lead_Scoring_Qualification_FDD_V 01.docx`):
  - UST® is a registered service mark of UST Global In
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - Project ID
- SDD-001 excerpts (verbatim):
  - Approval261
  - Appendix A – Recommended workshop questions262
  - Appendix B – Solution design decision log template262
  - Document control
  - Dynamics 365 CRM solution design document
  - Partner & Channel Management • Customer & Account Management • Marketing & Customer Engagement • Lead & Opportunity Management • Quotation & Commercial Management • SalesOrder Management• Customer Service & Case Management • Installed Base, Warranty & Entitlements • Service & Support Management • Kn
- Sitemap labels named by the sources for this story: Customer
- Waived gap rows touching this story (each => blocked-shell branch, quote the question in Comments):
  - GAP-028 (missing_security): Which roles or permissions apply to "<div><b>As an</b> Inside Sales user,  </div><div><br> </div><div><b>I want</b> duplicate lead creation restricted using sta

## Story 110479 - Enable Team Collaboration on Opportunities While Retaining One Owner

- source_locator: `Lead_Scoring.xlsx#row-16`; area_path: `Day 2\CRM\Lead to Opportunity\Sales`; nearest feature: 67 - Lead Scoring & Qualification (115273)
- Description:
  As an opportunity owner, 
  I want multiple team members to update shared opportunity notes while one person remains the owner 
  so that collaboration does not compromise forecast accountability.
- Acceptance criteria (corpus ids):
  - `AC-110479-01`: 1. Authorized opportunity team members can add and update shared notes and activities. / 2. Owner creates tasks for respective owner for collaboration purpose. / 3. Tasks are tracked on a separate sub grid on opportunity
- FDD-001 facts for this story (verbatim, from `67-Lead_Scoring_Qualification_FDD_V 01.docx`):
  - Opportunity team collaboration, shared opportunity notes and a single forecast owner, which are covered by the opportunity design.
- SDD-001 excerpts (verbatim):
  - The solution will enable HeartStream users to identify and engage the appropriate partner based on the applicable business context while maintaining visibility of partner relationships and activities within CRM.
  - System roles and data ownership
  - Data element
  - System of record
  - CRM behavior
  - Partner legal and trading name, addresses
- Sitemap labels named by the sources for this story: Opportunity
- Waived gap rows touching this story (each => blocked-shell branch, quote the question in Comments):
  - GAP-033 (missing_security): Which roles can update, create?

## Story 121020 - Qualify B2C Lead Without Account Creation

- source_locator: `Lead_Scoring.xlsx#row-17`; area_path: `Day 2\CRM\Lead to Opportunity\Sales`; nearest feature: 67 - Lead Scoring & Qualification (115273)
- Description:
  As a Sales User, 
   I want to qualify a B2C Lead in Dynamics 365 CRM and create an Opportunity linked to an individual Contact, without requiring company information or creating an Account, 
  so that individual customer sales opportunities can be managed independently and subsequently forwarded to partners for further sales engagement.
- Acceptance criteria (corpus ids):
  - `AC-121020-01`: Sales users can qualify a B2C Lead without entering Company Name.  / Upon qualification, CRM creates or associates a Contact using the Lead's individual customer details.  / CRM creates an Opportunity linked to the Contact.  / User does not select account creation on Lead qualification.  / The qualified Lead is marked as Qualified and linked to the resulting Contact and Opportunity.  / Existing Contact matching should be considered to avoid duplicate Contact creation.  / Standard Lead qualification functionality used.
- FDD-001 facts for this story (verbatim, from `67-Lead_Scoring_Qualification_FDD_V 01.docx`):
  - UST® is a registered service mark of UST Global In
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - UST
  - 5 Polaris Way,
  - Aliso Viejo,
  - California 92656
  - United States
  - Project ID
- SDD-001 excerpts (verbatim):
  - CRM Reporting & Analytics253
  - 16.1 Sales pipeline reporting253
  - 16.2 Lead/conversion reporting253
  - 16.3 Opportunity reporting253
  - 16.4 Customer/account reporting253
  - 16.5 Campaign performance253
- Sitemap labels named by the sources for this story: Lead qualification
- Waived gap rows touching this story (each => blocked-shell branch, quote the question in Comments):
  - GAP-002 (missing_security): Which roles or permissions apply to "It is used to restrict qualification to the path that applies to that lead type."?
  - GAP-004 (missing_security): Which roles can create?
  - GAP-005 (missing_security): Which roles can approve, create?
  - GAP-035 (missing_business_rule): Which fields are mandatory before qualification?
  - GAP-037 (missing_security): Which roles can approve?
