# HeartStream workshop factory

This checkout writes workshop Excel, CSV, HTML, and JSON. It does not generate product code. Do not assume a vendor, warehouse, optical, AS400, or HIPAA domain.

Catalog on disk: **orchestrator-agent** plus four primaries in `.claude/agents/`. Specialists in that same folder are not peer primaries.

## Execution

The main session runs each public command. Read `.claude/agents/orchestrator-agent.md` and the named primary as procedure. Do not invoke a primary via the Agent tool. Spawn specialists from `.claude/agents/<name>.md` by explicit name.

Operator map: `.claude/PIPELINE.md`. Config: `.claude/config.yaml`. Protocol: `.claude/templates/plan-as-input-protocol.md`.

Public commands:

```
/generate-user-stories-from-transcript
/generate-test-cases-from-user-stories
/evaluate-user-stories
/execute-test-steps-playwright
/create-test-data
```

Route any other slash command as absent and name one of these five.

## Gates that stay in force

- Provenance over invention. A missing business fact is an Open DQ. Do not fill it.
- On `/generate-user-stories-from-transcript`, an open blocking DQ stops Act, except `gxp_impact_decision`. That row is opened by `scripts/gxp_impact_gate.py` after User Story Type. It does not undo extraction. It stops the working CSV, the INVEST scorecard, mapping, and the Excel until the operator answers Yes, No, or waive. Waive stores Need Clarification. The agent cannot record that answer. Show those questions separately from Clarification.
- The Feature catalog for that command is the slide 2 feature BPM file. A missing table is blocking `missing_catalog`. Do not fall back to `SOW.json`, `epic.json`, or `feature.json`.
- `/generate-test-cases-from-user-stories` plans one scenario per user story and one case per stated branch. It reads requirement gaps before authoring and writes a traceability workbook beside the Test Cases sheet. An open full-step gap, including a source contradiction, an unsettled branch, a missing role, an unsettled list, or a missing click path, stops the case JSON. Missing FDD and missing exception text stay non-blocking. After a waive, that case may remain a blocked shell. Do not group by Feature, match a canonical flow, or fail a case for a step floor. This command does not author `TS` or `PS` rows. `DQ-TC-LINK-001` opens only when a case has no User Story id. A missing parent Feature id does not block. Upload waits for `DQ-TC-APPROVAL-001` answered Approve or waived.
- Public outputs: finished workbooks in `Sprints/Sprint_1/<feature>/`. Working files stay in `artifacts/intake/user_stories/`, `artifacts/intake/test_cases/<input-stem>/`, `artifacts/intake/test_data/<input-stem>/`, and `artifacts/intake/execution_results/`.
- `/create-test-data` writes shared prerequisite records once in the feature folder and execution-only `test-data.md` in each case folder under the user story id. It does not open the browser. An existing file stops for **new** versus **overwrite**.
- An existing public output path stops for **new** versus **overwrite**. Intake-safety exit 2 stops. Exit 1 stops until redaction or a dated waiver.
- Agents cannot answer or waive a blocking DQ.

## Hooks

`.claude/settings.json` wires scaffold, workflow metrics, verify-artifacts, secret-guard, scope-guard, and provenance-guard. Do not remove those guards.

## Always-on rules

@.claude/rules/00-global-governance.md
@.claude/rules/01-project-context.md
@.claude/rules/02-security-and-compliance.md
@.claude/rules/07-testing-and-quality.md
@.claude/rules/09-agent-orchestration.md
@.claude/rules/10-audit-trail.md
@.claude/rules/11-intake-planning-governance.md
@.claude/rules/22-behavior-provenance-and-anti-invention.md
@.claude/rules/30-production-fix-governance.md
@.claude/rules/32-catalog-only-work-item-mapping.md
