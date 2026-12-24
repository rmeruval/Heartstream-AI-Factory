# MSD test-case plan — Lead_Scoring batch 2 — 2026-12-24

Stories: **110469**, **110470**, **110471**, **110473**, **110475** (scenario_id **6–10**). Application: CRM unless noted. No OOB recipe matched; waived requirement gaps and waived click path **ACT-008** (110471) → **blocked-shell** cases only. Security Role: **Not Confirmed** on every case.

---

## Story 110469 — Send Assigned Partner Leads and Handoff Details from Dynamics 365 to B2B portal

**Locator:** `Lead_Scoring.xlsx#row-8` | **Scenario:** 6 | **AC corpus:** `AC-110469-01`

| Case | Title tag | Branch / outcome | Locator suffix | GAP / BR |
|------|-----------|------------------|----------------|----------|
| TC-110469-001 | AC1 | Only approved partner assignments sent to B2B | `#AC1` | GAP-008 (waived, Comments) |
| TC-110469-002 | AC2 | Agreed handoff fields transferred once | `#AC2` | BR-002, GAP-008 |
| TC-110469-003 | AC3 | Success and failure logged | `#AC3` | BR-003, BR-004 |
| TC-110469-004 | AC3 | Synchronization failure handling (integration) | `#GAP-008` | GAP-008, BR-004 |

**Criteria covered:** All three numbered items under `AC-110469-01` plus waived integration-failure branch (GAP-008). **FDD-001** cited (Assigned Partner; ZINFI Lead ID). **Notes:** No named sitemap; steps are blocked shells.

---

## Story 110470 — [B2B] Sync Partner Lead Status… from B2B to Dynamics 365

**Locator:** `Lead_Scoring.xlsx#row-9` | **Scenario:** 7 | **AC corpus:** `AC-110470-01`

| Case | Title tag | Branch / outcome | Locator suffix | GAP |
|------|-----------|------------------|----------------|-----|
| TC-110470-001 | AC1 | B2B statuses map to D365 lead statuses | `#status-map` | GAP-010 |
| TC-110470-002 | AC2 | Source and last-sync time visible | `#last-sync` | — |
| TC-110470-003 | AC3 | Failed/unmatched updates logged | `#fail-log` | GAP-011 |
| TC-110470-004 | AC3 | Sync failure handling | `#GAP-011` | GAP-011 |

**Criteria covered:** All three numbered items under `AC-110470-01` plus GAP-011 failure branch. **FDD-001** (ZINFI Integration). Commerce area path; blocked shells.

---

## Story 110471 — Score and Prioritize Leads Using Configurable Business Criteria

**Locator:** `Lead_Scoring.xlsx#row-10` | **Scenario:** 8 | **AC corpus:** `AC-110471-01`

| Case | Title tag | Branch / outcome | Locator suffix | GAP / click |
|------|-----------|------------------|----------------|-------------|
| TC-110471-001 | AC1 | Score from approved criteria/weights | `#crit1` | ACT-008 waived |
| TC-110471-002 | AC2 | Scores in bands 1–5 | `#crit2` | — |
| TC-110471-003 | AC3 | Score recalculates on data change | `#crit3` | — |
| TC-110471-004 | AC1 | Scoring security / triage permissions | `#GAP-012` | GAP-012 |

**Criteria covered:** Full `AC-110471-01` text (three numbered items) across positive cases; GAP-012 security branch. Waived **ACT-008** makes AC1 execution a blocked shell.

---

## Story 110473 — Restrict Lead Access and Editing by Region, Role, and Authorization

**Locator:** `Lead_Scoring.xlsx#row-11` | **Scenario:** 9 | **AC corpus:** `AC-110473-01` … `AC-110473-17`

| Case | Title tag | Scope | AC ids cited | GAP ids (waived, Comments) |
|------|-----------|-------|--------------|----------------------------|
| TC-110473-001 | AC1 | Role and regional scope | 01–06 | GAP-013, GAP-017, GAP-018 |
| TC-110473-002 | AC2 | Lead access / BU hierarchy | 07–14 | GAP-014–016, GAP-019; sitemap **Leads** + **Business unit** (Check Access) |
| TC-110473-003 | AC3 | Sales users cannot delete leads | 15 | GAP-002 |
| TC-110473-004 | AC4 | Global security model | 16–17 | GAP-020, GAP-022 |
| TC-110473-005 | N/A | Partner visibility / ownership | 07 | GAP-007 |
| TC-110473-006 | N/A | Qualification path restriction | 07 | GAP-002 |

**Criteria covered:** All seventeen corpus AC fragments for 110473 appear in traceability across these cases. Named business roles stay in descriptions; Security Role **Not Confirmed** per waived security gaps.

---

## Story 110475 — Strategic account managers… Enterprise Leads

**Locator:** `Lead_Scoring.xlsx#row-12` | **Scenario:** 10 | **AC corpus:** `AC-110475-01`

| Case | Title tag | AC list item (from `AC-110475-01`) | Locator | GAP |
|------|-----------|-----------------------------------|---------|-----|
| TC-110475-001 | AC1 | Inside sales assigns to SAM by deal size | `#item1` | GAP-023 |
| TC-110475-002 | AC2 | SAM owns leads | `#item2` | — |
| TC-110475-003 | AC3 | Assigned Partner from Zinfi partners | `#item3` | GAP-023 |
| TC-110475-004 | AC4 | SAM views all leads in region | `#item4` | — |
| TC-110475-005 | AC5 | SAM shares with district managers | `#item5` | — |
| TC-110475-006 | AC6 | DM works with shared edit access | `#item6` | — |
| TC-110475-007 | AC3 | Assignment observation (validation) | `#GAP-023` | GAP-023 |
| TC-110475-008 | AC3 | Zinfi sync failure handling | `#GAP-008` | GAP-008 |

**Criteria covered:** Six acceptance bullets under `AC-110475-01` plus waived GAP-023 and GAP-008 branches. **Sitemap:** **Leads** → **All Leads** view on applicable steps (blocked shells).

---

## Extraction notes

- **Confidence:** medium (all execution paths blocked pending clarification; corpus and waived-gap mapping are explicit).
- **open_dq[]:** none raised from this batch (gaps already waived in register).
- **Validator prep:** `validate-traceability` PASS on batch cases with corpus filtered to these five stories and rules **BR-002/003/004**; `check_authoring_contract`, `check_acceptance_coverage`, `check_cases_coherence`, and `check_cases_distinct` PASS (0 critical).