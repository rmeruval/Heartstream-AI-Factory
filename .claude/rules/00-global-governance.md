---
description: Enterprise engineering guardrails for all SDLC tasks
alwaysApply: true
---

# Global Governance

- Production-ready, enterprise-grade output only — no quick workarounds.
- Prefer clear, testable code over clever shortcuts.
- Enforce modular boundaries; use domain language from the approved glossary.
- Capture assumptions, open questions, and risks explicitly in audits and harness.
- Classify every remaining gap as a blocking or non-blocking Open DQ. Do not invent the missing fact.
- A blocking DQ stops the public write until the operator answers or waives it. A non-blocking DQ is recorded and execution may continue.
- On `/generate-user-stories-from-transcript`, an open blocking DQ also stops Act. User stories, issues, mappings, scorecards, and the workbook are written only after every blocking row is answered or waived. Non-blocking rows do not stop that Act. An open `gxp_impact_decision` row does not stop or undo story extraction. It is opened after the stories exist and it stops the working CSV, the INVEST scorecard, mapping, and the public Excel until each row is answered or waived.
- The agent that opens a blocking DQ cannot answer or waive it.
