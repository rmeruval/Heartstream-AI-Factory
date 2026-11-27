#!/usr/bin/env python3
"""Generate sessionStorage-based FA scrape CDP snippets (one page per navigate)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CANDIDATES = ROOT / "artifacts" / "intake" / ".pipeline" / "fixed-assets-mi-candidates.json"
OUT_DIR = ROOT / "artifacts" / "intake" / ".pipeline"

SCRAPE_ONE = r"""
(function () {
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

  const entries = JSON.parse(sessionStorage.getItem("__faEntries") || "[]");
  const verifiedMi = new URL(location.href).searchParams.get("mi");
  const row =
    entries.find((e) => e.mi === verifiedMi) ||
    ({ group: "?", menu: document.title.replace(" -- Finance and Operations", ""), mi: verifiedMi });
  const store = JSON.parse(sessionStorage.getItem("__faProcessMap") || "{}");
  if (store[verifiedMi]) {
    return { skipped: true, mi: verifiedMi, total: Object.keys(store).length };
  }
  const actionPane = collectActionPane();
  const pageCaption = document.title.replace(" -- Finance and Operations", "");
  const processes = classify(actionPane, pageCaption);
  store[verifiedMi] = {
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
  };
  sessionStorage.setItem("__faProcessMap", JSON.stringify(store));
  return { skipped: false, mi: verifiedMi, miMatch: row.mi === verifiedMi, total: Object.keys(store).length };
})()
"""


def main() -> None:
    entries = json.loads(CANDIDATES.read_text(encoding="utf-8"))
    init = (
        "(function(){ const e = "
        + json.dumps(entries, ensure_ascii=False)
        + "; sessionStorage.setItem('__faEntries', JSON.stringify(e));"
        "sessionStorage.setItem('__faProcessMap','{}');"
        "return {initialized:true, count:e.length}; })()"
    )
    (OUT_DIR / "fa-session-init.eval.txt").write_text(init, encoding="utf-8")
    (OUT_DIR / "fa-session-scrape-one.eval.txt").write_text(SCRAPE_ONE.strip(), encoding="utf-8")
    install = (
        SCRAPE_ONE.strip()
        .replace("(function () {", "window.__faScrapePage = function () {", 1)
        .replace("})()", "};")
    )
    (OUT_DIR / "fa-session-install-scrape.eval.txt").write_text(install, encoding="utf-8")
    (OUT_DIR / "fa-session-scrape-invoke.eval.txt").write_text(
        "window.__faScrapePage()", encoding="utf-8"
    )
    export = "Object.values(JSON.parse(sessionStorage.getItem('__faProcessMap')||'{}'))"
    (OUT_DIR / "fa-session-export.eval.txt").write_text(export, encoding="utf-8")
    chunk_size = 19
    parts: list[str] = []
    for i in range(0, len(entries), chunk_size):
        chunk = entries[i : i + chunk_size]
        if i == 0:
            parts.append(
                "(function(){ window.__faEntryParts = ["
                + json.dumps(chunk, ensure_ascii=False)
                + "]; return window.__faEntryParts[0].length; })()"
            )
        else:
            parts.append(
                "(function(){ window.__faEntryParts.push("
                + json.dumps(chunk, ensure_ascii=False)
                + "); return window.__faEntryParts.flat().length; })()"
            )
    parts.append(
        "(function(){ const e = window.__faEntryParts.flat(); sessionStorage.setItem('__faEntries', JSON.stringify(e)); sessionStorage.setItem('__faProcessMap','{}'); return {count:e.length}; })()"
    )
    for pi, part in enumerate(parts):
        (OUT_DIR / f"fa-session-init-part-{pi}.eval.txt").write_text(part, encoding="utf-8")
    urls = [
        f"https://heartstreamworkshop.operations.dynamics.com/?cmp=HSUS&mi={e['mi']}"
        for e in entries
    ]
    (OUT_DIR / "fa-session-urls.json").write_text(json.dumps(urls, indent=2), encoding="utf-8")
    print("entries", len(entries), "init", len(init), "scrape", len(SCRAPE_ONE))


if __name__ == "__main__":
    main()
