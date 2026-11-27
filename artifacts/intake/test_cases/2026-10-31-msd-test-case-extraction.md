# MSD test-case extraction — 2026-10-31

Source: `artifacts/intake/2026-10-31-user-stories-from-transcript-v2.xlsx`

Intake-safety on `artifacts/intake/.pipeline/2026-10-31-user-stories-v2-msd-scan.csv` exited 0 (0 injection, 0 PII).

Output-path gate for the 2026-10-31 MSD paths was CLEAR.

## Group

One group. Feature title `171 - Asset Transaction Management`. Business process `- Asset Transaction Management`. 15 user stories, rows 4–18. User Story `ID` and Feature `ID` are blank.

## Canonical flow

No e2e flow in `artifacts/canonical/manifest.json` matches Asset Transaction Management. No flow was selected. Cases were authored from the user stories. This is a non-blocking observation. It does not choose a flow.

## Cases

Scenario 1. Thirteen positive cases and four control cases. Each case cites its own source locator. Playwright steps use the Finance and Operations sitemap, one action per `PS` row.

`TC01-P01` opens the Fixed assets list and its columns. Comments is blank.

These cases open the listed menu and record the remaining gap in Comments:

- `TC01-P02` Fixed assets acquired. Sitemap not available for purchase orders.
- `TC01-P03` Setup, Fixed asset groups. Sitemap not available for the Fixed asset groups form.
- `TC01-P04` Books on the Fixed assets list. Sitemap not available for service life, residual value, and depreciation rate.
- `TC01-P05` Setup, Fixed asset posting profiles. Sitemap not available for the Fixed asset posting profiles form.
- `TC01-P06` Create depreciation proposal. Create journal was left unexplored. Sitemap not available for straight-line depreciation and the minimum depreciation amount.
- `TC01-P07` Location column and filter. Edit was left unexplored.
- `TC01-P08` Fixed assets sold or scrapped. Sitemap not available for the scrap posting.
- `TC01-P09` Fixed asset roll forward. Sitemap not available for the Fixed asset roll forward form.
- `TC01-P12` Fixed assets list, then Open in Excel. Sitemap not available for the Excel workbook update.

These cases have no `PS` rows:

- `TC01-P10` Sitemap not available for a report of assets where depreciation is not running.
- `TC01-P11` Sitemap not available for asset migration.
- `TC01-P13` Sitemap not available for a comparison of the fixed asset process across legal entities.
- `TC01-N01` Sitemap not available for inventory cost on a fixed asset.
- `TC01-N02` Sitemap not available for an email authorization of the depreciation run.
- `TC01-N03` Sitemap not available for the put-to-use date.
- `TC01-N04` Sitemap not available for the capitalization threshold.

## Azure DevOps link

No `artifacts/intake/2026-10-31-ado-push-result.json` is on disk. `DQ-TC-LINK-001` is open. Approval was not opened. No Test Case was created in Azure DevOps.
