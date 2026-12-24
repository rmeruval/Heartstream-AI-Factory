# MSD test-case plan — Lead_Scoring batch 1 (2026-12-24)

Stories: **110464** (scenario 1), **110465** (2), **110466** (3), **110467** (4), **110468** (5). Application: **CRM** (Sales Hub). No OOB recipe expansion (`matched_recipe` 0). Waived gaps → **blocked shells** where noted.

Confidence: **medium** (waived security/validation gaps, no recipe navigation expansion).

---

## 110464 — Capture Complete Lead Inquiry Details for Consistent Qualification

**Locator:** `Lead_Scoring.xlsx#row-3` · **AC:** `AC-110464-01`

| Public ID | Title tag | Branch / outcome | Path | Locator suffix | GAP / BR |
|-----------|-----------|------------------|------|----------------|----------|
| TC-110464-001 | AC1 | Required inquiry details entered and saved | Happy | row-3 | — |
| TC-110464-002 | AC1 | Authorized user views saved inquiry (Information) | Happy | row-3#view-saved | BR-001 (authorized) |
| TC-110464-003 | AC1 | Dictionary mandatory fields before qualification | Validation shell | row-3#GAP-001 | GAP-001 |
| TC-110464-004 | AC1 | Qualification path security | Negative shell | row-3#GAP-002 | GAP-002 |
| TC-110464-005 | AC1 | Observe prevention when mandatory missing | Negative shell | row-3#GAP-003 | GAP-003 |
| TC-110464-006 | AC1 | Unauthorized user (generic) | Negative shell | row-3#BR-001-unauthorized | BR-001 |

**Criteria covered:** AC points 1–4 and derived BR-001 (authorized + unauthorized). **Happy_path_criteria** quoted in each case description.

---

## 110465 — Configure Standardized Lead Sources for Tracking and Reporting

**Locator:** `Lead_Scoring.xlsx#row-4` · **AC:** `AC-110465-01` · No waived gaps on this story.

| Public ID | Branch (AC list item) | Path | Locator suffix |
|-----------|----------------------|------|----------------|
| TC-110465-001 | Create lead with lead source captured | Happy | row-4 |
| TC-110465-002 | Select lead source from agreed list | Happy | row-4#agreed-list |
| TC-110465-003 | Lead source required before qualify | Negative | row-4#require-source |
| TC-110465-004 | Filter views / report by lead source | Happy | row-4#filter-view |

**Sitemap:** Leads navigation; **Lead Source** header control (crm-sitemap-map).

---

## 110466 — Qualify Leads Using Mandatory Budget, Timeline, Buyer, Quantity, and Purchase-Intent Criteria

**Locator:** `Lead_Scoring.xlsx#row-5` · **AC:** `AC-110466-01`

| Public ID | Branch | Role | Path | Locator suffix | GAP |
|-----------|--------|------|------|----------------|-----|
| TC-110466-001 | Mandatory fields visible | Inside Sales user | Happy | row-5#inside-mandatory-visible | — |
| TC-110466-002 | Mandatory fields visible | district manager user | Happy | row-5#dm-mandatory-visible | — |
| TC-110466-003 | Qualification blocked (missing field) | Inside Sales user | Negative | row-5#inside-blocked-qualify | — |
| TC-110466-004 | Qualification blocked (missing field) | district manager user | Negative | row-5#dm-blocked-qualify | — |
| TC-110466-005 | Qualify links opportunity and contact | Inside Sales user | Happy | row-5#inside-qualify-link | — |
| TC-110466-006 | Qualify links opportunity and contact | district manager user | Happy | row-5#dm-qualify-link | — |
| TC-110466-007 | Roles that can create | — | shell | row-5#GAP-004 | GAP-004 |
| TC-110466-008 | Roles that can approve/create on qualify | — | shell | row-5#GAP-005 | GAP-005 |

Named actors kept separate (not collapsed to generic authorized user).

---

## 110467 — Assign Leads to the Correct District Manager by Geography and Coverage

**Locator:** `Lead_Scoring.xlsx#row-6` · **AC:** `AC-110467-01`

| Public ID | Branch (`or` in AC) | Path | Locator suffix |
|-----------|---------------------|------|----------------|
| TC-110467-001 | Assign to District manager (DM) | Happy | row-6 |
| TC-110467-002 | Assign to Strategic Account Manager (SAM) | Happy | row-6#SAM |

**Sitemap:** Leads → **Assign** (Assign Lead dialog).

---

## 110468 — District Managers select and Assign the Best-Fit Distributor Partner to Each Lead

**Locator:** `Lead_Scoring.xlsx#row-7` · **AC:** `AC-110468-01`

| Public ID | AC branch | Path | Locator suffix | GAP |
|-----------|-----------|------|----------------|-----|
| TC-110468-001 | Partner lookup on lead | Happy | row-7 | — |
| TC-110468-002 | Only active Partner accounts | Validation | row-7#partner-type | — |
| TC-110468-003 | District manager selects partner | Happy | row-7#select-partner | — |
| TC-110468-004 | Partner visible / ownership | shell | row-7#GAP-007 | GAP-007 |
| TC-110468-005 | Observation when record approved | shell | row-7#GAP-006 | GAP-006 |
| TC-110468-006 | Qualification path roles | shell | row-7#GAP-002 | GAP-002 |

---

## Batch totals

| Story | Cases | Blocked shells |
|-------|------:|---------------:|
| 110464 | 6 | 4 |
| 110465 | 4 | 0 |
| 110466 | 8 | 2 |
| 110467 | 2 | 0 |
| 110468 | 6 | 3 |
| **Total** | **26** | **9** |

## Traceability

Every case: `US`, `AC-{story}-01`, `FDD-001` where design cited; `BR-001` on 110464 authorized-view and unauthorized shells.

## Extraction notes

- Step 1 CRM: `From the left navigation menu, select Leads.` with page expected suffixed by public Test Case ID.
- Blocked shells: `Execution Status: Blocked - Pending Clarification`, `3) Security Role: Not Confirmed`, step expected `To be confirmed for TC-{story}-{nnn}.`
- Regional-variation ask on 110464/110465 AC text not modeled as a test branch (stakeholder review, not executable CRM path).