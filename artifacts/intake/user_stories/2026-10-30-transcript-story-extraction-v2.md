# Transcript story extraction — Fixed Assets — 2026-10-30 v2

## Sources

| Role | Path |
|------|------|
| Transcript | `call-transcript--D365 Finance - Fixed Assets (acquire to dispose) UST Led Workshop.txt` |
| Minutes | `HeartStream - Workshop Meeting Minutes_WS 08 Fixed asset  CoreFinance_10.19.2026.pdf` (normalized: `artifacts/intake/.pipeline/2026-10-30-fixed-assets-mom.txt`) |
| Pre-read and scope | `D365_FO_PMW_Asset Transaction Management.pdf` (DQ-PREREQ-FA-001: no separate prerequisite file) |
| Feature BPM | `artifacts/intake/.pipeline/2026-10-30-fixed-assets-feature-bpm.json` (Annexure I Ref 171) |

## Feature pass

One pass for Annexure ID 171, Asset Transaction Management. Workshop cell is empty, so `sow_refs` is `171`.

18 User Stories. Each has a transcript excerpt, `mom_support: corroborated`, a prerequisite module or objective, and MSD365 `Finance / Acquire to Retire / Fixed Assets`.

| Title | Prerequisite | Transcript | MoM | Confidence |
|-------|--------------|------------|-----|------------|
| Maintain the fixed asset register | MOD-001 | 2:24 | Decisions 1 and 8 | explicit |
| Acquire fixed assets from purchase orders | MOD-002 | 2:24, 30:48, 1:02:05 | Decision 1 | explicit |
| Apply the capitalization threshold | MOD-002, OBJ-003 | 8:16, 37:26 | Decision 2 | explicit |
| Group fixed assets by entity | MOD-001, OBJ-001 | 6:16, 7:10, 21:47, 25:50 | Decision 4 | explicit |
| Set service life on the individual asset | MOD-001 | 22:53 | Section 2 | explicit |
| Limit asset type to tangible and intangible | MOD-001 | 19:13, 19:50 | Section 2 | explicit |
| Separate acquisition and placed-in-service dates | MOD-002, MOD-003 | 1:03:41 | Section 5 | explicit |
| Add capital cost to an existing asset | MOD-003 | 57:48 | Section 5 | explicit |
| Calculate monthly straight-line depreciation | MOD-003, OBJ-001 | 8:56, 37:08, 31:49 | Decisions 3 and 6 | explicit |
| Track the physical location of an asset | MOD-001 | 39:16, 40:36 | Section 4 | explicit |
| Create many assets from Excel | MOD-001 | 47:09, 46:42 | Section 4 | explicit |
| Post one entry to primary and secondary books | MOD-001, OBJ-001 | 1:14:26, 1:19:12, 1:15:20 | Decision 5 | explicit |
| Keep accounting and reporting currency on the books | MOD-001, MOD-002 | 1:16:38 | Section 5 | explicit |
| Default ledger accounts from the posting profile | MOD-002, OBJ-001 | 27:41, 2:13:14 | Section 3 | explicit |
| Scrap an asset and clear its net book value | MOD-003, OBJ-002 | 9:54, 1:56:30 | Section 7 | explicit |
| Review the fixed asset roll-forward | MOD-003 | 2:05:26 | Section 8 | explicit |
| See assets where depreciation is not running | MOD-003 | 1:09:34 | Section 5 | explicit |
| Migrate SAP assets with original dates | MOD-001, MOD-002 | 2:14:48, 2:15:40 | Section 9 | explicit |

## Out of scope / excluded

| Item | Reason |
|------|--------|
| Replacement cost | Stephen sees no financial-reporting need. |
| Intercompany transfer | Not done today. Minutes item 7 says it is not a current requirement. |
| Sale, partial sale, write-up, write-down | Not a current use case. Minutes item 7. |
| Leased assets and office rentals | No leased assets. India building is a rental. Employee car leases are operating leases. |
| Depreciation-run workflow | Minutes item 6. Not required. |
| Invoice OCR for fixed assets | Not out of the box for fixed assets. Volumes are low. Excel upload is the story. |
| Insurance history | Stephen will ask Narayan. No decision. |
| Assets under construction via projects | Later session. Not chosen in this workshop. |
| Location-change history | Current location is in scope. History reporting is not confirmed. |

## Open DQ

- DQ-PREREQ-FA-001. No separate prerequisite file. The pre-read is the scope source.
- DQ-BOOKS-DAY1-001. Day-one secondary books are not confirmed. Issue: Confirm day-one books with BDO.
- DQ-NBV-001. Gross versus net book value on an acquisition adjustment is not settled.
- DQ-CASHFLOW-001. Scrap cash-flow treatment is not confirmed.
- DQ-LOCATION-HIST-001. Location-change history is not confirmed.
- DQ-INSURANCE-001. Insurance capture is not decided.
- DQ-CWIP-001. Capital work in progress is deferred to the project session.
- DQ-THRESHOLD-001. Whether the USD 5,000 threshold is a parameter or a workflow is finalized in design.
- DQ-AREA-FA-001. Workshop Area Path is `Heartstream_agile\Finance` from the project name and the Finance workstream named in the session.
