---
name: Wire DualWrite recipes
overview: Wire `--DualWrite` into `/generate-test-cases-from-user-stories` so a flagged run treats the workbook as Dual-write stories, authors cases with the Dual-write skill plus CRM and FNO recipes, uses the FNO SDD the same way as the CRM SDD, and publishes to the `dualwrite` test-suite branch.
todos:
  - id: flag-and-branch
    content: "Add --DualWrite resolver, content_repo DualWrite: dualwrite, and publish_sprint_content DualWrite support"
    status: pending
  - id: loader-validator
    content: Load Dual-write recipes, include OOB-DW ids in traceability, and enforce expansion on Dual-write runs
    status: pending
  - id: fno-sdd
    content: Place HeartStream_D365_F&O_SDD.docx in inputs/design/FNO/SDD so FNO and Dual-write runs attach it like the CRM SDD
    status: pending
  - id: design-both
    content: On --DualWrite, attach both CRM and FNO SDDs; missing FNO FDD stays non-blocking
    status: pending
  - id: contracts
    content: Update command, agents, skills, rules 07/09/22, rulebook, denylist, and Dual-write SKILL.md in both tool trees
    status: pending
  - id: tests
    content: Extend recipe, publish, design-document, and resolver tests; run parity and Dual-write recipe validation
    status: pending
isProject: true
---

# Wire Dual-write into test-case generation

## Goal

When `/generate-test-cases-from-user-stories` is invoked with `--DualWrite`, the run treats the supplied workbook as Dual-write stories and authors cases with [`.cursor/skills/d365-dualwrite-oob-recipes/SKILL.md`](.cursor/skills/d365-dualwrite-oob-recipes/SKILL.md). Without that flag, CRM and FNO behavior stays as it is today. The command still does not infer Dual-write from story text or an extra column.

`--DualWrite` is the operator flag. Accept `--DualWrite` and `--dualwrite`. Do not add Dual-write as a Playwright application.

## How a flagged run authors a case

Follow Job B in [`sources/workbooks/DUAL-WRITE-OOB-INSTRUCTION.md`](sources/workbooks/DUAL-WRITE-OOB-INSTRUCTION.md):

- Source-app create/update/delete: CRM or FNO recipes, chosen by the story's stated source app, plus that app's sitemap.
- Dual-write action (open map, run, pause, initial sync, read an error): Dual-write recipes.
- Target-app read: the other app's recipes.
- Business expected results stay the story's. Recipes stay navigation only.
- Unstated direction, source app, or table: blocking `uncited_term` and a blocked shell.
- No matching Dual-write recipe: keep the story sentence, `Blocked - Pending Clarification`, non-blocking `oob_recipe_missing`.
- Unstated recipe-form fields: `Enter the required fields using Test Data.` and non-blocking `oob_fields_unconfirmed`.

The current rule "when the story cites both applications, or none, do not pick a recipe library" stays for unflagged runs. A `--DualWrite` run is the exception: both apps are expected, and the author uses all three libraries by case part.

## Operator flag and test-suite branch

Add a small resolver, modeled on [`scripts/resolve_playwright_application.py`](scripts/resolve_playwright_application.py):

- `python scripts/resolve_test_case_mode.py --DualWrite` prints JSON `{ "mode": "DualWrite", "application": "DualWrite", "branch": "dualwrite" }` and exits 0.
- No flag: `{ "mode": "cited" }` and the existing CRM/FNO citation path.
- Unknown extra flags exit 2.

On a Dual-write run, pull and push use the branch you named:

- [`.cursor/config.yaml`](.cursor/config.yaml) and [`.claude/config.yaml`](.claude/config.yaml): `content_repo.branches.DualWrite: dualwrite`
- [`scripts/publish_sprint_content.py`](scripts/publish_sprint_content.py): accept `--application DualWrite`. Keep `main` refused. CRM and FNO stay unchanged.
- Command pull: `python scripts/publish_sprint_content.py pull --application DualWrite`
- Push question names branch `dualwrite`. Silence is still not yes.

Unflagged runs still ask CRM vs FNO when the stories cite both or neither.

## FNO solution design

The FNO SDD is [`HeartStream_D365_F&O_SDD.docx`](HeartStream_D365_F&O_SDD.docx) at the repo root. Use it the same way the command already uses [`inputs/design/CRM/SDD/HeartStream_D365_CRM_SDD.docx`](inputs/design/CRM/SDD/HeartStream_D365_CRM_SDD.docx).

- Move it to `inputs/design/FNO/SDD/HeartStream_D365_F&O_SDD.docx`. Keep that filename. The resolver already takes the one `.docx` in an application SDD folder.
- Remove the root copy so the folder file is the only source. Do not leave two FNO SDD files.
- Keep `inputs/design/FNO/FDD/` empty until FNO functional designs are supplied. A missing FDD stays a non-blocking gap.
- Do not rewrite the Word file. [`scripts/cursor_tc_requirement_layer.py`](scripts/cursor_tc_requirement_layer.py) already extracts `.docx` text. Intake-safety scans the path in `scan_paths`, same as the CRM SDD.
- After the move, an unflagged story that cites Finance and Operations attaches this SDD. That clears the empty-FNO-SDD gap for FNO runs.

