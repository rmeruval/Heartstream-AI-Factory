# FNO sitemap map — Cash and Bank Management (FNO.xlsx TC001–TC008)

## What

HSUS browser tour and skill update for **FNO.xlsx** sheet **Cash and Bank Management**: flyout inventory (**102** leaf labels), verified `mi` for bank setup/list pages, TC routing table with AR/AP cross-references, and gap list.

Deliverables:

- `.cursor/skills/fno-sitemap-map/cash-and-bank-management-reference.md`
- `.cursor/skills/fno-sitemap-map/SKILL.md` (Cash and bank management section + reference links)
- `.cursor/config.yaml` FNO `reference` entry

## Why

Operator requested Cash and Bank Management sitemap mapping aligned to eight FNO test cases, mirroring Accounts receivable reference structure.

## How

1. Loaded TC actions from `FNO.xlsx` sheet **Cash and Bank Management** (TC001–TC008).
2. Signed-in HSUS: **Modules → Cash and bank management** flyout (**Expand all**); captured full leaf list.
3. Opened **Bank groups** (`mi=BankGroup`) and **Bank accounts** (`mi=BankAccountTable`); recorded columns, fast tabs, and **Reconcile** commands.
4. Mapped TC003–TC006 and TC007 to existing AR/AP reference rows; no payment post or settle execution.
5. Probed `mi=BankReconciliation` (menu error). Did not open **Account reconciliation** workspace or save dummy bank data.

### Pass 2 (2026-11-16, tab 972e0c)

1. **TC001** `BankGroup`: list columns; **General** **Currency** on **BankEUR**; **New** + **Back** (no save).
2. **TC002** `BankAccountTableListPage` / **New** on `BankAccountTable`: **General** and **Additional identification** fields.
3. **TC005** **BOA** → **Account reconciliation** → **Bank statement** workspace (`mi` unchanged **BankAccountTableListPage**). Re-probed `mi=BankReconciliation` → **Buffer for call of BankReconciliation is not specified.**
4. **TC008** **Save** on incomplete **New** → **Field 'Main account' must be filled in.**; discarded unsaved.
5. Updated reference gap table and SKILL pass 2 notes. No dummy bank group or bank account persisted.

## Validation

| Check | Result |
| --- | --- |
| FNO CBM cases TC001–TC008 have an HSUS navigation row | PASS — table in cash-and-bank-management-reference.md |
| Verified `mi` only where URL loaded | PASS — 2 leaf pages (`BankGroup`, `BankAccountTableListPage`); detail `BankAccountTable` |
| Pass 2 `mi` delta | **+0** (list `mi` clarified) |
| No invented reconciliation/post dialog fields | PASS — gap table |
| Config FNO `reference` includes cash-and-bank-management-reference.md | PASS |

## Workflow status

COMPLETE (skill/reference artifact; not a public slash command).

## Manual Effort Summary

One browser pass on shared HSUS session. Session remained signed in. No Open DQ.

## Workflow Metrics Summary

not reported (ad-hoc skill maintenance).

## Open Items

- TC005 flyout **Bank statement reconciliation → Bank accounts** distinct `mi` (not flyout-opened pass 2).
- TC005 **Bank reconciliation** flyout leaf / `mi=BankReconciliation` (buffer error).
- TC005 **Reconcile account**, manual match, statement **Transactions** (tour rule — not run).
- TC003–TC007 payment settle/post validation paths (AR/AP references only).

### Pass 2 gaps closed

- TC001 list columns, **New** cancel, **General** **Currency**.
- TC002 **New** form fields (**Set up** = **New** on same page).
- TC005 **Account reconciliation** workspace labels.
- TC008 main-account-required message text.

## Next command

None. Skill maintenance. A later pass can open gap dialogs with **Cancel** only, still without reconciliation post or payment post.