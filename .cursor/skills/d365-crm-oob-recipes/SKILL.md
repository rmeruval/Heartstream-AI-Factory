---
name: d365-crm-oob-recipes
description: >-
  Out-of-box Dynamics 365 Sales (Sales Hub) and Customer Service UI action recipes
  distilled from Microsoft Learn. Load this skill during
  /generate-test-cases-from-user-stories, after the requirement layer and before case
  authoring, whenever a story step names a standard Dynamics 365 action (for example
  "create a call on the opportunity timeline", "close as won", "qualify the lead").
  Expands that action into one Test Step row per UI interaction so a tester with no
  Dynamics knowledge can run the case. Learn-only: recipes are not tenant-verified
  until a browser capture confirms them.
---

# Dynamics 365 CRM out-of-box recipes

A recipe is the full click path for one standard Dynamics 365 action, written from
Microsoft Learn. It fills **navigation only**. It never supplies a business rule, an
expected business outcome, or any HeartStream-specific behavior.

## Who loads this skill, and when

`/generate-test-cases-from-user-stories` loads it in Act, step 4 (`msd-test-case-extractor`),
after `cursor_tc_requirement_layer.py prepare` and before `step_action` is written. On an
unflagged run, Area Path Node2 `CRM` selects this library. Application / ISV does not override
that Node2. If Area Path has none of CRM, Finance, or SCM, Application / ISV CRM tokens still
select this library. A `--DualWrite` run uses this library when Application / ISV is CRM,
Sales, Sales Hub, or Customer Service Hub. The command file lists it under **Use Skills**, and
rules 07, 09, and 22 name it. `msd-test-case-user-story-author` marks the actions that need a
recipe, and `msd-test-case-extractor` writes the steps.
`scripts/validate-msd-test-case-xlsx.py` fails a case whose Step Action still holds the sentence
a recipe replaces.

## Source order (precedence)

1. The user story, acceptance criteria, SDD, FDD, ADO comments, and clarification answers.
2. `crm-sitemap-map` (observed in the HeartStream tenant on 2026-10-27).
3. This skill (Microsoft Learn, not tenant-verified unless a recipe says `tenant_verified: true`).

When a lower source disagrees with a higher one, the higher one wins and the author records the
difference in the traceability workbook. Do not pick a side silently.

## When to use a recipe

The step author finds an action in the story. If a recipe's `triggers` match the action, the
author **replaces the collapsed sentence with the recipe's steps**.

- One integer `Test Step` row per UI interaction. Click, select, open, and read each stay their
  own row. There is no step-count floor.
- Inputs entered on the same form or dialog are **one** row, one sentence, naming the fields
  (`Enter Subject, Description, and Duration using Test Data.`).
- A different form, pop-up, pane, or page is a new row.
- Each row stays one sentence. Navigation and entry are not mixed in one row
  (`scripts/msd_test_case_xlsx_layout.py` enforces this).
- Do not copy a tester value into a step. Name the Test Data field.
- Step Expected states what a new user sees after the action (the pop-up that opens, the form
  that appears). It never states a business outcome the story does not state.
- Step 1 of every case stays `From the left navigation menu, select {sitemap item}.` Recipes
  start after the record is open. The precondition says what must already be on screen.

## Fields on a recipe form

`{fields}` is filled from the fields the story states. Learn rarely states required fields for a
form, so most recipes have `required_fields: []`. When the story names none, write
`Enter the required fields using Test Data.` and open a non-blocking `oob_fields_unconfirmed`
question asking the operator which fields the form needs. Do not choose fields from memory of
the product.

## When there is no recipe

Do not improvise. `scripts/preauthor_click_path.py` opens a blocking
`oob_recipe_missing` question naming the action before case JSON. After an
answer, write the confirmed click path or the named sitemap page. After a
waive, that case may stay a blocked shell. The operator decides whether it is
standard behavior (add a recipe) or HeartStream-specific (clarify).

## Citation

On the case JSON add a traceability row per recipe used:

```json
{"source_type": "OOB", "source_reference": "OOB-TIMELINE-CALL-001", "steps": "4-9"}
```

