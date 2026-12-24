# Audit: CRM security structure (2026-12-24)

## What
Rebuilt the CRM security knowledge base from the five visible sheets of `UST-SP-HS - Security Structure Design - Draft.xlsx` after the operator instruction: use only the visible sheets.

Visible sheets used: `Entities`, `v2 Business Units`, `v2 Personas`, `v2 Security Matrix`, `v2 BU Structure`.

Hidden sheets are recorded and are not a source: `BU and Roles Hierarchy`, `Business Units`, `Personas Identified`, `Security Matrix`, `Security Matrix Original`, `Security Detail`, `v2 Teams`, `v2 Open Points`, `v2 EMEAI Mapping`.

Workbook: `inputs/design/CRM/SEC/UST-SP-HS - Security Structure Design - Draft.xlsx`. SHA-256 `f054f88126b97db56470575b45951001af66f875772eb4c5da6847acf379f6a2`. Status is Draft.

Knowledge base: `docs/intake/security/catalog.json`, `crm.json`, `crm.md`. Schema `1.1`, `visible_sheets_only: true`. After rebuild: 15 personas, 375 privilege rows, 4 conflicts, 13 visible unsettled items.

## Why
The operator can see five worksheets and instructed the factory to use only those visible sheets. Hidden v1 sheets and hidden `v2 Open Points` are no longer used for role lookup, privilege lookup, conflicts, or open points.

## How
- Intake-safety converted the five visible sheets to CSV and scanned them. Result: CLEAN, exit 0.
- `scripts/build_security_structure_kb.py` reads a sheet only when it is visible and named in the visible-sheet list.
- `scripts/security_structure_kb.py` rebuilds when the knowledge base is not marked visible-sheets-only, even if the workbook hash is unchanged.
- Lookup and settled-role logic use the visible persona sheet. A role that is assumed, TBC, or to be defined stays unsettled.
- A matrix cell and a note on the same visible row that disagree stay a blocking source contradiction.
- Command, rule, skill, and gap-analyzer text now say to use only the visible sheets.

## Validation
| Check | Result | Evidence |
|-------|--------|----------|
| Sheet visibility | PASS | 5 visible, 9 hidden |
| Intake safety | PASS | 5 visible sheets, 0 injection, 0 PII, exit 0 |
| Knowledge-base rebuild | PASS | 15 personas, 375 privileges, 4 conflicts, 13 visible unsettled items |
| `python scripts/test_security_structure_kb.py` | PASS | 9 tests |
| `python scripts/test_cursor_tc_requirement_layer.py` | PASS | suite PASS |
| Hidden-sheet exclusion | PASS | personas cite `v2 Personas`; privileges are version `v2`; open points do not cite `v2 Open Points` |

## Workflow status
COMPLETE for this factory knowledge-base update. This was not a public slash command.

A later `/generate-test-cases-from-user-stories` run stays BLOCKED on an access story when a visible matrix cell and the same-row note disagree, until the operator answers or waives that contradiction.

## Manual Effort Summary
This was not a public slash command. No Open DQ register was opened. Human review is required because the workbook is Draft and several visible items remain TBC, assumed, proposed, or in conflict.

## Workflow Metrics Summary
Model and token counts: not reported. This turn was not a public-command metrics run.

## Open Items
- Draft status. TBD, assumed, TBC, and proposed items on the visible sheets are not settled answers.
- Commercial Operations security role is assumed (`Sales Manager – OOB`).
- Order Management role is to be defined. Placement is NA BU (TBC) plus Order Management (TBC) team.
- EMEAI PAM read across EMEAI is TBC.
- EMEAI Sales Leader holder is TBC.
- EMEAI Sales – Read team is TBC.
- Export Contracts Sr Mgr and LATAM coverage are TBC on `v2 BU Structure`.
- Installed Base notes say Inside Sales to confirm.
- Team Chat and External Communication are Proposed, to be confirmed.
- v2 Account Write cells for SAM, DM, PAM, and Inside Sales are None, while the same-row notes say those roles edit Accounts.
- Return Order privilege cells on the v2 matrix are blank or misaligned.
- Corporate Account Manager is not listed on the visible persona sheet.
- CRM Configurator has a settled role on `v2 Personas` and no privilege column on `v2 Security Matrix`.

## Next command
`/generate-test-cases-from-user-stories` on a CRM Feature workbook. The run loads the security-structure skill and cites `SEC` from the visible sheets when the story names a role.
