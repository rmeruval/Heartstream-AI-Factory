---
name: Wire SCM OOB recipes
overview: On an unflagged `/generate-test-cases-from-user-stories` run, Area Path Node2 selects the recipe library (CRM, Finance, or SCM). On a `--DualWrite` run, Application / ISV selects the app library, and Dual-write actions still use the Dual-write library. SCM and Finance both run in the Finance and Operations client.
todos:
  - id: matcher
    content: Select CRM, FNO, or SCM recipes from Area Path Node2 on unflagged runs, and from Application / ISV on DualWrite runs
    status: pending
  - id: validator
    content: Enforce the selected library in msd_test_case_xlsx_layout.py and add SCM dirs to the MSD rulebook
    status: pending
  - id: contracts
    content: Update command, skills, agents, and rules in both .cursor and .claude for Area Path mapping, DualWrite Application / ISV mapping, and FNO client reuse
    status: pending
  - id: parity-tests
    content: Add sync-scm-oob, extend test_oob_recipes.py for CRM/Finance/SCM Area Paths and DualWrite Application / ISV, then run recipe tests and parity check
    status: pending
isProject: true
---

# Wire CRM, Finance, and SCM OOB recipes

## What MSD365 actually is here

HeartStream workshop stories sit on two Microsoft products, not three:

- **CRM** is Dynamics 365 Sales / Customer Service / Customer Insights. It runs in the CRM web client. Recipe library: `d365-crm-oob-recipes`. Sitemap: `crm-sitemap-map`.
- **Finance and Operations** is one web client. Finance modules and Supply Chain Management modules both open there. Application / ISV for both is usually `Finance and Operations`.
- **SCM is a module family inside that same Finance and Operations client.** It is not a third login, sitemap skill, design folder, content-repo branch, or Playwright flag.
- **Dual-write** is a sync between CRM and Finance and Operations. It is identified only by `--DualWrite`. It is not an Area Path node.

That is why an SCM Area Path can still have Application / ISV `Finance and Operations`. Application / ISV names the client. Area Path Node2 names the workshop bucket that chooses the recipe library on an unflagged run.

## Area Path source

[`sources/workbooks/Area Paths.xlsx`](sources/workbooks/Area%20Paths.xlsx) Details sheet uses:

- Node1: `Day2 ` (workbook value has a trailing space). Stories may also write `Day 2`, `Day2`, `\`, or `/`.
- Node2: `CRM`, `Finance`, or `SCM` for the three recipe libraries.
- Node3 / Node4: process and module, for example `Inventory` / `Inventory Management`.

Match **Node2 as a path segment**, after splitting on `\` or `/` and trimming spaces. Do not match leaf names such as `Accounts Receivable` or `Sales and Order Management`. Those leaves appear under both Finance and SCM.

Workbook examples:

- `Day2\CRM\Sales\Lead to Opportunity` → CRM story → CRM OOB skill
- `Day2\Finance\Record to Report\General Ledger` → Finance story → FNO OOB skill
- `Day2\SCM\Inventory\Inventory Management` → SCM story → SCM OOB skill

`Day2\CRM\Customer Service\...` and `Day2\CRM\Customer Insights\...` stay CRM, because Node2 is `CRM`.

## Current gap

[`scripts/oob_recipes.py`](scripts/oob_recipes.py) matches Application / ISV tokens, not Area Path Node2:

- CRM tokens include `CRM`, so `Day2\CRM\...` already selects CRM when Area Path is read
- FNO token is only `Finance and Operations`, so `Day2\Finance\...` does **not** select FNO by itself
- `Day2\SCM\...` selects neither library
- [`case_citation_text()`](scripts/oob_recipes.py) prefers Application / ISV over Area Path, so an SCM story whose Application / ISV is `Finance and Operations` would hide the SCM path

SCM recipes already exist in [`.cursor/skills/d365-scm-oob-recipes/`](.cursor/skills/d365-scm-oob-recipes/SKILL.md). The skill still says the library is not wired.

## Selection rule

```mermaid
flowchart TD
  runFlag{"DualWrite flag?"}
  runFlag -->|no| areaPath[Read Area Path Node2]
  areaPath --> node2{"Node2"}
  node2 -->|CRM| crmLib[CRM OOB skill]
  node2 -->|Finance| fnoLib[FNO OOB skill]
  node2 -->|SCM| scmLib[SCM OOB skill]
  node2 -->|other or blank| fallback[Fallback to current Application / ISV tokens]
  runFlag -->|yes| appIsv[Read Application / ISV for that case part]
  appIsv --> dwAction{"Dual-write action?"}
  dwAction -->|yes| dwLib[Dual-write OOB skill]
  dwAction -->|no CRM app| crmLib
  dwAction -->|no Finance app and Area Path SCM| scmLib
  dwAction -->|no Finance app otherwise| fnoLib