## Design documents

You chose: on `--DualWrite`, read both CRM and FNO design files when they exist. A missing FNO FDD stays a non-blocking gap. The FNO SDD above is the FNO solution design for that Dual-write read.

Update [`scripts/resolve_design_documents.py`](scripts/resolve_design_documents.py) with `--dual-write`:

- Do not stop because a story cites both CRM and FNO.
- Attach the CRM SDD and the FNO SDD when each folder has exactly one file.
- Match FDDs in each application folder by the existing feature-code / name rules. Attach every unique match.
- Two SDD files in one application, or two FDD files for one feature in one application, still exit 2.
- Operator `--sdd` / `--fdd` overrides still win for that role.

[`scripts/cursor_tc_requirement_layer.py`](scripts/cursor_tc_requirement_layer.py) `_scoped_design_supplements` currently reads one `sdd` and one `fdd` per story. Extend the index so a Dual-write story can carry lists (`sdds`, `fdds`) and still hash every attached file. Unflagged runs keep the single-file fields.

Update [`.cursor/skills/design-documents/SKILL.md`](.cursor/skills/design-documents/SKILL.md) and the Claude copy:

- `FNO` now holds the confirmed SDD. `FNO` FDD stays empty until those documents are confirmed.
- Dual-write is a run mode, not a third design folder.
- An FNO story uses the FNO SDD for every story in that application, same as CRM.

## Loader, validator, and traceability

[`scripts/oob_recipes.py`](scripts/oob_recipes.py) today loads only CRM and FNO.

- Add `DUALWRITE_SKILL_NAME = "d365-dualwrite-oob-recipes"` and `LIBRARIES["DualWrite"]`.
- `load_all_recipes()` returns CRM, then FNO, then Dual-write, so `OOB-DW-*` ids resolve in [`scripts/cursor_tc_requirement_layer.py`](scripts/cursor_tc_requirement_layer.py).
- Do not add Dual-write tokens to `APPLICATION_TOKENS`. Identification is the flag, not story text.

[`scripts/msd_test_case_xlsx_layout.py`](scripts/msd_test_case_xlsx_layout.py) currently skips OOB expansion when a case cites both apps. On a Dual-write run, enforce expansion against the union of the three libraries. Pass the mode into `validate-msd-test-case-xlsx.py` (for example `--dual-write`) so a collapsed Dual-write sentence still fails.

Add Dual-write recipe folders to `generation.steps.oob_recipes.dirs` in [`docs/intake/msd-test-case-rulebook.yaml`](docs/intake/msd-test-case-rulebook.yaml), and document the flagged Dual-write authoring path in `generation.steps`.

## Contracts to update in both trees

Keep `.cursor` and `.claude` in sync. Update the Dual-write skill so it says the command loads it when `--DualWrite` is supplied, and that `recipes/` is no longer empty.

- Commands: [`.cursor/commands/generate-test-cases-from-user-stories.md`](.cursor/commands/generate-test-cases-from-user-stories.md) and the Claude command. Add `--DualWrite` to runtime inputs, Use Skills, pull/push, and the both-apps exception.
- Agents: `test-agent`, `msd-test-case-extractor`, `msd-test-case-user-story-author`.
- Skills: `msd-test-cases-from-user-stories`, `d365-dualwrite-oob-recipes`.
- Rules: 07, 09, 22.
- Templates: `generic-step-denylist.md`.
- [`.cursor/PIPELINE.md`](.cursor/PIPELINE.md) if it restates the recipe libraries.
- [`scripts/tool_asset_parity.py`](scripts/tool_asset_parity.py): add `sync-dualwrite-oob`.

Do not change `/execute-test-steps-playwright` or `/create-test-data` in this pass.

## Tests and verification

- [`scripts/test_oob_recipes.py`](scripts/test_oob_recipes.py): generator files name the Dual-write skill; a Dual-write trigger matches only the Dual-write library; `load_all_recipes()` includes an `OOB-DW-*` id; unflagged both-app cases still skip library pick.
- [`scripts/test_publish_sprint_content.py`](scripts/test_publish_sprint_content.py): DualWrite maps to `dualwrite`.
- [`scripts/test_resolve_design_documents.py`](scripts/test_resolve_design_documents.py): an FNO story attaches `HeartStream_D365_F&O_SDD.docx`; `--dual-write` attaches both SDDs and does not ask which application.
- New resolver test for `--DualWrite`.
- Run `python scripts/test_oob_recipes.py`, `python scripts/tool_asset_parity.py check`, `python scripts/oob_recipes.py validate --dir .cursor/skills/d365-dualwrite-oob-recipes/recipes`.

## Out of scope

- Auto-detecting Dual-write without `--DualWrite`.
- Adding a Dual-write design folder or inventing FNO FDD files.
- Playwright execution against Dual-write.
- Writing new Dual-write recipes.
