"""Print whether source phrases occur. Not a story author."""
from pathlib import Path

root = Path(__file__).resolve().parents[3]
transcript = (root / "Combined Workshops_ Customer Service - RMA Gong transcript_11-09-2026.txt").read_text(encoding="utf-8")
minutes = (root / "artifacts/intake/.pipeline/2026-11-11-mom.txt").read_text(encoding="utf-8")
needles = [
    "DHL will generate all the RMAs",
    "do not generate RMAs",
    "everything we do is a replacement",
    "pads and batteries back",
    "BLS products will contact",
    "still go via the service partner",
    "inward portal",
    "want to see everything",
    "case has to remain open",
    "pro business cases",
    "don't have a claims department",
    "labor which is claimed",
    "no replacement in post warranty",
    "normal service line",
    "date of shipment",
    "not going to be tracking",
    "tie that battery to a particular customer",
    "any difference",
    "look at the entitlements",
    "sent free of charge",
    "parts are covered",
    "service line",
    "Day 2 DHL generates",
    "warranty resolution is by replacement",
    "not a replacement portal",
    "visible beyond DHL",
    "stay open until",
    "no separate claims process",
    "treated the same as devices under warranty",
    "same globally",
    "valuable non-consumable",
    "Veeva",
]
out = Path(__file__).with_name("2026-11-11-spans.txt")
lines = []
for label, text in (("T", transcript), ("M", minutes)):
    for needle in needles:
        index = text.lower().find(needle.lower())
        if index < 0:
            continue
        start = max(0, index - 80)
        end = min(len(text), index + len(needle) + 220)
        lines.append(f"== {label} {needle}\n{text[start:end]}\n")
out.write_text("\n".join(lines), encoding="utf-8")
print(out, "chars", out.stat().st_size)
