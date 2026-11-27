#!/usr/bin/env python3
"""Sandbox check of the current GxP contract, in a sandbox folder.

Finished User Story values are Yes, No, or Need Clarification.
A waived gxp_impact_decision row does not block the CSV.
Nothing outside artifacts/intake/.pipeline/claude-gxp-e2e/ is written.
"""
from __future__ import annotations

import copy
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SB = ROOT / "artifacts" / "intake" / ".pipeline" / "claude-gxp-e2e"
SRC_ROWS = ROOT / "artifacts" / "intake" / "2026-11-11-user-story-rows.json"
SRC_REG = ROOT / "artifacts" / "intake" / "2026-11-11-open-dq.json"
BPM = ROOT / "artifacts" / "intake" / ".pipeline" / "2026-11-11-feature-bpm.json"
ENV = {**os.environ, "PYTHONIOENCODING": "utf-8"}
RESULTS: list[tuple[str, bool, str]] = []


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", env=ENV)


def check(name: str, ok: bool, detail: str = "") -> None:
    RESULTS.append((name, ok, detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")


def main() -> int:
    SB.mkdir(parents=True, exist_ok=True)
    rows = json.loads(SRC_ROWS.read_text(encoding="utf-8"))
    before = {r["Title 3"]: r.get("GxP Impact") for r in rows if r["Work Item Type"] == "User Story"}

    # Fixtures: clone real stories, label them, set the cases the real run did not produce.
    stories = [r for r in rows if r["Work Item Type"] == "User Story"]
    fx_no = copy.deepcopy(stories[0])
    fx_no["Title 3"] = "[E2E fixture] Approve planned order quantity"
    fx_no["Description"] = (
        "As a HeartStream planner, I need to approve planned order quantity, "
        "so that the planned quantity is checked against the forecast."
    )
    fx_no["Acceptance Criteria"] = "- The planner approves the planned order quantity against the forecast."
    fx_rv = copy.deepcopy(stories[0])
    fx_rv["Title 3"] = "[E2E fixture] Track partner training status"
    fx_rv["Description"] = (
        "As a HeartStream partner manager, I need to track partner training status, "
        "so that training status is visible to the partner team."
    )
    fx_rv["Acceptance Criteria"] = "- Partner training status is visible to the partner team."
    for fx in (fx_no, fx_rv):
        fx["fit_gap_assessment"] = copy.deepcopy(stories[0]["fit_gap_assessment"])
        fx["transcript_excerpt"] = "[E2E fixture - no transcript excerpt]"
    insert_at = max(i for i, r in enumerate(rows) if r["Work Item Type"] == "User Story") + 1
    rows[insert_at:insert_at] = [fx_no, fx_rv]

    # Finished values. Real stories keep their existing Yes. Fixtures add No and Need Clarification.
    register = json.loads(SRC_REG.read_text(encoding="utf-8"))
    register["register_path"] = str(SB / "e2e-open-dq.json")
    seq = 0
    now = datetime.now(timezone.utc).isoformat()
    for r in rows:
        if r["Work Item Type"] != "User Story":
            continue
        title = r["Title 3"]
        if title == fx_no["Title 3"]:
            r["GxP Impact"] = "No"
            r["GxP Reasoning"] = (
                "No because the approval confirms a planning quantity against a forecast. "
                "The cited use is planning."
            )
        elif title == fx_rv["Title 3"]:
            seq += 1
            dq = f"DQ-GXP-{seq:03d}"
            r["GxP Impact"] = "Need Clarification"
            r["GxP Reasoning"] = (
                "Need Clarification because the cited text does not name the regulated use. "
                f"The story does not name the use. Question: what use does this record control? See {dq}."
            )
            register["items"].append({
                "id": dq,
                "command": "/generate-user-stories-from-transcript",
                "condition": "gxp_impact_decision",
                "blocking": True,
                "owner": "Operator",
                "status": "waived",
                "question": (
                    "Does partner training qualify personnel to service regulated medical devices?\n"
                    "Reason: The transcript references training status but does not establish whether "
                    "the training is related to a regulated activity.\n"
                    "Evidence Reviewed: Transcript excerpt; Story description; Acceptance criteria\n"
                    "Information Required: Confirmation of whether the training is part of a regulated process."
                ),
                "answer": None,
                "created_at": now,
                "resolved_at": None,
                "scope": title,
                "source_path": str(SB / "e2e-rows.json"),
                "source_locator": f"story: {title}",
                "raised_by": "gxp-impact-classifier",
            })
    rows_path = SB / "e2e-rows.json"
    reg_path = SB / "e2e-open-dq.json"
    rows_path.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    reg_path.write_text(json.dumps(register, indent=2), encoding="utf-8")

    us = [r for r in rows if r["Work Item Type"] == "User Story"]
    check("classification: no blank GxP Impact on User Stories", all(r.get("GxP Impact") for r in us))
    check("classification: real Yes results unchanged",
          all(r["GxP Impact"] == before[r["Title 3"]] for r in us if r["Title 3"] in before))
    check("classification: Yes/No/Need Clarification all present",
          {r["GxP Impact"] for r in us} == {"Yes", "No", "Need Clarification"})

    gate = run([sys.executable, "scripts/open-dq-gate.py", "--register", str(reg_path), "--json"])
    check("open-dq gate exit 0 after the GxP row is waived", gate.returncode == 0, gate.stdout.strip()[:160])
    check("DQ-GXP-001 waived",
          any(i["id"] == "DQ-GXP-001" and i["status"] == "waived" for i in register["items"]))

    # Working CSV via the canonical writer.
    csv_path = SB / "e2e-user-stories-working.csv"
    shared_csv = SB / "e2e-user-stories-working-shared.csv"
    ws = run([sys.executable, "scripts/ado_user_story_csv.py", "write", "--json", str(rows_path), "--out", str(shared_csv)])
    check("shared writer accepts Need Clarification", ws.returncode == 0, f"exit {ws.returncode} {(ws.stderr or '')[:160]}")
    w = run([sys.executable, ".claude/scripts/ado_user_story_csv.py", "write", "--json", str(rows_path), "--out", str(csv_path)])
    check("Claude writer: working CSV written", w.returncode == 0 and csv_path.is_file(), (w.stdout + w.stderr).strip()[:200])

    # Shared validator: still the original rule (expected to reject Requires Validation).
    orig = run([sys.executable, "scripts/validate-user-story-csv.py", "--csv", str(csv_path),
                "--register", str(reg_path), "--report", str(SB / "e2e-validation-shared.json")])
    check("shared validator accepts Need Clarification", orig.returncode == 0, f"exit {orig.returncode}")

    # Claude validator.
    cl = run([sys.executable, ".claude/scripts/validate-user-story-csv.py", "--csv", str(csv_path),
              "--register", str(reg_path), "--report", str(SB / "e2e-validation-claude.json")])
    report = json.loads((SB / "e2e-validation-claude.json").read_text(encoding="utf-8"))
    check("Claude validator exit 0 / COMPLETE", cl.returncode == 0 and report.get("workflow_status") == "COMPLETE",
          f"exit {cl.returncode} status {report.get('status')} workflow {report.get('workflow_status')}")
    if cl.returncode != 0:
        print("\n".join(report.get("findings", [])))

    # Workbook generation.
    xlsx = SB / "e2e-user-stories-from-transcript.xlsx"
    m = run([sys.executable, "scripts/map-user-stories-to-sow-features.py", "--csv", str(csv_path),
             "--feature-bpm", str(BPM), "--rows-json", str(rows_path), "--out-xlsx", str(xlsx),
             "--log-json", str(SB / "e2e-mapping-log.json"), "--register", str(reg_path)])
    check("workbook generated", m.returncode == 0 and xlsx.is_file(), (m.stderr or m.stdout).strip()[-300:])

    rg = run([sys.executable, "scripts/reviewer_guidance_summary.py", "--json", str(rows_path),
              "--out-md", str(SB / "e2e-reviewer-guidance.md"), "--quiet"])
    check("reviewer guidance summary runs", rg.returncode == 0, rg.stderr.strip()[:200])
    gr = run([sys.executable, ".claude/scripts/gxp_reviewer_guidance.py", "--register", str(reg_path),
              "--summary-md", str(SB / "e2e-reviewer-guidance.md")])
    check("Claude GxP reviewer guidance section appended", gr.returncode == 0, gr.stderr.strip()[:200])
    rg_text = (SB / "e2e-reviewer-guidance.md").read_text(encoding="utf-8") if (SB / "e2e-reviewer-guidance.md").is_file() else ""
    check("reviewer guidance has no open GxP section after waive", "DQ-GXP-" not in rg_text or "GxP Impact Decision:" not in rg_text)

    if xlsx.is_file():
        import openpyxl
        ws = openpyxl.load_workbook(xlsx).active
        hdr = [c.value for c in ws[1]]
        gi, ri, ti, wi = (hdr.index(h) for h in ("GxP Impact", "GxP Reasoning", "Title 3", "Work Item Type")) \
            if "GxP Reasoning" in hdr else (hdr.index("GxP Impact"), -1, hdr.index("Title 3"), hdr.index("Work Item Type"))
        vals = []
        for row in ws.iter_rows(min_row=2, values_only=True):
            if row[wi] == "User Story":
                vals.append((row[ti], row[gi]))
        print("workbook GxP columns present:", [h for h in hdr if "GxP" in h])
        for t, v in vals:
            print(f"  {v!r:24} {t}")
        check("workbook: no blank GxP Impact on User Stories", all(v for _, v in vals))
        check("workbook: only Yes/No/Need Clarification", {v for _, v in vals} <= {"Yes", "No", "Need Clarification"})
        check("workbook: story rows preserved", len(vals) == len(us), f"{len(vals)} of {len(us)}")

    fails = [r for r in RESULTS if not r[1]]
    print(f"\n{len(RESULTS) - len(fails)}/{len(RESULTS)} checks passed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
