# MSD test-case plan — Lead_Scoring batch 3 (scenarios 11–15)

Stories: 110476, 110477, 110478, 110479, 121020. Application CRM. No OOB recipe matched; waived gaps and click paths → blocked shells.


## Story 110476 — Configure Standardized Lead Disqualification Reasons for Consistent Reporting

- **TC-110476-001** — 110476-AC1 — Verify: a disqualification reason can be selected from the agreed list
  - Criteria: 1. Users select a reason from the list.
  - Locator: Lead_Scoring.xlsx#row-13 | branch-select-reason
  - AC: AC-110476-01 | GAP: — | BR: —
- **TC-110476-002** — 110476-AC1 — Verify: disqualification cannot complete until a reason value is supplied
  - Criteria: 2. A reason is required when a lead is disqualified.
  - Locator: Lead_Scoring.xlsx#row-13 | branch-required-on-disqualify
  - AC: AC-110476-01 | GAP: — | BR: —
- **TC-110476-003** — 110476-AC1 — Verify: lost-lead reporting can slice disqualified leads by reason, owner, source, and region
  - Criteria: 3. Disqualified leads can be reported by reason, owner, source, and region.
  - Locator: Lead_Scoring.xlsx#row-13 | branch-reporting
  - AC: AC-110476-01 | GAP: — | BR: —
- **TC-110476-004** — 110476-AC1 — Verify: the disqualification reason list applies globally across regions
  - Criteria: 4. This applies globally and would be followed consistently across all regions.
  - Locator: Lead_Scoring.xlsx#row-13 | branch-global
  - AC: AC-110476-01 | GAP: — | BR: —
- **TC-110476-005** — 110476-AC2 — Verify: stakeholders can document regional exceptions for disqualification reasons
  - Criteria: Please highlight any regional variations or exceptions that should be considered
  - Locator: Lead_Scoring.xlsx#row-13 | branch-regional
  - AC: AC-110476-02 | GAP: — | BR: —
- **TC-110476-006** — 110476-N/A — Verify: waived gap GAP-024 behavior is confirmed
  - Criteria: Which roles can reactivate?
  - Locator: Lead_Scoring.xlsx#row-13
  - AC: AC-110476-01 | GAP: GAP-024 | BR: —
- **TC-110476-007** — 110476-N/A — Verify: waived gap GAP-025 behavior is confirmed
  - Criteria: What should the tester observe when the record is blocked?
  - Locator: Lead_Scoring.xlsx#row-13
  - AC: AC-110476-01 | GAP: GAP-025 | BR: —

## Story 110477 — Reactivate Disqualified Leads and Return Them to Nurture

- **TC-110477-001** — 110477-AC1 — Verify: a disqualified lead record can return to nurture without creating a new lead
  - Criteria: 1. An authorized user can reactivate a disqualified lead.
  - Locator: Lead_Scoring.xlsx#row-14
  - AC: AC-110477-01 | GAP: — | BR: —
- **TC-110477-002** — 110477-AC1 — Verify: previous status, reason, notes, and activities are retained after reactivation
  - Criteria: 2. Previous status, reason, notes, and activities are retained.
  - Locator: Lead_Scoring.xlsx#row-14
  - AC: AC-110477-01 | GAP: — | BR: —
- **TC-110477-003** — 110477-AC1 — Verify: a generic authorized user can perform reactivation
  - Criteria: 1. An authorized user can reactivate a disqualified lead. 2. Previous status, reason, notes, and activities are retained.
  - Locator: Lead_Scoring.xlsx#row-14
  - AC: AC-110477-01 | GAP: — | BR: BR-013
- **TC-110477-004** — 110477-AC1 — Verify: a generic unauthorized user cannot perform reactivation
  - Criteria: 1. An authorized user can reactivate a disqualified lead. 2. Previous status, reason, notes, and activities are retained.
  - Locator: Lead_Scoring.xlsx#row-14
  - AC: AC-110477-01 | GAP: — | BR: BR-013
