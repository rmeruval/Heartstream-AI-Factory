# MSD test-case extraction — 2026-11-02

Source: `artifacts/intake/2026-10-31-user-stories-from-transcript-v2.xlsx`

Intake-safety on `artifacts/intake/.pipeline/2026-11-02-user-stories-from-transcript-v2.csv` exited 0 (0 injection, 0 PII).

Output-path gate for the 2026-11-02 MSD paths was CLEAR.

## Group

One group. Feature title `171 - Asset Transaction Management`. Business process `- Asset Transaction Management`. 15 user stories. User Story `ID` and Feature `ID` are blank on the workbook.

## Canonical flow

No e2e flow in `artifacts/canonical/manifest.json` matches Asset Transaction Management. No flow was selected. Cases were authored from the user stories. This is a non-blocking observation. It does not choose a flow.

## Cases

Scenario 1. Thirteen positive cases and four control cases. Playwright steps follow `.cursor/skills/ps-step-improviser/SKILL.md` and the Finance and Operations sitemap. A leaf after Expand all is `Click <item> under <section>.` The Fixed assets list stays `Open Fixed assets.` The list confirm steps are the browser title, the view selector, and the column headers.

`TC01-P01` opens Fixed assets and reads the browser title Fixed assets, the view selector Standard view, and the list column headers. Comments is blank.

These cases open a mapped page and record the remaining gap in Comments:

- `TC01-P02` Fixed assets parameters, the Purchase orders fast tab, and Fixed assets acquired. Sitemap not available for purchase orders.
- `TC01-P04` Books on the Fixed assets list. Residual value was left unexplored. Depreciation rate was left unexplored.
- `TC01-P05` Fixed asset posting profiles. Transaction type was left unexplored.
- `TC01-P07` Location filter and Fixed assets locations. Edit was left unexplored.
- `TC01-P08` Fixed assets sold or scrapped. Post was left unexplored.
- `TC01-P09` Fixed asset roll forward. Sitemap not available for the Fixed asset roll forward report body.
- `TC01-P11` Data management workspace. Import was left unexplored.
- `TC01-P12` Fixed assets list, then Open in Microsoft Office. Sitemap not available for the Excel workbook update.
- `TC01-N01` Inventory to fixed assets journal and Inventory journal. Sitemap not available for inventory cost on a fixed asset.
- `TC01-N02` Fixed assets workflows. Sitemap not available for an email authorization of the depreciation run.

These cases have no `PS` rows:

- `TC01-P10` Sitemap not available for a report of assets where depreciation is not running.
- `TC01-P13` Sitemap not available for a comparison of the fixed asset process across legal entities.

`TC01-P03`, `TC01-P06`, `TC01-N03`, and `TC01-N04` have a full `PS` sequence. Comments is blank.
