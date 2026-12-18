---
name: Wire FNO recipes
overview: Wire Finance and Operations recipes into /generate-test-cases-from-user-stories so an FNO story expands standard actions with the FNO recipe steps, while CRM stories keep the CRM recipes. Update the command, agents, subagents, rules, validator, and both tool trees.
todos:
  - id: loader-validator
    content: Load CRM or FNO recipes by cited application, resolve OOB ids from both libraries, and exempt a matched recipe input row from the one-field check
    status: pending
  - id: rulebook-command
    content: Update the MSD rulebook, both command files, and the FNO skill so FNO stories load the FNO recipes
    status: pending
  - id: agents-rules
    content: Update test-agent, extractor, user-story author, the MSD skill, rules 07/09/22, and the step denylist in both tool trees
    status: pending
  - id: tests
    content: Extend test_oob_recipes.py and run the recipe, parity, and FNO validator checks
    status: pending
isProject: true
---

# Wire FNO recipes into test-case generation

## Goal

When a user story or feature cites Finance and Operations, `/generate-test-cases-from-user-stories` uses `.cursor/skills/d365-fno-oob-recipes/` for the click path and step granularity. CRM stories keep `.cursor/skills/d365-crm-oob-recipes/`. A recipe still fills navigation only. The story decides the business result.

Dual-write recipes stay out of this change.

## How the library is chosen

Use the application tokens already in [`.cursor/config.yaml`](.cursor/config.yaml):

- CRM: `CRM`, `Sales`, `Sales Hub`, `Customer Service Hub`
- FNO: `Finance and Operations`

The design-document resolver already maps a story to one of those applications. The planner and extractor use that same citation.

- FNO story: load `d365-fno-oob-recipes` and `fno-sitemap-map`. Match only FNO recipe triggers.
- CRM story: keep the current CRM skill and `crm-sitemap-map`.
- Both applications, or none: do not pick a library. Keep the existing `missing_application` stop.

## Step granularity

A matched recipe replaces the story's one sentence with that recipe's steps.

FNO, from [`.cursor/skills/d365-fno-oob-recipes/SKILL.md`](.cursor/skills/d365-fno-oob-recipes/SKILL.md):

- One `Test Step` row per click, selection, open, or read.
- Inputs on the same form are one row, naming the fields.
- A different form, dialog, or page is a new row.
- The case's own first step opens the module page with `Modules` and the menu item from `fno-sitemap-map`. The recipe starts after that page is open.
- When the story names no fields, write `Enter the required fields using Test Data.` and open non-blocking `oob_fields_unconfirmed`.

CRM keeps its current recipe granularity and its step 1: `From the left navigation menu, select {sitemap item}.`

The layout check in [`scripts/msd_test_case_xlsx_layout.py`](scripts/msd_test_case_xlsx_layout.py) currently fails any Enter step that names more than one field. An FNO recipe row such as `Enter Account, Debit, and Credit using Test Data.` would fail that check. Exempt a step that is the expansion of a matched recipe's input row. Keep the one-field rule for every other step.

## Loader and validator

[`scripts/oob_recipes.py`](scripts/oob_recipes.py) defaults to the CRM folder, and `recipe_dir` returns only the first existing path in a list. Adding the FNO folders to the rulebook list would not load them.

- Load CRM recipes for a CRM case and FNO recipes for an FNO case.
- Resolve an `OOB` traceability id from either library. Ids are already unique across both.
- Add both FNO recipe folders to `generation.steps.oob_recipes.dirs` in [`docs/intake/msd-test-case-rulebook.yaml`](docs/intake/msd-test-case-rulebook.yaml), and make the expansion check use the library for that case's application.
- [`scripts/cursor_tc_requirement_layer.py`](scripts/cursor_tc_requirement_layer.py) currently calls `load_recipes()` with no path, so an FNO `OOB` id would look unknown. Point that lookup at both libraries.

## Files to update

Keep `.cursor` and `.claude` copies in sync.

- Commands: [`.cursor/commands/generate-test-cases-from-user-stories.md`](.cursor/commands/generate-test-cases-from-user-stories.md) and the Claude command. Add the FNO skill to Use Skills, and say FNO stories load it.
- Agents: [`.cursor/agents/test-agent.md`](.cursor/agents/test-agent.md) and the Claude test-agent.
- Subagents: [`.cursor/subagents/msd-test-case-extractor.md`](.cursor/subagents/msd-test-case-extractor.md), [`.cursor/subagents/msd-test-case-user-story-author.md`](.cursor/subagents/msd-test-case-user-story-author.md), and the Claude agent copies.
- Skills: [`.cursor/skills/msd-test-cases-from-user-stories/SKILL.md`](.cursor/skills/msd-test-cases-from-user-stories/SKILL.md). Update [`.cursor/skills/d365-fno-oob-recipes/SKILL.md`](.cursor/skills/d365-fno-oob-recipes/SKILL.md) so it says the test-case command loads it for an FNO story.
- Rules: 07, 09, and 22 in both trees.
- [`.cursor/templates/generic-step-denylist.md`](.cursor/templates/generic-step-denylist.md) and the Claude copy, so the collapsed-sentence rule names both recipe folders.
- [`scripts/test_oob_recipes.py`](scripts/test_oob_recipes.py): the generator files must name the FNO skill as well as the CRM skill. Add a check that an FNO trigger matches only the FNO library, and that a recipe input row with several fields passes validation.

## Verification

- `python scripts/test_oob_recipes.py`
- `python scripts/tool_asset_parity.py check`
- `python scripts/oob_recipes.py validate --dir .cursor/skills/d365-fno-oob-recipes/recipes`

Do not generate a test-case workbook as part of this wiring.