- **TC-110477-005** — 110477-N/A — Verify: waived gap GAP-026 security for reactivation is confirmed
  - Criteria: Which roles can reactivate?
  - Locator: Lead_Scoring.xlsx#row-14
  - AC: AC-110477-01 | GAP: GAP-026 | BR: —

## Story 110478 — Detect and Review Duplicate Leads Using email, phone number Information

- **TC-110478-001** — 110478-AC1 — Verify: the user is alerted when lead details match an existing email, phone, contact, or customer record
  - Criteria: 1. A warning appears when email, phone, contact, customer details match an existing record.
  - Locator: Lead_Scoring.xlsx#row-15
  - AC: AC-110478-01 | GAP: — | BR: —
- **TC-110478-002** — 110478-AC1 — Verify: the user can review a possible duplicate match before saving
  - Criteria: 2. Users can review the possible match before saving.
  - Locator: Lead_Scoring.xlsx#row-15
  - AC: AC-110478-01 | GAP: — | BR: —
- **TC-110478-003** — 110478-AC1 — Verify: the user can continue saving when the lead is genuinely unique
  - Criteria: 3. Users can continue when the lead is genuinely unique.
  - Locator: Lead_Scoring.xlsx#row-15
  - AC: AC-110478-01 | GAP: — | BR: —
- **TC-110478-004** — 110478-N/A — Verify: waived gap GAP-028 security for duplicate detection is confirmed
  - Criteria: Which roles or permissions apply to "<div><b>As an</b> Inside Sales user,  </div><div><br> </div><div><b>I want</b> duplicate lead creation restricted using status, email and existing active contact."?
  - Locator: Lead_Scoring.xlsx#row-15
  - AC: AC-110478-01 | GAP: GAP-028 | BR: —

## Story 110479 — Enable Team Collaboration on Opportunities While Retaining One Owner

- **TC-110479-001** — 110479-AC1 — Verify: forecast ownership stays with one user while teammates edit the shared activity stream
  - Criteria: 1. Authorized opportunity team members can add and update shared notes and activities.
  - Locator: Lead_Scoring.xlsx#row-16
  - AC: AC-110479-01 | GAP: — | BR: —
- **TC-110479-002** — 110479-AC1 — Verify: the opportunity owner can create tasks for collaboration
  - Criteria: 2. Owner creates tasks for respective owner for collaboration purpose.
  - Locator: Lead_Scoring.xlsx#row-16
  - AC: AC-110479-01 | GAP: — | BR: —
- **TC-110479-003** — 110479-AC1 — Verify: collaboration tasks appear on a separate sub grid on the opportunity
  - Criteria: 3. Tasks are tracked on a separate sub grid on opportunity
  - Locator: Lead_Scoring.xlsx#row-16
  - AC: AC-110479-01 | GAP: — | BR: —
- **TC-110479-004** — 110479-AC1 — Verify: a generic authorized user can collaborate on a shared opportunity
  - Criteria: 1. Authorized opportunity team members can add and update shared notes and activities. 2. Owner creates tasks for respective owner for collaboration purpose. 3. Tasks are tracked on a separate sub grid on opportunity
  - Locator: Lead_Scoring.xlsx#row-16
  - AC: AC-110479-01 | GAP: — | BR: BR-005
- **TC-110479-005** — 110479-AC1 — Verify: a generic unauthorized user cannot update shared opportunity collaboration
  - Criteria: 1. Authorized opportunity team members can add and update shared notes and activities. 2. Owner creates tasks for respective owner for collaboration purpose. 3. Tasks are tracked on a separate sub grid on opportunity
  - Locator: Lead_Scoring.xlsx#row-16
  - AC: AC-110479-01 | GAP: — | BR: BR-005
- **TC-110479-006** — 110479-N/A — Verify: waived gap GAP-033 opportunity collaboration security is confirmed
  - Criteria: Which roles can update, create?
  - Locator: Lead_Scoring.xlsx#row-16
  - AC: AC-110479-01 | GAP: GAP-033 | BR: —