The `Test Cases` sheet carries **no** OOB marker. The id, Learn URL, and Tenant Verified flag
appear only in `<date>-cursor-requirement-traceability.xlsx`.
`cursor_tc_requirement_layer.py validate-traceability` fails a case that uses a recipe's steps
without that row.

## Scope

The library covers the user-facing pages of Dynamics 365 Sales, Customer Service, and Customer
Insights - Journeys on Microsoft Learn that the workshop's CRM area paths need
(`sources/workbooks/Area Paths.xlsx`). Sales and Customer Service use Lead to Opportunity,
Opportunity to Order, Quote to Cash, Order to Cash, Service to Resolution, and Record to Report.
Customer Insights uses Lead to Opportunity, Service to Resolution, and Record to Report, and only
the Use real-time journeys modules the business-user learning path and the lead-generation module
teach. `manifest.yaml` lists every Learn page with `include: true|false`, the entity, and a
`skip_reason` for pages left out. Admin, implement, developer, and Copilot pages are out of scope.
To change the scope, edit `IN_SCOPE_ENTITIES` or the Journeys `modules` list in
`scripts/build_oob_manifest.py` and rerun it.

Coverage is counted by Learn URL: a manifest row is covered when a recipe cites its page, or a
batch recorded it under `skipped:` with a reason. Check it with:

```bash
python -I scripts/build_oob_manifest.py --report --list-open
python -I scripts/oob_recipes.py validate
```

## Files

| File | Role |
|------|------|
| `recipes/*.yaml` | One file per batch or area. The machine-readable source. |
| `manifest.yaml` | Every in-scope and out-of-scope Learn page, built from Learn's table of contents. |
| `instruction.md` | Self-contained instructions for writing recipes with any model. |
| `scripts/oob_recipes.py` | Loader, trigger matcher, expansion check, recipe validator. |
| `scripts/build_oob_manifest.py` | Builds the manifest and reports coverage. |

The whole skill folder (`SKILL.md`, `recipes/`, `manifest.yaml`, `instruction.md`) exists in both
the `skills/d365-crm-oob-recipes/` folder of both tool trees (`.claude` and `.cursor`), so either tool works alone.
`scripts/oob_recipes.py` and the rulebook read whichever tree exists. The two copies must stay identical:
change both, or change one and run `python scripts/tool_asset_parity.py sync-oob`. `python scripts/tool_asset_parity.py check`
fails on any difference.

## Recipe schema

```yaml
area: timeline-activities
recipes:
  - id: OOB-TIMELINE-CALL-001          # stable, never reused, unique across the folder
    title: Create a phone call on the opportunity timeline
    entity: opportunity
    app: Sales Hub
    preconditions:                       # what must already be on screen
      - The opportunity record is open on its main form.
    triggers:                            # anchored regexes over the story's collapsed sentence
      - '(?i)^\s*create (a|an) (opportunity )?(phone )?call\b'
    required_fields: []                  # Learn-stated required fields; [] when Learn is silent
    steps:
      - action: Select the + (Create a timeline record) icon at the top of the Timeline.
        expected: A menu listing the types of timeline record should be displayed.
        fixed: true                       # no placeholder; used to detect an expanded recipe
      - action: Enter {fields} using Test Data.
        expected: The entered values should be accepted.
        fixed: false
        fields_from: story                # or required_fields
    sources:
      - url: https://learn.microsoft.com/...   # the manifest page URL first
        title: ...
        retrieved: 2026-12-03
    confidence: derived                   # explicit | derived
    tenant_verified: false
    notes:                                # label differences, release-wave caveats
      - Learn calls the item "Phone Call"; the story says "call".
```

Rules for recipe authors (the validator enforces most of these):

- Every `action` is one sentence a person with no Dynamics knowledge can perform.
- An `action` with Enter or Type contains none of open, navigate, search, select, save, click.
- Triggers start with `^`, never match an ordinary step ("Select Save.", "Select New.",
  "Click OK."), and never match a step of any recipe.
- Use the control label Learn prints. If Learn does not print one, do not write one. Add a `notes`
  entry and mark the recipe `confidence: derived`.
- Never write a business rule, default value, or tenant-specific behavior.
- `tenant_verified` flips to `true` only after a browser capture confirms the labels.
- To write recipes with another model, give it `instruction.md`.
