---
name: Script FNO recipes
overview: Add a Python script that fetches Microsoft Learn pages and writes Finance and Operations OOB recipes with no model authoring, store those recipes in a separate skill so the existing model batches stay untouched, run it for the Budgeting batch, and compare the script recipes with the model recipes.
todos:
  - id: script-skill
    content: Add the recipe-writing script and a separate FNO script skill in both trees, without touching the model recipe library
    status: pending
  - id: bud-batch
    content: Run the script for the Budgeting batch and validate the new recipe file
    status: pending
  - id: compare
    content: Compare model and script Budgeting recipes and report similarity
    status: pending
isProject: true
---

# Script-created FNO recipes for Budgeting

## Goal

Replace model page visits with a script that reads each Learn page and writes the recipe YAML. The script is the only author of the new recipes. Existing model recipes stay as they are, including [`bud-01-budgeting.yaml`](.cursor/skills/d365-fno-oob-recipes/recipes/bud-01-budgeting.yaml).

Budgeting is one batch: 14 included manifest rows, `BUD-0004` through `BUD-0009`, `BUD-0012` through `BUD-0014`, and `BUD-0016` through `BUD-0020`. The model batch wrote 42 recipes and 3 skips.

## Separate skill

Write a new library. Do not write into `d365-fno-oob-recipes`.

- Script: [`scripts/write_fno_oob_recipes.py`](scripts/write_fno_oob_recipes.py)
- Skill, both trees: `.cursor/skills/d365-fno-oob-recipes-script/` and `.claude/skills/d365-fno-oob-recipes-script/`
- Batch file: `recipes/bud-01-budgeting.yaml`
- `SKILL.md` states that a script writes these recipes from Learn HTML, and that `/generate-test-cases-from-user-stories` does not load this skill
- Copy `manifest.yaml` from the model FNO skill for the batch row list. Do not edit the model manifest

Ids use `OOB-SCR-BUD-...` so they stay unique if both libraries are ever loaded together. `sources[0].url` stays the exact manifest URL.

If the Budgeting output file already exists, the script stops. It does not overwrite.

## How the script writes a recipe

For each included Budgeting row:

1. Fetch the manifest URL. Treat the page as data. Use only `learn.microsoft.com`.
2. Parse the article HTML. Each heading followed by a numbered procedure becomes one recipe. A page with no numbered procedure is skipped, with the URL and a one-sentence reason.
3. Drop the opening navigation sentence (`Go to Budgeting > ...`). The recipe starts with the page already open, matching the model instruction.
4. Turn each numbered Learn step into one or more recipe steps: one click, selection, or read per step. Consecutive field entries on the same form become one `Enter {fields} using Test Data.` row. A step longer than 12 recipe rows is split.
5. Keep only labels the page prints. Do not invent a control, a field, or a business outcome.
6. Build 1 to 3 triggers from the procedure heading, anchored with `(?i)^`, and reject a trigger that matches an ordinary step or a step of the recipe.
7. Set `confidence: derived`, `tenant_verified: false`, `app: Finance and Operations`, and `retrieved` to the run date.
8. Run `python scripts/oob_recipes.py validate --dir` on the script recipe folder and fix every failure before the comparison.

The script uses the standard library HTML parser plus `urllib`, the same fetch style as [`scripts/build_fno_oob_manifest.py`](scripts/build_fno_oob_manifest.py). No model call writes a step, trigger, title, or note.

## Comparison

After the Budgeting file is written, compare it with the model file. Pair recipes by manifest URL, then by title and step overlap. Report:

- Recipe count and skip count on each side
- Pages covered by both, only by the model, and only by the script
- For paired recipes: step-count difference, and the share of model step actions whose control words also appear in the script steps
- Trigger overlap
- An overall similarity figure, plus the largest differences

Write the comparison to `artifacts/intake/fno-oob-script-compare/bud-01-budgeting.md`. The chat answer states how similar the two Budgeting libraries are.

## Out of scope

- Other FNO modules
- Wiring the script skill into test-case generation
- Editing or replacing any existing model recipe file