```

### Unflagged run

Area Path Node2 is the recipe-library key:

- Node2 `CRM` → CRM story → `d365-crm-oob-recipes`
- Node2 `Finance` → Finance story → `d365-fno-oob-recipes`
- Node2 `SCM` → SCM story → `d365-scm-oob-recipes`

Application / ISV may still say `Finance and Operations` on a Finance or SCM story. That names the client. It does not override Node2.

If Area Path has none of `CRM`, `Finance`, or `SCM`, keep the current Application / ISV token fallback so existing CRM and FNO runs still work. If more than one of those Node2 values appears, do not pick a library.

`Day2\PLM`, `Day2\ISV`, `Day2\Power Platform`, `Day2\Data Migration`, `Day2\Infrastructure`, and `Day2\E2E Business Model` do not select a recipe library. PLM engineering-change stories are not silently treated as SCM.

### `--DualWrite` run

The flag identifies Dual-write stories. Area Path does not choose Dual-write.

Application / ISV states the application for that case part:

- Dual-write action (open map, run, pause, initial sync, read an error) → `d365-dualwrite-oob-recipes`
- Application / ISV is CRM, Sales, Sales Hub, or Customer Service Hub → CRM recipes and `crm-sitemap-map`
- Application / ISV is Finance and Operations, or Finance → F&O client recipes:
  - Area Path Node2 `SCM` → SCM recipes for that F&O-side SCM action
  - otherwise → FNO recipes

Improvised Dual-write + SCM rule: Dual-write still syncs CRM with Finance and Operations. SCM is not a third Dual-write endpoint. When the F&O side of a Dual-write case is an SCM Area Path, the click path for that F&O action comes from the SCM library, because Finance and Operations FNO recipes do not cover Inventory, Warehouse, Production, and the other SCM modules.

Unstated Dual-write direction, source app, or table stays blocking `uncited_term` and a blocked shell.

## Client, sitemap, design, publish, Playwright

These stay as they are today:

- CRM stories: CRM Step 1, `crm-sitemap-map`, `inputs/design/CRM`, content branch `crm`, Playwright `--CRM`
- Finance and SCM stories: FNO Step 1 (`Modules`, then the menu item), `fno-sitemap-map`, `inputs/design/FNO`, content branch `fno`, Playwright `--FNO`
- Dual-write: both design folders, content branch `dualwrite`

`fno-sitemap-map` has no SCM section yet. A missing SCM menu label stays a gap. Do not invent it. Do not add `--SCM`, `inputs/design/SCM`, or a content-repo `scm` branch.

## Code changes

Update [`scripts/oob_recipes.py`](scripts/oob_recipes.py):

- Add `SCM` to `LIBRARIES` and load both tool-tree copies of `d365-scm-oob-recipes/recipes`
- Include SCM recipes in `load_all_recipes()` so OOB ids resolve in traceability
- Parse Area Path Node2 from `area_path`, accepting `Day2`, `Day 2`, `\`, `/`, and trimmed spaces
- Unflagged `library_for_case()`: Node2 `CRM` / `Finance` / `SCM` wins over Application / ISV
- Dual-write `library_for_case()`: Application / ISV chooses CRM vs F&O; Area Path SCM chooses SCM recipes for the F&O side; Dual-write actions stay on the Dual-write library
- Keep `cited_libraries("Dual-write") == []`

Update [`scripts/msd_test_case_xlsx_layout.py`](scripts/msd_test_case_xlsx_layout.py):

- Expansion checks use the library selected above
- Do not fall back to CRM when Node2 is Finance or SCM
- A collapsed SCM sentence fails only on an SCM-library case
- A collapsed Finance sentence fails only on an FNO-library case

Add SCM recipe dirs to [`docs/intake/msd-test-case-rulebook.yaml`](docs/intake/msd-test-case-rulebook.yaml). Add `sync-scm-oob` to [`scripts/tool_asset_parity.py`](scripts/tool_asset_parity.py).

Cases JSON and the workbook already copy `area_path` from the source story. Validation must read that field. Application / ISV alone is not enough.

## Contract text

Update both `.cursor` and `.claude` copies of:

- the generate-test-cases command
- `msd-test-cases-from-user-stories` skill
- `d365-scm-oob-recipes` skill: remove “not wired”; load on unflagged Area Path SCM, and on Dual-write when Application / ISV is Finance and Area Path is SCM
- `d365-fno-oob-recipes` skill: unflagged Finance Node2 loads FNO recipes
- `d365-crm-oob-recipes` skill: unflagged CRM Node2 loads CRM recipes
- `d365-dualwrite-oob-recipes` skill: Application / ISV chooses CRM vs F&O; SCM Area Path uses SCM recipes on the F&O side
- test-agent, extractor, user-story-author
- rules 07, 09, and 22

Authoring stays the same: match a recipe trigger, expand one step per click, add an `OOB` traceability row, and block with `oob_recipe_missing` when no recipe matches.

## Tests

Extend [`scripts/test_oob_recipes.py`](scripts/test_oob_recipes.py):

- `Day2\CRM\Sales\Lead to Opportunity` selects CRM
- `Day2\Finance\Record to Report\General Ledger` selects FNO even without the token `Finance and Operations`
- `Day2\SCM\Inventory\Inventory Management` selects SCM even when Application / ISV is `Finance and Operations`
- `Day2\Finance\Order to Cash\Accounts Receivable` selects FNO, and `Day2\SCM\Order to Cash\Accounts Receivable` selects SCM
- `Day2\PLM\...` does not pick a library
- Dual-write run uses Application / ISV for CRM vs Finance, Dual-write recipes for Dual-write actions, and SCM recipes when Application / ISV is Finance and Area Path is SCM
- Dual-write text still does not select Dual-write by itself

Run `python scripts/test_oob_recipes.py` and `python scripts/tool_asset_parity.py check`.

## Out of scope

- Playwright `--SCM`, SCM sitemap capture, SCM design folder, content-repo `scm` branch
- Editing recipe YAML content
- Mapping PLM, ISV, or Power Platform Area Paths onto a recipe library
- Inferring Dual-write from story text or Area Path
