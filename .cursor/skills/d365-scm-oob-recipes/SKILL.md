---
name: d365-scm-oob-recipes
description: >-
  Out-of-box Dynamics 365 Supply Chain Management UI action recipes distilled from
  Microsoft Learn. Load this skill during /generate-test-cases-from-user-stories
  when an unflagged story's Area Path Node2 is SCM, and on a Dual-write run when
  Application / ISV is Finance or Finance and Operations and Area Path Node2 is
  SCM. Also use it when a batch is writing those recipes from manifest.yaml.
  Learn-only: recipes are not tenant-verified until a browser capture confirms
  them. Do not start a batch from this file; follow
  sources/workbooks/SCM-OOB-KNOWLEDGE-INSTRUCTION.md when the operator starts one.
---

# Dynamics 365 Supply Chain Management out-of-box recipes

A recipe is the full click path for one standard Supply Chain Management action, written
from Microsoft Learn. It fills **navigation only**. It never supplies a business rule, an
expected business outcome, or any HeartStream-specific behavior.

## Who loads this skill, and when

A recipe batch loads `sources/workbooks/SCM-OOB-KNOWLEDGE-INSTRUCTION.md` and writes YAML
under `recipes/`. `/generate-test-cases-from-user-stories` loads this skill in Act on an
unflagged run when Area Path Node2 is SCM. Application / ISV Finance and Operations does not
override that Node2. A `--DualWrite` run uses this library when Application / ISV is Finance
or Finance and Operations and Area Path Node2 is SCM. Dual-write actions still use
`d365-dualwrite-oob-recipes`. CRM Node2 keeps `d365-crm-oob-recipes`. Finance Node2 keeps
`d365-fno-oob-recipes`. When more than one of CRM, Finance, or SCM appears as Node2, do not
pick a recipe library. SCM stories run in the Finance and Operations client: FNO Step 1,
`fno-sitemap-map`, `inputs/design/FNO`, content branch `fno`, and Playwright `--FNO`.

When this skill is loaded, the source order is:

1. The user story, acceptance criteria, SDD, FDD, ADO comments, and clarification answers.
2. The observed tenant sitemap. `fno-sitemap-map` has no Supply Chain Management section yet.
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
{"source_type": "OOB", "source_reference": "OOB-SCM-OFFICE-EXCEL-OPEN-001", "steps": "4-6"}
```

The `Test Cases` sheet carries **no** OOB marker. The id, Learn URL, and Tenant Verified flag
appear only in the companion traceability workbook.

## Scope

The library covers Microsoft Learn Supply Chain Management documentation and the shared
Finance and Operations platform pages an SCM story touches. Area Paths nodes for Accounts
Payable, Accounts Receivable, Credit and Collections, and Tax Management belong to
`d365-fno-oob-recipes`.

This first batch covers the Office integration section only (prefix OFFICE, tier Supporting).
`manifest.yaml` currently lists those OFFICE rows. Later batches append rows without
renumbering. Recipes in this library are Learn-only and are not tenant-verified.

`manifest.yaml` lists every considered page with `include: true|false` and a `skip_reason`.
Coverage is counted by Learn URL. Check it with:

```bash
python scripts/oob_recipes.py validate --dir .cursor/skills/d365-scm-oob-recipes/recipes
```

## Files

| File | Role |
|------|------|
| `recipes/*.yaml` | One file per batch. |
| `manifest.yaml` | Every considered Learn page. |
| `sources/workbooks/SCM-OOB-KNOWLEDGE-INSTRUCTION.md` | Self-contained instructions for writing recipes with any model. |
| `scripts/oob_recipes.py` | Shared validator. Point `--dir` at this skill's `recipes/` folder. |

The skill folder is kept in both `.claude/skills/d365-scm-oob-recipes/` and
`.cursor/skills/d365-scm-oob-recipes/`. Keep the two trees identical after a batch file is written.

## Recipe schema

```yaml
area: scm-office-integration
recipes:
  - id: OOB-SCM-OFFICE-EXCEL-OPEN-001
    title: Open entity data in Excel from a finance and operations page
    entity: Cross-cutting
    app: Supply Chain Management
    preconditions:
      - The finance and operations page is open.
    triggers:
      - '(?i)^\s*open entity data in excel\b'
    required_fields: []
    steps:
      - action: On the page, select Open in Microsoft Office.
        expected: The Open in Microsoft Office menu should be displayed.
        fixed: true
    sources:
      - url: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/mobile-apps/use-excel-add-in
        title: View and update entity data with Excel
        retrieved: 2026-12-21
    confidence: derived
    tenant_verified: false
    notes:
      - Learn does not print the label of each Open in Excel option.
```

The id and URL above only show the shape. Do not copy them.
`sources/workbooks/SCM-OOB-KNOWLEDGE-INSTRUCTION.md` is the procedure.
