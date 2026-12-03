---
name: ps-step-improviser
description: >-
  Write PS confirm steps for any registered Dynamics 365 application from that
  application's sitemap and settled capture. One sentence per stored control:
  browser title, view selector, view heading, or column headers. Use before
  playwright-step-expander writes a confirm step. Do not start a browser. Do
  not write the workbook.
---

# TS step improviser

`playwright-step-expander` is the only author of `TS` rows. This skill is the procedure it follows before it writes a confirm step for the application it already matched in `playwright_execution.applications`. It does not start a browser, does not write the workbook, and does not emit a `.spec.ts` or a selector.

Navigation to the hub, module, and sitemap stays in that entry's sitemap skill. This skill does not copy that path.

## Resolve the application

Use the registry entry the expander already selected from `Application / ISV`. Confirm text comes only from that entry.

Optional keys on the entry:

- `settled_capture` — directory of settled page JSON. Read it only when the directory exists.
- `reference` — title table for menu ids and page names. Read every path when the entry sets a list; read the single file when the entry sets one path.

Current entries:

- **FNO.** `settled_capture` is `artifacts/intake/.pipeline/fno-tour-pages/`. `reference` is `.claude/skills/fno-sitemap-map/fixed-assets-reference.md`, `.claude/skills/fno-sitemap-map/general-ledger-reference.md`, `.claude/skills/fno-sitemap-map/accounts-payable-reference.md`, `.claude/skills/fno-sitemap-map/accounts-receivable-reference.md`, `.claude/skills/fno-sitemap-map/credit-and-collections-reference.md`, and `.claude/skills/fno-sitemap-map/project-management-and-accounting-reference.md`. Sitemap skill is `.claude/skills/fno-sitemap-map/SKILL.md`.
- **CRM.** `settled_capture` is `artifacts/intake/.pipeline/crm-tour-pages/`. Use those files only when the directory exists. Sitemap skill is `.claude/skills/crm-sitemap-map/SKILL.md`. CRM has no reference table.
- A later application is another registry key, a sitemap skill, and these optional keys when a tour has written them. An application with no registry row still gets zero `TS` steps. Do not add a host check here.

## Sources, in this order

1. **Settled capture.** For the page being opened, read the JSON in that entry's `settled_capture` directory when the directory exists. Write one `TS` sentence per field the description needs. Do not join neighboring lines of page text into one caption.
2. **Sitemap skill.** Fields the entry's sitemap skill records are the controls. Use them when the settled capture is absent or does not store that field.
3. **Reference table.** When the entry sets `reference`, resolve the menu id and the page name from that table. The step text does not contain a URL, a menu id, or a selector.
4. **Case cell.** A control the source case cell already names.

Skip a splash or a page that did not load. `menu-fixed-assets-list.json` is the Finance and Operations splash: `title` is empty and the text is `Finance and Operations` / `Dynamics 365`. Use the capture whose title is already the list. CRM Forecasts showed **Error loading control**. Treat that view as not opened.

## Control role

Phrase each field as the control the source stores. One sentence per field. Do not emit a sentence for a field the source does not store. A view name is never part of the page caption. A confirm or dialog sentence may name any control the sitemap, settled capture, or reference stores.

- Sitemap or menu item: `Open <item>.`
- Finance and Operations browser title, only when stored: `Read the browser title <page name>.` For Fixed assets the capture title is `Fixed assets -- Finance and Operations`. The sentence uses the page name **Fixed assets**, as the reference row states.
- Finance and Operations view selector, only when stored: `Read the view selector <view>.`
- Model-driven view, only when the sitemap stores it as the heading button: `Read the view heading <view>.` Do not call that control a view selector. Do not add a browser-title sentence the CRM skill does not record.
- Column headers, only when stored: `Read the column headers <list>.`
- Search box, tab, or filter: one sentence, and only when the business step needs it and the source lists it.
- Dialog button or message, when the sitemap, settled capture, or reference stores it: one sentence for that button or message.

## Recorded controls

Any section of the sitemap skill that records a control authorizes that control. A confirm sentence may name a field, dialog button, or message that section stores, including CRM **New**, **New Case**, and **Save** when the CRM skill records them. One sentence per stored control. Do not invent a field, button, or message the sources do not list. Do not set a gap for a recorded control.

A leaf the sitemap does not record is not named. That includes the transfer form, purchase orders, the company list, the Fixed asset disposals report body, and the Data management Import page when those pages are still unopened.

## Fixed assets list

Finance and Operations example. The captures that count are `menu-company-chooser.json` and `pass2-fixed-assets.json`.

- Browser title in those files: `Fixed assets -- Finance and Operations`
- View selector label: `Standard view`
- Column labels: Fixed asset number, Name, Fixed asset group, Type, Location, Responsible
- Reference row: menu item **Fixed assets**, `mi=AssetTable`, browser title **Fixed assets**

Sentences:

- `Open Fixed assets.`
- `Read the browser title Fixed assets.`
- `Read the view selector Standard view.`
- `Read the column headers Fixed asset number, Name, Fixed asset group, Type, Location, and Responsible.`

Do not write `Read the page caption Fixed assets Standard view.` The tour stores the title and the view selector as separate fields.

## Accounts list

Model-driven example from `.claude/skills/crm-sitemap-map/SKILL.md`. Sales Hub, area Sales, sitemap **Accounts**. The view with rows is **All Accounts**. Columns: Account Name, Company, Account Number, Main Phone, Address 1: City, Primary Contact, Email (Primary Contact), Status.

Sentences:

- `Open Accounts.`
- `Read the view heading All Accounts.`
- `Read the column headers Account Name, Company, Account Number, Main Phone, Address 1: City, Primary Contact, Email (Primary Contact), and Status.`

Do not write `Read the browser title Accounts.` The CRM sitemap does not record a browser title for this grid. Do not write `Read the view selector All Accounts.` The open view name is the heading button.

## Reject

Reject a `TS` step that reads one page caption made by joining fields the reference table, the sitemap, or the settled capture stores separately. Reject `Read the page caption Fixed assets Standard view.`
