---
name: Ask blockers before cases
overview: Change `/generate-test-cases-from-user-stories` so every question that prevents full click-level steps is asked and answered or waived before case JSON or a workbook is written. After those answers, cases use recipe steps, a confirmed click path, or a sitemap page the story or answer names.
todos:
  - id: gate-script
    content: Make full-step gaps withhold generation in cursor_tc_requirement_layer.py; keep missing FDD and missing exception non-blocking
    status: pending
  - id: preauthor-clickpath
    content: Add a pre-author recipe and sitemap check that opens blocking click-path questions before case JSON
    status: pending
  - id: author-from-answers
    content: Author full steps from recipe match, confirmed click path, or named sitemap page; waived facts stay blocked shells
    status: pending
  - id: contract-parity
    content: Update command, rules, agents, skills, rulebook, and protocol in .cursor and .claude
    status: pending
  - id: tests
    content: Update requirement-layer tests and add pre-author plus answered-path coverage; run parity check
    status: pending
isProject: true
---

# Ask full-step blockers before test-case generation

## Decisions already taken

- Stop Act for every question that prevents full click-level steps: roles, unsettled scope such as Budgeting, unsettled lists such as KPIs, missing report or click path, SDD conflicts, and similar tester-execution gaps.
- Missing FDD and missing exception text stay non-blocking. They do not stop generation.
- After answers, write full steps from a matching OOB recipe, the operator's confirmed click path, or a sitemap page the story or answer names. Do not invent a page the sources and answers do not name. Do not map Management P&L to Trial balance unless the answer names Trial balance.
- A waive stores no rule. That case may stay a blocked shell. Answered cases get full steps. Provenance still forbids filling a waived fact.
- `DQ-TC-APPROVAL-001` stays after the workbook. It is not part of this pre-generation gate.

## Current gate

[`scripts/cursor_tc_requirement_layer.py`](scripts/cursor_tc_requirement_layer.py) `generation_blocked()` stops only for an open contradiction or `withholds_workbook`. `_gap()` sets `blocking` and `withholds_workbook` only when `kind == "contradiction"`. Tester-execution gaps stay open and non-blocking, and [`scripts/test_cursor_tc_requirement_layer.py`](scripts/test_cursor_tc_requirement_layer.py) currently asserts that.

On US-103823, GAP-001 was asked and waived. Budgeting scope, KPI list, missing click paths, and the SDD Budgeting conflict were raised later by the extractor as non-blocking rows, after blocked shells were written.

```mermaid
flowchart TD
  extract[ExtractStories] --> prepare[PrepareGaps]
  prepare --> precheck[PreAuthorRecipeAndSitemapCheck]
  precheck --> ask[AskFullStepBlockers]
  ask -->|"any open"| stop[StopNoCaseJson]
  ask -->|"answered or waived"| author[AuthorFullStepCases]
  author --> workbook[WriteWorkbook]
  workbook --> approval[DQ-TC-APPROVAL-001]
```

## Gate change

In [`scripts/cursor_tc_requirement_layer.py`](scripts/cursor_tc_requirement_layer.py):

- Mark full-step gaps `blocking: true` and `withholds_workbook: true`: `missing_security`, missing definition/condition/validation, tester-execution lists and rules, unsettled `when ... in scope` branches, example-only agreed lists, and source conflicts.
- Keep `design_document_missing_fdd` and missing exception evidence non-blocking.
- Make `generation_blocked()` true while any open gap has `withholds_workbook: true`.
- `prepare` and `generation-gate` exit 2 until those rows are answered or waived.
- `dq_items_for_gaps()` already writes blocking gap rows. After this change those full-step gaps appear as `DQ-TC-GAP-###` before Act.

Add a pre-author check, run after application profile and recipe-library selection and before case JSON:

- For each planned story action, match the selected recipe library.
- If no recipe matches, ask which confirmed click path or sitemap page the tester should use. Do not pick Trial balance, Financial reporting, or Power BI from sitemap labels the story does not name.
- If the story or a later answer names a sitemap page, record that page. Do not ask again for the same action.
- Write those click-path rows to the open DQ register as blocking `oob_recipe_missing` or `uncited_term` before authoring.

## Authoring after the gate

Update authoring so answered clarifications become steps:

