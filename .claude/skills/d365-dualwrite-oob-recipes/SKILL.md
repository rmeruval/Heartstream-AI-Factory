---
name: d365-dualwrite-oob-recipes
description: >-
  Out-of-box Dual-write UI action recipes (Finance and Operations Dual-write workspace and
  its Dataverse and Dynamics 365 Sales touchpoints) distilled from Microsoft Learn. Load
  during /generate-test-cases-from-user-stories when a story names a Dual-write action, or
  when a batch is writing recipes from manifest.yaml. Learn-only: recipes are not
  tenant-verified until a browser capture confirms them. The recipe folder starts empty. Do
  not start a batch from this file; follow DUAL-WRITE-OOB-INSTRUCTION.md at the repository root.
---

# Dynamics 365 Dual-write out-of-box recipes

A recipe is the click path for one standard Dual-write action, written from Microsoft Learn.
It fills **navigation only**. It never supplies a business rule, a mapping the story does not
name, an expected business outcome (including "the data synced"), or any HeartStream behavior.

## Who loads this skill, and when

A recipe batch follows `DUAL-WRITE-OOB-INSTRUCTION.md` and writes YAML under `recipes/`.
`/generate-test-cases-from-user-stories` does not load this skill while `recipes/` has no
recipe files, and it is not wired in until the operator asks for that.

Source order when loaded:

1. User story, acceptance criteria, SDD, FDD, ADO comments, clarification answers.
2. `crm-sitemap-map` and `fno-sitemap-map` (observed in the HeartStream tenant).
3. This skill (Learn, not tenant-verified unless a recipe says `tenant_verified: true`).

A higher source wins. Record the difference. Do not pick a side silently.

## Using a recipe in a case

A Dual-write case has a source-app action, a Dual-write action, and a read in the target app.
This skill supplies only the Dual-write action. The source and target actions come from
`d365-crm-oob-recipes` or `d365-fno-oob-recipes`. Every business expected result is the story's.

- One integer `Test Step` row per UI interaction.
- Inputs on one form or dialog are one row: `Enter {fields} using Test Data.`
- A different form, dialog, or page is a new row.
- Never copy a tester value into a step. Name the Test Data field.
- Direction (which app is the source), table, and map come from the story or the SDD/FDD. If
  they are silent, open a blocking `uncited_term` question and write a blocked shell.

## When there is no recipe

Keep the story's sentence, set Description to `Execution Status: Blocked - Pending Clarification`,
and open a non-blocking `oob_recipe_missing` question. Unstated fields on a recipe form:
non-blocking `oob_fields_unconfirmed`.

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
| `DUAL-WRITE-OOB-INSTRUCTION.md` (repo root) | Self-contained procedure for any model. |
| `scripts/oob_recipes.py` | Shared validator. `--dir` this skill's `recipes/` folder. |