## Story 121020 — Qualify B2C Lead Without Account Creation

- **TC-121020-001** — 121020-AC1 — Verify: a B2C lead can be qualified without entering Company Name
  - Criteria: Sales users can qualify a B2C Lead without entering Company Name.
  - Locator: Lead_Scoring.xlsx#row-17
  - AC: AC-121020-01 | GAP: — | BR: —
- **TC-121020-002** — 121020-AC1 — Verify: qualification creates or associates a Contact from individual lead details
  - Criteria: Upon qualification, CRM creates or associates a Contact using the Lead's individual customer details.
  - Locator: Lead_Scoring.xlsx#row-17
  - AC: AC-121020-01 | GAP: — | BR: —
- **TC-121020-003** — 121020-AC1 — Verify: qualification creates an Opportunity linked to the Contact
  - Criteria: CRM creates an Opportunity linked to the Contact.
  - Locator: Lead_Scoring.xlsx#row-17
  - AC: AC-121020-01 | GAP: — | BR: —
- **TC-121020-004** — 121020-AC1 — Verify: account creation is not selected during B2C lead qualification
  - Criteria: User does not select account creation on Lead qualification.
  - Locator: Lead_Scoring.xlsx#row-17
  - AC: AC-121020-01 | GAP: — | BR: —
- **TC-121020-005** — 121020-AC1 — Verify: the qualified lead links to the resulting Contact and Opportunity
  - Criteria: The qualified Lead is marked as Qualified and linked to the resulting Contact and Opportunity.
  - Locator: Lead_Scoring.xlsx#row-17
  - AC: AC-121020-01 | GAP: — | BR: —
- **TC-121020-006** — 121020-AC1 — Verify: existing Contact matching is considered to avoid duplicate contacts
  - Criteria: Existing Contact matching should be considered to avoid duplicate Contact creation.
  - Locator: Lead_Scoring.xlsx#row-17
  - AC: AC-121020-01 | GAP: — | BR: —
- **TC-121020-007** — 121020-AC1 — Verify: B2C qualification follows the standard lead qualification capability
  - Criteria: Standard Lead qualification functionality used.
  - Locator: Lead_Scoring.xlsx#row-17
  - AC: AC-121020-01 | GAP: — | BR: —
- **TC-121020-008** — 121020-N/A — Verify: waived gap GAP-002 B2C qualification behavior is confirmed
  - Criteria: Which roles or permissions apply to "It is used to restrict qualification to the path that applies to that lead type."?
  - Locator: Lead_Scoring.xlsx#row-17
  - AC: AC-121020-01 | GAP: GAP-002 | BR: —
- **TC-121020-009** — 121020-N/A — Verify: waived gap GAP-004 B2C qualification behavior is confirmed
  - Criteria: Which roles can create?
  - Locator: Lead_Scoring.xlsx#row-17
  - AC: AC-121020-01 | GAP: GAP-004 | BR: —
- **TC-121020-010** — 121020-N/A — Verify: waived gap GAP-005 B2C qualification behavior is confirmed
  - Criteria: Which roles can approve, create?
  - Locator: Lead_Scoring.xlsx#row-17
  - AC: AC-121020-01 | GAP: GAP-005 | BR: —
- **TC-121020-011** — 121020-N/A — Verify: waived gap GAP-035 B2C qualification behavior is confirmed
  - Criteria: Which fields are mandatory before qualification?
  - Locator: Lead_Scoring.xlsx#row-17
  - AC: AC-121020-01 | GAP: GAP-035 | BR: —
- **TC-121020-012** — 121020-N/A — Verify: waived gap GAP-037 B2C qualification behavior is confirmed
  - Criteria: Which roles can approve?
  - Locator: Lead_Scoring.xlsx#row-17
  - AC: AC-121020-01 | GAP: GAP-037 | BR: —
