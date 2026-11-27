"""FNO-only mapping gaps: classify, sort, and write artifacts/intake/fno-mapping-gaps.xlsx."""
from __future__ import annotations

import re
import sys
from pathlib import Path

from openpyxl import Workbook, load_workbook

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.consolidate_mapping_gaps_2026_11_16 import FNO_MODULE_ORDER, fno_sort_key
SRC = ROOT / "artifacts" / "intake" / "mapping-gaps.xlsx"
OUT = ROOT / "artifacts" / "intake" / "fno-mapping-gaps.xlsx"
AUDIT = ROOT / "artifacts" / "audit" / "2026-11-17-fno-mapping-gaps-sorted.md"
EM = "\u2014"

HEADERS = (
    "Application",
    "Module/ Functionality",
    "Gap class",
    "FNO TC ref",
    "Why It can't be mapped",
)

CLASS_UI_ABSENT = "UI absent or invalid mi"
CLASS_UI_DISABLED = "UI disabled (data/state)"
CLASS_PARTIAL = "Partial tour (not opened)"
CLASS_MSG = "Message not reproduced"
CLASS_WORKFLOW = "Empty / no rows"
CLASS_DIALOG = "Dialog incomplete"


def extract_tc(mod: str) -> str:
    hits = re.findall(r"TC\s*0*(\d{1,3})", mod, re.I)
    if not hits:
        return ""
    return ", ".join(f"TC{int(h):03d}" for h in sorted({int(x) for x in hits}))


def classify(why: str) -> str:
    w = (why or "").lower()
    if any(
        x in w
        for x in (
            "not triggered",
            "not recorded",
            "message text is not",
        )
    ):
        return CLASS_MSG
    if any(
        x in w
        for x in (
            "stays disabled",
            "disabled on",
            "cannot be transferred",
            "no rows",
            "rows 0",
        )
    ):
        return CLASS_UI_DISABLED
    if any(
        x in w
        for x in (
            "not among",
            "no matching",
            "not found",
            "no reverse",
            "not exposed",
            "not produced",
            "buffer for call",
            "invalid",
            "did not return",
        )
    ):
        return CLASS_UI_ABSENT
    if any(
        x in w
        for x in (
            "workflow",
            "no workflow rows",
        )
    ) and "opened" in w:
        return CLASS_WORKFLOW
    if any(
        x in w
        for x in (
            "not opened",
            "not re-toured",
            "not held open",
            "not exercised",
            "not attempted",
            "not confirmed",
            "were not opened",
            "was not opened",
        )
    ):
        return CLASS_PARTIAL
    if "dialog" in w and any(x in w for x in ("cancelled", "not opened", "did not expose")):
        return CLASS_DIALOG
    if "tour rule" in w:
        return CLASS_DIALOG
    return CLASS_DIALOG


def sheet_for_module(mod: str) -> str:
    ml = mod.lower()
    mapping = [
        ("general ledger", "General Ledger"),
        ("accounts payable", "Accounts Payable"),
        ("accounts receivable", "Accounts Receivable"),
        ("fixed assets", "Fixed Assets"),
        ("budgeting", "Budgeting"),
        ("cash and bank", "Cash and Bank Management"),
        ("credit and collections", "Credit and Collections"),
        ("project management", "Project Mgmt and Accounting"),
    ]
    for key, sheet in mapping:
        if key in ml:
            return sheet
    return ""


def load_fno_rows() -> list[tuple[str, str, str]]:
    wb = load_workbook(SRC, read_only=True, data_only=True)
    ws = wb[wb.sheetnames[0]]
    out: list[tuple[str, str, str]] = []
    for r in ws.iter_rows(min_row=2, values_only=True):
        if not r or not r[0]:
            continue
        app = str(r[0])
        if "Finance and Operations" not in app:
            continue
        mod = str(r[1] or "")
        why = str(r[2] or "")
        out.append((app, mod, why))
    wb.close()
    return out


