# FNO sitemap map — FNO.xlsx Accounts Payable pass 1 (TC001–TC020)

## What

HSUS browser tour and skill update for **FNO.xlsx** sheet **Accounts Payable**: flyout inventory, verified `mi` values for FNO-critical leaves, and TC routing table. Added `.cursor/skills/fno-sitemap-map/accounts-payable-reference.md`; expanded `.cursor/skills/fno-sitemap-map/SKILL.md`; wired `accounts-payable-reference.md` into `.cursor/config.yaml` and `ps-step-improviser` reference list.

## Why

Operator closed General Ledger gap documentation at pass 3 and directed the sitemap tour to the next FNO module (**Accounts Payable**).

## How

1. Loaded TC actions from `FNO.xlsx` sheet **Accounts Payable**.
2. Signed-in HSUS: **Modules → Accounts payable** flyout (**Expand all**); direct `mi=` navigation for lists and setup pages that match FNO steps.
3. Recorded failed `mi` probes (`PaymMode`, `VendPaymModeTable`, `VendAgingReport`, `VendAgingBalance`, …); closed error dialogs before continuing.
4. Left GL partial items in `general-ledger-reference.md` § pass 3 unchanged (cross-linked from AP reference).

## Validation

| Check | Result |
| --- | --- |
| FNO AP cases TC001–TC013, TC016–TC020 have HSUS navigation row | PASS — table in accounts-payable-reference.md |
| Verified `mi` only where URL loaded | PASS — 7 pages |
| No invented dialog/report fields | PASS — pass 1 gaps table |
| Config FNO `reference` includes accounts-payable-reference.md | PASS |

## Workflow status

COMPLETE (skill/reference artifact; not a public slash command).

## Manual Effort Summary

One browser pass pass 1; no Open DQ.

## Workflow Metrics Summary

not reported (ad-hoc skill maintenance).

## Open Items

- **Vendor aging report** parameter dialog and `mi` (open from flyout, not direct URL guess).
- Journal **Validate** / **Post**, **Settle transactions**, **Payment proposal**, posted **Reverse**, **Print** (TC003–TC008, TC019).
- Vendor **On hold** dialog, **New** vendor address/contact, PO workflow (TC002), duplicate/missing-group messages (TC013, TC020).

## Next command

AP pass 2 on partial dialogs above, or continue FNO.xlsx to the next module when directed.
