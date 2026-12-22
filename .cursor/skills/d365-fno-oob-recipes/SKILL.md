---
name: d365-fno-oob-recipes
description: >-
  Out-of-box Dynamics 365 Finance and Operations UI action recipes distilled from
  Microsoft Learn for the eight FNO.xlsx modules. Load this skill during
  /generate-test-cases-from-user-stories when an unflagged story's Area Path
  Node2 is Finance, or when a Dual-write case part is Finance and Operations
  and Area Path Node2 is not SCM. Also use it when a batch is writing those
  recipes from manifest.yaml. Learn-only: recipes are not tenant-verified until
  a browser capture confirms them. Do not start a batch from this file; follow
  instruction.md when the operator starts one.
---

# Dynamics 365 Finance and Operations out-of-box recipes

A recipe is the full click path for one standard Finance and Operations action, written
from Microsoft Learn. It fills **navigation only**. It never supplies a business rule, an
expected business outcome, or any HeartStream-specific behavior.

## Who loads this skill, and when

A recipe batch loads `instruction.md` and writes YAML under `recipes/`.
`/generate-test-cases-from-user-stories` loads this skill in Act on an unflagged
run when Area Path Node2 is Finance. Application / ISV Finance and Operations
does not override that Node2. If Area Path has none of CRM, Finance, or SCM,
Application / ISV Finance and Operations still selects this library. A
`--DualWrite` run uses this library when Application / ISV is Finance or
Finance and Operations and Area Path Node2 is not SCM. Area Path Node2 SCM
uses `d365-scm-oob-recipes` for that F&O-side action. CRM Node2 keeps
`d365-crm-oob-recipes`. When more than one of CRM, Finance, or SCM appears as
Node2, or the Application / ISV fallback cites both applications or none, do
not pick a recipe library. Finance and SCM stories both run in the Finance and
Operations client.

When it is loaded, the source order is:

1. The user story, acceptance criteria, SDD, FDD, ADO comments, and clarification answers.
2. `fno-sitemap-map` (observed in the HeartStream tenant).
3. This skill (Microsoft Learn, not tenant-verified unless a recipe says `tenant_verified: true`).

When a lower source disagrees with a higher one, the higher one wins and the author records the
difference. Do not pick a side silently.

## When to use a recipe

The step author finds an action in the story. If a recipe's `triggers` match the action, the
author **replaces the collapsed sentence with the recipe's steps**.

- One integer `Test Step` row per UI interaction. Click, select, open, and read each stay their
  own row.
- Inputs entered on the same form or dialog are **one** row, one sentence, naming the fields
  (`Enter Account, Debit, and Credit using Test Data.`).
- A different form, dialog, or page is a new row.
- Each row stays one sentence. Navigation and entry are not mixed in one row.
- Do not copy a tester value into a step. Name the Test Data field.
- Step Expected states what a new user sees after the action. It never states a business
  outcome the story does not state.
- The test case's own first step opens the module page (`Modules`, then the menu item).
  Recipes start after that page is open. The precondition says what must already be on screen.

## Fields on a recipe form

`{fields}` is filled from the fields the story states. Learn rarely states required fields for a
form, so most recipes have `required_fields: []`. When the story names none, write
`Enter the required fields using Test Data.` and open a non-blocking `oob_fields_unconfirmed`
question. Do not choose fields from memory of the product.

## When there is no recipe

Do not improvise. `scripts/preauthor_click_path.py` opens a blocking
`oob_recipe_missing` question naming the action before case JSON. After an
answer, write the confirmed click path or the named sitemap page. After a
waive, that case may stay a blocked shell.

## Citation

On the case JSON add a traceability row per recipe used:

```json
{"source_type": "OOB", "source_reference": "OOB-GL-JOURNAL-POST-001", "steps": "4-9"}
```

The `Test Cases` sheet carries **no** OOB marker. The id, Learn URL, and Tenant Verified flag
appear only in the companion traceability workbook.

## Scope

The library covers the Microsoft Learn pages for the eight modules in `FNO.xlsx` that
`sources/workbooks/Area Paths.xlsx` (Details, Day2 > Finance) keeps in the workshop:

| FNO.xlsx sheet | Area Paths node |
| --- | --- |
| General Ledger | Hire to Retire > General Ledger; Record to Report > General Ledger |
| Accounts Payable | Procure to Pay > Accounts Payable |
| Accounts Receivable | Order to Cash > Accounts Receivable |
| Credit and Collections | Order to Cash > Credit and Collections |
| Cash and Bank Management | Record to Report > Cash and Bank Management |
| Fixed Assets | Acquire to Retire > Fixed Assets |
| Project Mgmt and Accounting | Record to Report > Project Management and Accounting |
| Budgeting | No Area Paths node. The sheet is in scope because `FNO.xlsx` lists it. |

Learn pages that those sheets use, and that sit outside the Finance module table of contents,
are included only where Area Paths also names the process:

- Sales tax (`Globalization Studio > Tax > Sales tax`): Tax Management, and Payment, Tax and Regulatory Compliance. Country packs are out.
- Create legal entities: the one Organization administration page for General Ledger TC001 in `FNO.xlsx`.
- Purchase orders: Procure to Pay > Procurement and Sourcing, limited to purchase-order tasks.
- Sales orders: Order to Cash > Sales and Order Management, limited to the Sales orders branch.

Cost accounting, consolidation, subscription billing, public sector, intercompany accounting,
Project Operations Core, mobile, Copilot, and developer guides are out of scope.
`manifest.yaml` lists every considered page with `include: true|false` and a `skip_reason`.
To change the scope, edit `SOURCES` or `SKIP_RULES` in `scripts/build_fno_oob_manifest.py` and rerun it.
Do not pass `--force` after a recipe batch has started. That renumbers ids.

Coverage is counted by Learn URL. Check it with:

```bash
python scripts/build_fno_oob_manifest.py --report --list-open
python scripts/oob_recipes.py validate --dir .cursor/skills/d365-fno-oob-recipes/recipes
```

## Files

| File | Role |
|------|------|
| `recipes/*.yaml` | One file per batch. Empty until a batch starts. |
| `manifest.yaml` | Every considered Learn page. Built from Learn's table of contents. |
| `instruction.md` | Self-contained instructions for writing recipes with any model. |
| `scripts/build_fno_oob_manifest.py` | Builds the manifest and reports coverage. |
| `scripts/oob_recipes.py` | Shared validator. Point `--dir` at this skill's `recipes/` folder. |

The skill folder is kept in both `.claude/skills/d365-fno-oob-recipes/` and
`.cursor/skills/d365-fno-oob-recipes/`. After a batch file is written:

```bash
python scripts/tool_asset_parity.py sync-fno-oob
```

## Recipe schema

```yaml
area: general-ledger-journals
recipes:
  - id: OOB-GL-JOURNAL-POST-001
    title: Post a general journal
    entity: journal
    app: Finance and Operations
    preconditions:
      - The general journal is open and its lines are entered.
    triggers:
      - '(?i)^\s*post (the |a )?general journal\b'
    required_fields: []
    steps:
      - action: On the general journal, select Post.
        expected: The post dialog should be displayed.
        fixed: true
      - action: Enter {fields} using Test Data.
        expected: The entered values should be accepted.
        fixed: false
        fields_from: story
    sources:
      - url: https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/example
        title: Example page title
        retrieved: 2026-12-11
    confidence: derived
    tenant_verified: false
    notes:
      - Learn does not print the label of the confirm button.
```

The id and URL above only show the shape. Do not copy them. `instruction.md` is the procedure.
