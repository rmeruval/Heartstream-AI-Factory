#!/usr/bin/env python3
"""Generate CDP Runtime.evaluate scripts for FA process-map capture via direct mi= URLs."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANDIDATES = ROOT / "artifacts" / "intake" / ".pipeline" / "fixed-assets-mi-candidates.json"
OUT_DIR = ROOT / "artifacts" / "intake" / ".pipeline"
BATCH_SIZE = 4

SCRAPE_HELPERS = r"""
const sleep = ms => new Promise(r => setTimeout(r, ms));
const norm = s => (s || "").replace(/\s+/g, " ").trim();
const SKIP = /^(Finance and Operations|Search|Copilot|SM|More$|Expand the navigation pane|Expand all|Collapse all|Close$|Back$|NavBar|Sign|message|Reset batch|View features|ClearMessages|SeeAll|companybutton|Waffle|Previous month|Next month|Apply filter$|Show messages|Help$|Copilot$)/i;

function collectActionPane() {
  const names = [];
  const seen = new Set();
  for (const b of document.querySelectorAll('[role="button"]')) {
    const n = norm(b.getAttribute("name") || b.innerText);
    if (!n || SKIP.test(n) || seen.has(n)) continue;
    seen.add(n);
    names.push(n);
  }
  return names;
}

function classify(actions, title) {
  const out = { view: [], create: [], update: [], delete: [], post: [], report: [], other: [] };
  for (const a of actions) {
    if (/^(New|Create )/i.test(a)) out.create.push(a);
    else if (/^Delete/i.test(a)) out.delete.push(a);
    else if (/^Edit$|^Mass update|^Update |^Change |^Transfer|^Assign |^Copy |^Lend$|^Reclassification|^Add reporting|^Validate|^Lines|^Post$|^Journal|^Calculate|^Process|^Run |^Generate|^Show list|^Reverse transaction/i.test(a))
      out.update.push(a);
    else if (/^Post$|^Validate|^Depreciation proposal|^Calculate depreciation/i.test(a)) out.post.push(a);
    else if (/report|Office|Print|Export|Open in Microsoft/i.test(a)) out.report.push(a);
    else if (/^Refresh$|^Show filters$|^Standard view$|^Open in new window$|^Search for an action$|^Details$|^Books$|^Attachments|^Power Apps|^Grid options|^Options$|^All fixed assets|^Apply filter|^Find fixed asset|^My work|^Analytics|^Parameters$|^Destination$|^Records to include$|^Run in the background$|^Run in background$|^OK$|^Cancel$|^SystemDefined/i.test(a))
      out.view.push(a);
    else out.other.push(a);
  }
  if (/report|GER|proposal|Mass |Reclassification|Assign |Update replacement|Check fixed assets|Delete fixed asset budgets|Future value|listing|roll forward|Inventory to fixed assets|Delete transactions not posted|intercompany transfer mapping|Add reporting currency|bar codes report|statement rows report|statement validation/i.test(title))
    out.report.push(...out.other.splice(0));
  return out;
}

function pageKind(title, actions) {
  if (/Fixed asset management/i.test(title)) return "workspace";
  if (/parameters$/i.test(title)) return "parameters";
  if (/journal$/i.test(title)) return "journal";
  if (/proposal|Mass |Reclassification|Assign |Update replacement|Check fixed assets|Delete fixed asset budgets|Add reporting currency|intercompany transfer mapping|Create budget depreciation|Inventory to fixed assets|Delete transactions not posted/i.test(title))
    return "dialog-or-task";
  if (/report|GER|Future value|listing|roll forward|basis|movements|balances|book compare|statement|note|reserve|lending|physical inventory|additions|due for replacement|insurance|history \(preview\)|bar codes report|statement rows report|statement validation/i.test(title))
    return "report-or-inquiry-dialog";
  if (/transactions$/i.test(title)) return "inquiry-list";
  if (actions.includes("New") || actions.includes("Edit") || actions.includes("Show list")) return "setup-list-or-master";
  return "page";
}

function collectColumns() {
  return [...document.querySelectorAll('[role="columnheader"]')].map(c => norm(c.innerText)).filter(Boolean);
}
"""


def batch_expression(chunk: list, batch_id: int, start: int, end: int) -> str:
    entries_json = json.dumps(chunk, ensure_ascii=False)
    return f"""(async () => {{
{SCRAPE_HELPERS}
  const entries = {entries_json};
  const base = "https://heartstreamworkshop.operations.dynamics.com/?cmp=HSUS&mi=";
  const results = window.__faProcessMap || [];
  for (const row of entries) {{
    location.assign(base + row.mi);
    await sleep(3200);
    const actionPane = collectActionPane();
    const pageCaption = document.title.replace(" -- Finance and Operations", "");
    const verifiedMi = new URL(location.href).searchParams.get("mi");
    const processes = classify(actionPane, pageCaption);
    results.push({{
      menuPath: "Modules → Fixed assets → " + row.group + " → " + row.menu,
      group: row.group,
      menu: row.menu,
      miCandidate: row.mi,
      mi: verifiedMi,
      pageCaption,
      heading: norm(document.querySelector("h1")?.innerText),
      pageKind: pageKind(pageCaption, actionPane),
      processes,
      actionPane,
      columns: collectColumns(),
      miMatch: row.mi === verifiedMi,
      observedAt: "2026-10-30",
    }});
  }}
  window.__faProcessMap = results;
  return {{ batch: {batch_id}, start: {start}, end: {end}, total: results.length }};
}})()"""


def main() -> None:
    entries = json.loads(CANDIDATES.read_text(encoding="utf-8"))
    n_batches = (len(entries) + BATCH_SIZE - 1) // BATCH_SIZE
    for b in range(n_batches):
        s = b * BATCH_SIZE
        e = min((b + 1) * BATCH_SIZE, len(entries))
        chunk = entries[s:e]
        expr = batch_expression(chunk, b, s, e)
        path = OUT_DIR / f"fa-mi-scrape-batch-{b}.eval.txt"
        path.write_text(expr, encoding="utf-8")
        print(f"{path.name}: rows {s}-{e} ({len(expr)} chars)")
    print(f"Total entries: {len(entries)}, batches: {n_batches}")


if __name__ == "__main__":
    main()