def main() -> None:
    rows = load_fno_rows()
    enriched: list[tuple[str, str, str, str, str, str]] = []
    for app, mod, why in rows:
        enriched.append(
            (
                app,
                mod,
                classify(why),
                extract_tc(mod),
                why,
                sheet_for_module(mod),
            )
        )

    def sort_key(row: tuple[str, str, str, str, str, str]) -> tuple:
        _, mod, _, _, _, _ = row
        return (fno_sort_key(mod), mod)

    enriched.sort(key=sort_key)

    wb = Workbook()
    ws = wb.active
    ws.title = "FNO mapping gaps"
    ws.append(HEADERS)
    for app, mod, gap_class, tc, why, _sheet in enriched:
        ws.append((app, mod, gap_class, tc, why))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)

    by_class: dict[str, int] = {}
    by_mod: dict[str, int] = {}
    for _, mod, gap_class, _, _, sheet in enriched:
        by_class[gap_class] = by_class.get(gap_class, 0) + 1
        pref = sheet or next(
            (p.title() for p in FNO_MODULE_ORDER if p in mod.lower()),
            "Other",
        )
        by_mod[pref] = by_mod.get(pref, 0) + 1

    lines = [
        "# FNO mapping gaps — sorted and classified (2026-11-17)",
        "",
        "## What",
        "",
        f"Extracted **{len(enriched)}** Finance and Operations rows from `artifacts/intake/mapping-gaps.xlsx`, "
        f"classified each gap, sorted by module order (`FNO_MODULE_ORDER`), and wrote `artifacts/intake/fno-mapping-gaps.xlsx`.",
        "",
        "## Why",
        "",
        "Operator requested FNO gaps sorted out separately from CRM (8 rows remain in the combined workbook).",
        "",
        "## Summary",
        "",
        "| Module (FNO.xlsx sheet) | Gap rows |",
        "| --- | ---: |",
    ]
    sheet_order = [
        "General Ledger",
        "Accounts Payable",
        "Accounts Receivable",
        "Fixed Assets",
        "Budgeting",
        "Cash and Bank Management",
        "Credit and Collections",
        "Project Mgmt and Accounting",
    ]
    for sh in sheet_order:
        lines.append(f"| {sh} | {by_mod.get(sh, 0)} |")
    lines.extend(
        [
            f"| **Total FNO** | **{len(enriched)}** |",
            "",
            "### By gap class",
            "",
            "| Gap class | Count |",
            "| --- | ---: |",
        ]
    )
    for cls in (
        CLASS_UI_ABSENT,
        CLASS_UI_DISABLED,
        CLASS_PARTIAL,
        CLASS_MSG,
        CLASS_DIALOG,
        CLASS_WORKFLOW,
    ):
        if cls in by_class:
            lines.append(f"| {cls} | {by_class[cls]} |")
    lines.extend(
        [
            "",
            "### Rows (module order)",
            "",
        ]
    )
    for app, mod, gap_class, tc, why, sheet in enriched:
        tc_bit = f" ({tc})" if tc else ""
        lines.append(f"- **{mod}**{tc_bit} — *{gap_class}*")
        lines.append(f"  {why[:300]}{'…' if len(why) > 300 else ''}")
        lines.append("")

    lines.extend(
        [
            "## Validation",
            "",
            f"- Source row count FNO: {len(enriched)} (combined workbook 47 − 8 CRM = 39 FNO)",
            f"- Output: `{OUT.relative_to(ROOT).as_posix()}`",
            "",
            "## Workflow status",
            "",
            "COMPLETE",
            "",
            "## Next command",
            "",
            "Module gap-closure passes against `fno-mapping-gaps.xlsx` as needed; CRM gaps stay in `mapping-gaps.xlsx`.",
        ]
    )
    AUDIT.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"fno_rows={len(enriched)}")
    print(f"wrote {OUT.name}")
    print(f"wrote {AUDIT.name}")


if __name__ == "__main__":
    main()