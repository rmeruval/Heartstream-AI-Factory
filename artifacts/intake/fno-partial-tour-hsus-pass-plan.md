# FNO partial-tour gaps — HSUS pass plan

Source: `artifacts/intake/fno-mapping-gaps.xlsx` (**Gap class** = `Partial tour (not opened)`). **12** rows.  
Company: **HSUS**. Use **one locked F&O tab** (`?cmp=HSUS`); close other module worker tabs to avoid `ShellBlockingDiv` / URL hijack.

**Done criteria for this pass:** open the missing page or dialog, record controls/columns for Playwright naming, then **Cancel** / **No** / **Escape** — no **OK** that posts, saves workshop sales orders, or creates durable data unless you explicitly approve that row.

---

## Priority overview

| Tier | Risk | Rows | Intent |
| --- | --- | ---: | --- |
| **A** | Low (read-only / cancel) | 8 | Report bodies, **Import** tile, flyout leaves, **New** form open + cancel |
| **B** | Medium (dialog only) | 3 | AR **Sell** / **Pick and pack** / **Invoice** menus — open sub-dialogs, cancel |
| **C** | Higher (needs data / stage change) | 1 | Budget **Budget checking** on a PO; PMA **stage** / hour-line warning |

Suggested run order: **PMA block** → **Fixed assets block** → **AR** → **Budgeting** → **Credit and collections** (matches module tour density and shared `ProjTable` hijack history for CC).

---

## Block 1 — Project management and accounting (6)

| # | FNO TC | Gap | Entry | Actions to complete partial tour | Success = gap closure? |
| --- | --- | --- | --- | --- | --- |
| P1 | TC014 | Project groups **New** | Flyout **Setup → Posting → Project groups** or `?cmp=HSUS&mi=ProjGroup` | **New** → capture **General** fast tab fields → **Cancel** | Yes, if form fields recorded |
| P2 | TC005–TC007 | Manage **Item** / **Fee** journals | `?cmp=HSUS&mi=ProjProjectsListPage` → **HSUS-000011** → **Manage** | Open **Manage → Item** (`InventJournalTableProject` or flyout) and **Manage → Fee** (`ProjJournalTableRevenue` per reference); do not post | Yes, if journal list commands/columns recorded |
| P3 | TC008 | Invoice proposal from **Manage** | **HSUS-000011** → **Manage → Invoice proposal** (not only flyout `ProjInvoiceProposalListPage`) | Open command; capture list/form; **Cancel** any create | Yes, if **Manage** path controls named |
| P4 | TC009–TC010 | **Reverse** hour/fee (cancel-only) | Posted hour **HSUS-000006** on `?cmp=HSUS&mi=ProjJournalTableEmpl`; fee via **Manage → Fee** | **More** → **Reverse** → capture confirmation dialog → **No** / **Cancel** | Yes, if reverse dialog text recorded |
| P5 | TC012 | Project **stage** and journal warning | `ProjProjectsListPage` → open project with **In process** stage | Change stage or attempt **Create** hour lines in **Created** stage to surface warning; do not save if warning only target | Partial — may need specific project state |
| P6 | — | *(Related: quotation lines — classified **Empty/no rows**, not partial)* | `SalesQuotationsListPage_Proj` | **Lines**, workflow, **Send** — separate pass if TC001 still open | N/A this list |

**Note:** Expense path **`LedgerjournalTable7`** is already mapped from **Manage → Expense**; this block finishes **Item**, **Fee**, **Invoice proposal**, **Reverse**, **ProjGroup New**.

---

## Block 2 — Fixed assets (4)

| # | FNO TC | Gap | Entry | Actions | Success |
| --- | --- | --- | --- | --- | --- |
| F1 | — | Data management **Import** | Dashboard **Data management** tile (invalid `mi=DataManagementWorkspace` in HSUS) | Workspace → **Import** page → capture tiles/columns → back | Import page fields recorded |
| F2 | — | **Disposals** report body | FA flyout **Inquiries and reports → Fixed asset disposals** (per reference menu label) | Run to report viewer; hold report body open; capture headers | Report body columns |
| F3 | — | **Roll forward** report body | **Fixed asset roll forward** → params already mapped | **OK** to viewer (read-only if no post); capture report grid | Report body columns |
| F4 | — | **Purchase orders** from FA | FA module flyout PO leaves (requisition / PO / sales order) | Open each leaf once; record list captions/columns; no **New** PO | Flyout leaves named |

---

## Block 3 — Accounts receivable (1)

| # | FNO TC | Gap | Entry | Actions | Success |
| --- | --- | --- | --- | --- | --- |
| R1 | TC002 | Sales order confirm / pick / pack / invoice | `?cmp=HSUS&mi=SalesTable` → **SO-000222** | Under **Sell**, **Pick and pack**, **Invoice**: open **Confirm now**, **Generate picking list**, **Post packing slip**, or **Invoice** dialogs → **Cancel** only | Dialog fields/titles recorded (order must not be posted) |

**Risk:** Any **Confirm now** / **Post packing slip** / **Invoice** **OK** changes workshop data — mapping pass uses **Cancel** only unless operator waives.

---

## Block 4 — Budgeting (1)

| # | FNO TC | Gap | Entry | Actions | Success |
| --- | --- | --- | --- | --- | --- |
| B1 | TC007 | PO **Budget checking** | `?cmp=HSUS&mi=PurchTable` (AP **All purchase orders**) | Open existing PO → command **Budget checking** (or equivalent on PO header) → capture infolog/dialog → **Close** | Budget check UI/message recorded |

---

## Block 5 — Credit and collections (1)

| # | FNO TC | Gap | Entry | Actions | Success |
| --- | --- | --- | --- | --- | --- |
| C1 | TC001 | **Review and process collection letters** | **Modules → Credit and collections** flyout (quiet tab; no parallel PMA/GL tabs) | **Collection letter → Review and process collection letters** → capture list/dialog → **Cancel** | Page loads; columns/commands named |

**Note:** Pass 4 opened **Create** / **Post collection letters** on overlay with **Cancel**; this row is only the **Review and process** leaf.

---

## After the pass

1. Update module `*-reference.md` rows; prune gap rows from `mapping-gaps.xlsx` when Why is satisfied.  
2. Re-run `python scripts/reconcile_mapping_gaps_all_closures_2026_11_16.py` (if dump changed) and `python scripts/sort_fno_mapping_gaps_2026_11_17.py`.  
3. Audit: `artifacts/audit/<date>-fno-partial-tour-hsus-pass.md`.

## Quick checklist (12 partial rows)

- [ ] P1 ProjGroup **New** (TC014)  
- [ ] P2 Manage **Item** + **Fee** (TC005–TC007)  
- [ ] P3 Manage **Invoice proposal** (TC008)  
- [x] P4 **Reverse** hour/fee dialogs (TC009–TC010) — hour **Done**; fee **Reverse** dialog partial (scoped post path)  
- [x] P5 Project stage / warning (TC012) — Created-stage hour line infolog captured  
- [ ] F1 Data management **Import**  
- [ ] F2 FA **Disposals** report body  
- [ ] F3 FA **Roll forward** report body  
- [ ] F4 FA flyout **Purchase orders** leaves  
- [x] R1 **SO-000222** sell/pick/invoice dialogs (TC002) — 2026-11-17 `4f68a6`, Cancel only
- [ ] B1 PO **Budget checking** (TC007) — path `PurchTable` / PO-000185; command blocked in automation
- [ ] C1 **Review and process collection letters** (TC001) — deferred quiet tab