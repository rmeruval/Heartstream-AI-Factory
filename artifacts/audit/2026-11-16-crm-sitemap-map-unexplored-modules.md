# Agent Audit — crm-sitemap-map — unexplored modules

## What

Opened the CRM sitemap items that were still labels only, exercised create, read, update, and delete on records named `HS-MAP-20261116`, removed those records, and recorded the pages that loaded.

## Why

The 2026-10-27 CRM sitemap skill named several Sales Hub and Customer Service Hub items without a view, columns, or form. This tour fills those names from the signed-in workshop and lists the modules that still cannot be mapped.

## How

1. Used the signed-in browser at `https://heartstreamworkshop.crm.dynamics.com/`.
2. Opened Sales Hub (`appid` `ee7be923-bc99-f111-b8da-7ced8d70f0f9`) and Customer Service Hub (`appid` `a9bea9a8-a199-f111-b8da-7ced8d70f0f9`).
3. Created a record only where the page showed **New**, **New Case**, or an activity-type create command. The name or title was `HS-MAP-20261116`. Required fields were the ones the form marked. Existing workshop rows were not opened or deleted.
4. App Settings, Sales Insights settings, Personal settings, and Scheduling **Settings** were opened and not saved.
5. After each dummy, the grid was checked for the prefix. A later pass searched again.

This was skill maintenance. It was not `/execute-test-steps-playwright`. `.cursor/config.yaml` still lists CRM `unclicked` as New, New Case, and Save. The skill still says later Playwright runs leave those commands unclicked.

## Modules opened

Sales Hub, area Sales: Dashboards, Activities, Sales Research Agent, Competitors, Sales Literature, Installed Bases, Service Contracts, Product Categories, Price Lists, Price List Items, Forecasts.

Sales Hub areas opened and not saved: App Settings, Sales Insights settings, Personal settings, Help and Support.

Customer Service Hub, area Service: Dashboards (opened Tier 1 Dashboard), Activities, Accounts, Installed Bases, Contacts, Parties, Social Profiles, Customer Service historical analytics, Knowledge analytics, Knowledge Search, IoT Alerts, Email templates, Email signatures.

Customer Service Hub, area Scheduling: Resource Groups, Services, Service Activities, Scheduling (Service Calendar), Sites, Business Closures. Tools and Settings are sitemap groups. Home, Recent, and Pinned are chrome.

Customer Insights was absent from the 24 Published Apps tiles.

## Dummy records created and removed

| Record | Removed |
| --- | --- |
| Activity task subject `HS-MAP-20261116` | Yes. My Activities Rows 0. Task subject search returned 0. |
| Competitor `HS-MAP-20261116` | Yes. Competitor name search returned 0. |
| Sales Literature `HS-MAP-20261116` | Yes. Sales literature name search returned 0. |
| Installed Base serial `HS-MAP-20261116`, id `HSIB/202611/0008` | Yes. Name `HSIB/202611/0008` search returned 0. Prefix search returned 0. |
| Service Contract `HSSC/202611/0005` | Yes. Name search for that number returned 0. |
| Product Category `HS-MAP-20261116` | Not saved. Dual-write error, then Discard changes. Category name search returned 0. |
| Price List `HS-MAP-20261116` | Yes. Price list name search returned 0. |
| IoT Alert description `HS-MAP-20261116` | Yes. Description search returned 0. Primary alerts Rows 0. |
| Email Signature `HS-MAP-20261116` | Yes. Title search returned 0. My Email Signatures Rows 0. |
| Resource Group `HS-MAP-20261116` | Yes. Local Resource Groups Rows 0. Name search returned 0. |
| Service `HS-MAP-20261116` | Yes. Active Services Rows 0. Name search returned 0. |
| Service Activity subject `HS-MAP-20261116` | Yes. My Service Activities Rows 0. Subject search returned 0. |
| Site `HS-MAP-20261116` | Yes. All Sites Rows 0. Name search returned 0. |
| Business Closure `HS-MAP-20261116` | Yes. Reload showed **No data available.** and **0 - 0 of 0**. |

The relevance search box returned **No results found** for `HS-MAP-20261116`.

Business Closures: the page showed **Confirm** and **Do you want to delete this business closure? You can't undo this action.** The confirm **Delete** control did not complete from the browser click. The one row whose retrieved name was `HS-MAP-20261116` (id `9596d766-8ae1-f111-84e8-7ced8d6e4e30`) was removed with `msdyn_BusinessClosureDelete`. The grid reload did not show that name.

## Validation

| Check | Result |
| --- | --- |
| Names in the skill were read from the page | PASS |
| Prefixed dummy rows removed | PASS — searches above returned 0 |
| Existing workshop rows left in place | PASS — no non-prefix row was deleted |
| Settings pages not saved | PASS |
| CRM unclicked list unchanged | PASS |
| Gaps workbook has Application, Module, Why | PASS — 12 rows. A row stays only when the page did not open, showed an error or a permission block, had no view or form, or had no New, Save, or Delete. |
| Customer Insights sitemap | Not invented. The tile was absent. |

## Gap workbook

`artifacts/intake/2026-11-16-crm-sitemap-gaps.xlsx`

## Skill

`.cursor/skills/crm-sitemap-map/SKILL.md` section **Opened 2026-11-16**.

## Open Items

None for this tour. The gaps workbook lists the 12 modules that still cannot be mapped. Pages that loaded a view, report, dashboard, or calendar stay in the skill and are not gap rows. App Settings and Sales Insights settings were opened and not saved, so they are not gap rows.

## Next command

None. This was skill maintenance.
