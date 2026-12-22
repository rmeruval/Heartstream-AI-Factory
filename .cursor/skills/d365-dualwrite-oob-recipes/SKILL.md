---
name: d365-dualwrite-oob-recipes
description: >-
  Out-of-box Dual-write UI action recipes (Finance and Operations Dual-write workspace and
  its Dataverse and Dynamics 365 Sales touchpoints) distilled from Microsoft Learn. Load
  during /generate-test-cases-from-user-stories when --DualWrite is supplied. Learn-only:
  recipes are not tenant-verified until a browser capture confirms them. recipes/ holds the
  Dual-write recipe files. Do not start a batch from this file; follow
  DUAL-WRITE-OOB-INSTRUCTION.md.
---

# Dynamics 365 Dual-write out-of-box recipes

A recipe is the click path for one standard Dual-write action, written from Microsoft Learn.
It fills **navigation only**. It never supplies a business rule, a mapping the story does not
name, an expected business outcome (including "the data synced"), or any HeartStream behavior.

## Who loads this skill, and when

`/generate-test-cases-from-user-stories` loads this skill when the operator supplies
`--DualWrite` or `--dualwrite`. The flag identifies the run. Do not infer Dual-write from
story text or an extra column. Without that flag, Area Path Node2 selects CRM, Finance, or
SCM recipes. `recipes/` holds the Dual-write recipe files. A recipe batch follows
`DUAL-WRITE-OOB-INSTRUCTION.md` and writes YAML under `recipes/`.

A `--DualWrite` run uses the Dual-write library plus the app library for that case part.
Application / ISV chooses the app library. Area Path does not choose Dual-write.

- Source-app create, update, or delete: CRM recipes when Application / ISV is CRM, Sales, Sales Hub, or Customer Service Hub. Finance or Finance and Operations uses FNO recipes, except Area Path Node2 SCM uses SCM recipes for that F&O-side action. Use that app's sitemap (`crm-sitemap-map` or `fno-sitemap-map`).
- Dual-write action (open map, run, pause, initial sync, read an error): this skill.
- Target-app read: the other app's recipes, with the same SCM rule on the F&O side.

Source order when loaded:

1. User story, acceptance criteria, SDD, FDD, ADO comments, clarification answers.
2. `crm-sitemap-map` and `fno-sitemap-map` (observed in the HeartStream tenant).
3. This skill (Learn, not tenant-verified unless a recipe says `tenant_verified: true`).

A higher source wins. Record the difference. Do not pick a side silently.

## Using a recipe in a case

A Dual-write case has a source-app action, a Dual-write action, and a read in the target app.
This skill supplies only the Dual-write action. The source and target actions come from
`d365-crm-oob-recipes`, `d365-fno-oob-recipes`, or `d365-scm-oob-recipes`. Every business expected result is the story's.

- One integer `Test Step` row per UI interaction.
- Inputs on one form or dialog are one row: `Enter {fields} using Test Data.`
- A different form, dialog, or page is a new row.
- Never copy a tester value into a step. Name the Test Data field.
- Direction (which app is the source), table, and map come from the story or the SDD/FDD. If
  they are silent, open a blocking `uncited_term` question and write a blocked shell.

## When there is no recipe

`scripts/preauthor_click_path.py` opens a blocking `oob_recipe_missing` question
before case JSON. After an answer, write the confirmed click path or the named
sitemap page. After a waive, that case may stay a blocked shell. Unstated fields
on a recipe form: non-blocking `oob_fields_unconfirmed`. Write `Enter the required fields using Test Data.`

## Citation

```json
{"source_type": "OOB", "source_reference": "OOB-DW-MAP-RUN-001", "steps": "6-8"}
```

The `Test Cases` sheet carries no OOB marker. The id, Learn URL, and Tenant Verified flag appear
only in the companion traceability workbook.

## Scope

`manifest.yaml` lists 77 Learn pages: the Dual-write section of Development and administration
for finance and operations apps, plus the Dual-write pages under `fin-ops-core/fin-ops/data-entities`.
39 are `include: true` (set up, manage, use, troubleshoot tasks). 38 are `include: false` with a
`skip_reason` (concept, mapping reference, FAQ, error codes, developer, migration or upgrade).
Coverage is counted by Learn URL.

## Files

| File | Role |
| --- | --- |
| `manifest.yaml` | Every considered Learn page, `include` and `skip_reason`. |
| `recipes/*.yaml` | One file per batch: `recipes/dw-<batch>-<slug>.yaml`. |
| `SKILL.md` | This file. |
| `DUAL-WRITE-OOB-INSTRUCTION.md` | Self-contained procedure for any model. |
| `scripts/oob_recipes.py` | Shared validator. `--dir` this skill's `recipes/` folder. |
