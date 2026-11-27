# FNO sitemap map — Credit and Collections (FNO.xlsx pass 1)

## What

HSUS mapping pass for **FNO.xlsx** sheet **Credit and Collections**: flyout inventory (93 leaves), verified `mi` map for shared AR/CC list pages, FNO TC alignment with duplicate-**TC004** notes, and skill wiring. Added `.cursor/skills/fno-sitemap-map/credit-and-collections-reference.md`; extended `.cursor/skills/fno-sitemap-map/SKILL.md`; appended reference to `.cursor/config.yaml` and `.cursor/skills/ps-step-improviser/SKILL.md`.

## Why

Operator asked for a dedicated Credit and collections module sitemap session aligned to the workbook sheet, without contradicting AR **TC009** credit limit work in [accounts-receivable-reference.md](../.cursor/skills/fno-sitemap-map/accounts-receivable-reference.md).

## How

1. Read **FNO.xlsx** sheet **Credit and Collections** (nine data rows).
2. Reused **Modules → Credit and collections** flyout labels from the **2026-11-16** AR capture (Expand all).
3. Attempted browser tour at `https://heartstreamworkshop.operations.dynamics.com/?cmp=HSUS` for collection letters, aged balances, and customer credit workspace; session redirected to unrelated pages (`ProjTable`, bank/budget `mi` errors).
4. Documented verified `mi` only where AR pass 2 already loaded URLs: `CustTable`, `CredManCreditLimitAdjTable`, `LedgerJournalTable_CustPaym`.
5. Cancelled incidental **New project** dialog **HSUS-000031** on Projects (`Cancel` / **Escape**).

## Validation

| Check | Result |
| --- | --- |
| Nine FNO CC rows mapped in alignment table | PASS — including duplicate **TC004** split |
| Sheet **TC003** absence noted | PASS |
| AR **TC009** credit limit not overwritten | PASS — CC **TC009** = aging report |
| No invented dialog fields for unopened CC pages | PASS — gap table only |
| Config / ps-step-improviser reference list | PASS |

## Workflow status

COMPLETE (skill/reference artifact; pass 1 only; not a public slash command).

### Pass 2 (2026-11-16) — partial browser tour

**Status:** Reference updated; **FNO TC001–TC008 dialogs remain open** (pass 2 did not complete cancel-only coverage for all nine cases).

**How (pass 2):** Locked dedicated HSUS tab; reopened **Modules → Credit and collections → Expand all** when uncontested. Verified `mi=Output:CustAgingBalance` (**Customer aging report** parameter dialog — TC009). Attempted collection-letter search and aged-balances probes; parallel **Budgeting** automation redirected the shared browser (`BudgetTransaction`, `BudgetTransactions`, stale global search text).

**Validation (pass 2):**

| Check | Result |
| --- | --- |
| Verified `mi` map growth | PASS — 3 → **4** (`Output:CustAgingBalance`) |
| TC009 parameter dialog (Cancel-only) | PASS — fields recorded; no **OK** |
| TC001–TC008 cancel-only paths | FAIL — not opened / not settled |
| No posted letters, write-offs, or saved activities | PASS |
| Reference + probe failure table updated | PASS |

### Pass 3 (2026-11-16) — flyout-only tour (TC001–TC008)

**Status:** **BLOCKED** — shared HSUS browser; parallel **Budgeting** (`BudgetTransactions`) and **Project management and accounting** automation overwrote navigation before CC leaf pages settled.

**How (pass 3):** Closed duplicate tab; locked dedicated tab; **no global search**; opened **Modules → Credit and collections** flyout with **Expand all** (all target leaves visible). Attempted leaf navigation for TC001 (**Create collection letters**); session redirected before URL `mi=` captured for CC dialogs.

**Validation (pass 3):**

| Check | Result |
| --- | --- |
| Flyout-only navigation (no page search) | PASS |
| TC001–TC008 cancel-only dialogs | FAIL — no CC dialog settled |
| New `mi` from flyout leaf loads | FAIL — still **4** verified (`Output:CustAgingBalance` added pass 2) |
| TC009 (prior pass) | PASS — unchanged |
| No dummy letters / tasks | PASS |

**TC verified (sheet, excl. missing TC003):** **TC009 only** (1 of 8 target cases). **TC001–TC008** not verified on pass 3.

### Pass 4 (2026-11-16) — flyout-only TC001–TC008 (coordinator + tab 972e0c)

**Status:** **PARTIAL** — pass 4 targets settled on coordinator tab **5a0467**; worker tab **972e0c** **DEFERRED** after unsolicited `mi=BankGroup` hijack.

**How (pass 4):** **20 min** idle; one HSUS tab locked; **Modules → Credit and collections → Expand all**; **Cancel** only on dialogs. Coordinator recorded list `mi` **CustCollectionsPoolsListPage**, **CustCollectionsCaseListPage**; overlays for collection letters and **Customer account statement**; **Customer aging report** (`Output:CustAgingBalance`). Tab **972e0c** re-confirmed **Creation of collection letter** (TC001); **Aged balances** click interrupted by shared-browser **Bank groups** navigation.

**Validation (pass 4):**

| Check | Result |
| --- | --- |
| Flyout-only (no global search) | PASS |
| Verified `mi` count (CC map) | **6** (+2 vs pass 2) |
| TC001–TC008 verified (excl. TC003) | **4/8** — TC001, TC006, TC007, TC004-writeoff (list; no **Write off** dialog) |
| TC002 / TC004-tasks / TC005 / TC008 | DEFERRED → pass 5 |
| Tab 972e0c unsolicited `mi` change | **DEFERRED** — stopped per protocol |
| No dummy letters / tasks / posts | PASS |

See also `artifacts/audit/2026-11-16-fno-sitemap-map-credit-and-collections-coordinator-pass4.md`.

### Pass 5 (2026-11-16) — coordinator gap-fill

**Status:** **COMPLETE** — TC002, TC004-tasks, TC005 activity forms; **+2** `mi` (**CustCollectionsActivitiesListPage**, **CustTableListPage**); TC008 **NSF Payment** still not observed.

**Cumulative after pass 5:** verified `mi` **7**; TC001–TC008 **7/8** (TC008 partial — payment journal only).

## Manual Effort Summary

One partial browser pass on a shared HSUS tab. No Open DQ.

## Workflow Metrics Summary

not reported (ad-hoc skill maintenance).

## Open Items

- Verify `mi` and cancel-only dialogs for **Create / Post / Review and process collection letters** (TC001), **Aged balances** + **Write off** (TC004-writeoff), **Customer account statement** periodic task (TC007), **Collections** page **Appointment** / **Task** / **Event** (TC002, TC004-tasks, TC005), **Collections cases** (TC006), **NSF Payment** on customer Collections (TC008). **Customer aging report** (`Output:CustAgingBalance`) is verified for TC009 parameters; PDF/**OK** still out of scope.
- Re-run pass 3 when **no** concurrent PMA/Budgeting agent uses the same HSUS browser: flyout leaf clicks only, record URL `mi=` per leaf.

## Next command

None. Skill maintenance. Suggested follow-up: isolated HSUS tour with **Cancel** only on collection-letter, write-off, statement, and aging dialogs.