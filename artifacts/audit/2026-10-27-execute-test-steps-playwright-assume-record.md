# Audit — /execute-test-steps-playwright cited records assumed present

## What

Updated `/execute-test-steps-playwright` so a missing observed row is not Open DQ, and overwrote `artifacts/intake/2026-10-27-playwright-execution-steps.md`.

## Why

The operator asked for every case to be written the way TC01-P01 was shown: if the cited account or record is the one the case names, write the Playwright steps for it. The command, skill, expander, validator, and test-agent mode now say the same.

## How

- A match is an opened Sales Hub or Customer Service Hub sitemap for the thing the case acts on.
- The cited name from the workbook is the keyword. Presence in All Accounts or any other observed grid is not checked.
- When the workbook names a tab the sitemap skill does not list, the step uses the listed tab for that subject. Order history uses **Orders** under **More Tabs**.
- Customer Insights, Customer Insights Journeys, MediaValet, EDMR, TrustArc, E store, and Amazon stay Open DQ.
- The model wrote the steps file. No Python script authored it.

## Validation

69 Test Case ID sections. 30 grounded. 39 Open DQ. No **New**, **New Case**, or **Save** click. Leads and Contacts do not use an invented filter box. Orders stay on **My Orders**. Campaigns stay on **My Campaigns**.

## Open Items

- Execution question is unanswered. The browser was not started.
- Open DQ remains for apps and screens that were not opened.

## Next command

Answer whether these Playwright steps should be executed in the signed-in browser at the application link. Silence is not yes.
