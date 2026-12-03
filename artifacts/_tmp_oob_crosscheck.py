import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path("scripts").resolve()))
from oob_recipes import load_recipes, ORDINARY_STEPS, _norm

recipes = load_recipes()
mine = [r for r in recipes if r.get("_file") == "cs-C07-copilot-summaries.yaml"]
others = [r for r in recipes if r.get("_file") != "cs-C07-copilot-summaries.yaml"]
mine_ids = {r["id"] for r in mine}
print("mine", len(mine))
all_steps = []
for r in recipes:
    for i, s in enumerate(r.get("steps") or [], 1):
        all_steps.append((r["id"], i, str(s.get("action") or "")))

print("--- my trigger hits a step ---")
for r in mine:
    for pat in r.get("triggers") or []:
        rx = re.compile(pat)
        for oid, i, action in all_steps:
            if rx.search(action):
                print("HIT", r["id"], pat, "->", oid, i, action)
        for ordinary in ORDINARY_STEPS:
            if rx.search(ordinary):
                print("ORDINARY", r["id"], pat, "->", ordinary)

print("--- sibling trigger hits my step ---")
my_steps = [
    (r["id"], i, str(s.get("action") or ""))
    for r in mine
    for i, s in enumerate(r.get("steps") or [], 1)
]
for r in others:
    for pat in r.get("triggers") or []:
        try:
            rx = re.compile(str(pat))
        except re.error:
            continue
        for oid, i, action in my_steps:
            if rx.search(action):
                print("SIB", r["id"], pat, "->", oid, i, action)

print("--- multi-match sample sentences ---")
samples = [
    "Visualize data as a bar chart.",
    "Visualize this view.",
    "Select Visualize.",
    "Visualize customer service grid data in a chart.",
    "Open the customer service chart pane.",
    "See full summary.",
    "Select See full summary.",
    "Open the row summary from the view.",
    "Refresh the row summary on the form.",
    "Open the customer service row summary.",
    "Refresh the customer service row summary.",
    "Draft an email with Copilot.",
    "Draft an email.",
    "Write an email with Copilot.",
    "Import data.",
    "Import historical data.",
    "Import the data.",
    "Select Save.",
    "Select New.",
    "Open the chart visualization pane.",
    "Save the AI chart from the chart pane.",
    "Save the customer service chart.",
    "Delete the saved chart.",
    "Delete the customer service chart.",
    "Drill into the chart.",
    "Drill into the copilot chart.",
    "Drill into the customer service chart.",
    "Resolve the case.",
    "Create an email.",
    "Create an opportunity email.",
    "Show more related records.",
    "Propose a new knowledge article for the case.",
]
for text in samples:
    hits = []
    for r in recipes:
        own = {_norm(s.get("action")) for s in (r.get("steps") or []) if isinstance(s, dict)}
        if _norm(text) in own:
            continue
        for pat in r.get("triggers") or []:
            if re.search(str(pat), text):
                hits.append(r["id"])
                break
    if len(hits) > 1 or any(h in mine_ids for h in hits):
        print(text, "->", hits)
