"""Legacy PMA-only rebuild — prefer reconcile_mapping_gaps_all_closures_2026_11_16.py."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    reconcile = ROOT / "scripts" / "reconcile_mapping_gaps_all_closures_2026_11_16.py"
    if reconcile.is_file():
        subprocess.check_call([sys.executable, str(reconcile)])
        return

    from openpyxl import Workbook

    DUMP = ROOT / "artifacts" / "intake" / "_gap_dump.txt"
    OUT = ROOT / "artifacts" / "intake" / "mapping-gaps.xlsx"
    rows: list[tuple[str, str, str]] = []
    text = DUMP.read_text(encoding="utf-16")
    for line in text.splitlines():
        if not line or line.startswith("===") or line.startswith("Application|"):
            continue
        parts = line.split("|", 2)
        if len(parts) < 3:
            continue
        app, mod, why = parts
        if "Project contract New and funding (FNO TC002)" in mod:
            continue
        if "Project contract funding warning (FNO TC013)" in mod:
            continue
        if "Project quotation New and workflow (FNO TC001)" in mod:
            why = (
                "Create quotation slide-in (Customer, General, Delivery, Administration, Template) "
                "opened gap-closure pass 6; draft quotation id on form. Lines, workflow, and Send not opened."
            )
        if "Project Manage Expense Item Fee journals" in mod:
            why = (
                "Flyout mi verified pass 5. Gap-closure pass 6: HSUS-000011 Manage Expense opens "
                "LedgerjournalTable7. Manage Item and Fee not re-toured pass 6; Hour via Manage pass 5."
            )
        rows.append((app, mod, why))

    wb = Workbook()
    ws = wb.active
    ws.title = "Mapping gaps"
    ws.append(("Application", "Module/ Functionality", "Why It can't be mapped"))
    for row in rows:
        ws.append(row)
    wb.save(OUT)

    pma = sum(1 for _, mod, _ in rows if "Project management and accounting" in mod)
    print(f"total_rows={len(rows)}")
    print(f"pma_rows={pma}")


if __name__ == "__main__":
    main()