- Matching recipe: expand that recipe's clicks, as today.
- Operator answer names a click path: write one step per named click, cite `CQ`.
- Story or answer names a sitemap page: Step 1 uses that sitemap label from [`fno-sitemap-map`](.cursor/skills/fno-sitemap-map/SKILL.md) or [`crm-sitemap-map`](.cursor/skills/crm-sitemap-map/SKILL.md).
- Waived click path, role, KPI list, or Budgeting scope: blocked shell for that case only. Do not invent the missing fact.
- Answered role: write that role in Security Role. Waived role: keep `Not Confirmed`.

Blocked shells remain only for waived or still-unsettled cases. They are no longer the default for an unanswered full-step gap, because generation does not start while that gap is open.

## Contract files to update

Keep Cursor and Claude copies aligned, then run `python scripts/tool_asset_parity.py check`.

- Command: [`.cursor/commands/generate-test-cases-from-user-stories.md`](.cursor/commands/generate-test-cases-from-user-stories.md) and [`.claude/commands/generate-test-cases-from-user-stories.md`](.claude/commands/generate-test-cases-from-user-stories.md). Replace "implied unsettled branch is a blocked shell and does not stop the other cases" with the pre-generation stop. Keep approval after the workbook.
- Rules: [`.cursor/rules/07-testing-and-quality.mdc`](.cursor/rules/07-testing-and-quality.mdc), [`.cursor/rules/09-agent-orchestration.mdc`](.cursor/rules/09-agent-orchestration.mdc), [`.cursor/rules/11-intake-planning-governance.mdc`](.cursor/rules/11-intake-planning-governance.mdc), [`.cursor/rules/22-behavior-provenance-and-anti-invention.mdc`](.cursor/rules/22-behavior-provenance-and-anti-invention.mdc), plus the `.claude/rules/` twins and root always-on copies that repeat the blocked-shell rule.
- Agents and skills: [`.cursor/agents/test-agent.md`](.cursor/agents/test-agent.md), [`.cursor/agents/orchestrator-agent.md`](.cursor/agents/orchestrator-agent.md), [`.cursor/skills/msd-test-cases-from-user-stories/SKILL.md`](.cursor/skills/msd-test-cases-from-user-stories/SKILL.md), [`.cursor/skills/d365-functional-test-cases/SKILL.md`](.cursor/skills/d365-functional-test-cases/SKILL.md), [`.cursor/subagents/requirement-gap-analyzer.md`](.cursor/subagents/requirement-gap-analyzer.md), [`.cursor/subagents/msd-test-case-user-story-author.md`](.cursor/subagents/msd-test-case-user-story-author.md), [`.cursor/subagents/msd-test-case-extractor.md`](.cursor/subagents/msd-test-case-extractor.md), and the `.claude` twins.
- Rulebook: [`docs/intake/msd-test-case-rulebook.yaml`](docs/intake/msd-test-case-rulebook.yaml) case-model text that currently says an unsettled branch writes a blocked shell and does not withhold the other cases.
- Protocol: [`.cursor/templates/plan-as-input-protocol.md`](.cursor/templates/plan-as-input-protocol.md) so `requirement_gap` on this command withholds Act, matching the new gate. Missing FDD and missing exception stay continue-and-record.

## Tests

- Update [`scripts/test_cursor_tc_requirement_layer.py`](scripts/test_cursor_tc_requirement_layer.py): tester-execution gaps now `blocking` and `withholds_workbook`; `prepare` / `generation-gate` exit 2 while they are open; missing FDD stays non-blocking; contradiction still stops.
- Add a pre-author click-path test: unmatched recipe opens a blocking question and writes no case JSON.
- Add an answered-path test: a confirmed sitemap page or click path produces numbered full steps, not `To be confirmed`.
- Keep waive behavior: waived gap stores no rule; that case may remain blocked.
- Run `python scripts/test_cursor_tc_requirement_layer.py`, `python scripts/test_oob_recipes.py`, and `python scripts/tool_asset_parity.py check`.

## Out of scope for this change

- Do not regenerate the current US-103823 workbook in this factory change. After the contract lands, a new `/generate-test-cases-from-user-stories` run on that story will stop and ask the full-step questions first.
- Do not treat the team workbook [`2026-12-22_TestCases_US-103823_Monitor financial performance.xlsx`](2026-12-22_TestCases_US-103823_Monitor%20financial%20performance.xlsx) as a source. Trial balance, period-close, and negative posting steps still need an operator answer or a cited source.
- Do not change `/generate-user-stories-from-transcript`, Playwright execution, or `/create-test-data`.
