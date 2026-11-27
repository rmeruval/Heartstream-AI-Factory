---
name: Stories and BS PS steps
overview: Story authoring already forbids Python story text and allows descriptive acceptance criteria. The remaining work writes BS then PS rows in each test case, and Playwright execution runs only those PS rows.
todos:
  - id: forbid-build-rows
    content: Forbid Python story authoring in the command, skill, agent, extractor, and rows template; delete the two build-rows.py files
    status: completed
  - id: relax-ac-contract
    content: Allow descriptive multi-point acceptance criteria in both rulebook copies and the authoring specs, with no invention beyond the inputs
    status: completed
  - id: audit
    content: Write the audit; leave quality scripts and the existing v2 workbook unchanged
    status: completed
  - id: rulebook-bands
    content: Set BS-then-PS numbering, BS-only floor, and BS-only coverage counts in the MSD rulebook and its template plus the rows JSON sample.
    status: pending
  - id: scripts-tests
    content: Update layout validation, coverage counts, coherence (BS01 and BS floor), ADO sort/label, and their tests.
    status: pending
  - id: agents
    content: Generation appends PS rows. Execute mode and the orchestrator route run PS rows only and do not author steps or run BS rows.
    status: pending
  - id: msd-subagents
    content: Update business-process-author, extractor, precondition-aligner, xlsx-writer, compliance-validator, and rulebook-author for BS-only authoring and BS01 alignment.
    status: pending
  - id: playwright-subagents
    content: Expander authors PS rows only during generation. Reader and validator on execute select PS rows and reject any BS row in the run set.
    status: pending
  - id: skills-commands
    content: Add generation phase 4c. Strip step creation from the execute command, skill, and rule 07 so the browser runs PS rows only.
    status: pending
isProject: false
---

# Stories, business steps, and Playwright steps

Two factory changes, one sequence. User stories are already agent-authored, with acceptance criteria as long as the sources. Test cases still need a `BS` band and then a `PS` band, and Playwright execution must run only the `PS` rows.

Do not regenerate the existing v2 user-story workbook. Do not push stories to Azure DevOps as part of the test-step work. Python still does not author story sentences. Python also does not author `BS` or `PS` sentence text. Scripts validate and write the workbook.

## Done: agent-authored stories

The next `/generate-user-stories-from-transcript` run has the extractor write titles, descriptions, and acceptance criteria into the rows JSON. Quality scripts stay. They do not choose the words.

Already applied:

- Prohibition in [.cursor/commands/generate-user-stories-from-transcript.md](.cursor/commands/generate-user-stories-from-transcript.md), [.cursor/skills/user-story-from-transcript/SKILL.md](.cursor/skills/user-story-from-transcript/SKILL.md), [.cursor/agents/business-analyst-agent.md](.cursor/agents/business-analyst-agent.md), [.cursor/subagents/transcript-story-extractor.md](.cursor/subagents/transcript-story-extractor.md), and [.cursor/templates/ado-user-story-rows-json-template.md](.cursor/templates/ado-user-story-rows-json-template.md). The agent writes `artifacts/intake/<date>-user-story-rows.json` directly. Do not create a Python file whose string literals are the title, description, or acceptance criteria.
- `scripts/ado_user_story_csv.py`, `scripts/validate-user-story-csv.py`, `scripts/validate-user-story-workshop-scope.py`, `scripts/validate-sow-coverage.py`, `scripts/validate-user-story-business-entity-scope.py`, and `scripts/map-user-stories-to-sow-features.py` still run after the JSON exists.
- The two pipeline `build-rows.py` files are removed. Validators, the CSV writer, and the mapper stay.
- Both user-story rulebook copies, the extractor, the skill, and the business-analyst mode allow each criterion to be one or several sentences. Every distinct point the story's sources state is written. There is no count cap. A point must be traceable to the transcript, corroborated minutes, or the in-scope pre-read. A pre-read-only or minutes-only need still does not become a new User Story.
- Format stays ASCII `- `, one bullet per line. Exact duplicate lines fail. The 24-character excerpt floor stays.
- Audit: `artifacts/audit/2026-10-17-user-story-agent-authoring-and-ac-depth.md`.

## Remaining: BS then PS

Test Case IDs stay `TC01-P01`. No new columns or sheets. `Step #` changes from integers `1..n` to two bands inside each case: `BS01`, `BS02`, … then `PS01`, `PS02`, …. Case-level cells (`Scenario ID`, `Business Process`, `Test Case Title`, `Test Type`, `Priority`, `Preconditions`) stay identical on every row of that case. `Test Case Title` remains the description. Each step keeps its own `Expected Result`.

One scenario per Feature group. One positive case per distinct actor, system, or outcome. One exception case per evidenced constraint. `min_steps_positive` counts `BS` rows only.

`BS` text comes from the story's descriptive acceptance criteria and the matched canonical flow. Each distinct cited point that is an action or check becomes a `BS` row. Do not shorten a stated point to keep the step list small, and do not add a step the story does not state.

`PS` rows are created only by `/generate-test-cases-from-user-stories`, and only when [.cursor/skills/crm-sitemap-map/SKILL.md](.cursor/skills/crm-sitemap-map/SKILL.md) has an opened sitemap for the thing the case acts on. No match means `BS` rows only and an Open DQ in the extraction notes. Do not invent a view, button, or account. `New`, `New Case`, and `Save` stay unclicked. `Application / ISV` stays the token the story cites. Hub names belong in the `PS` step text. `Comments`, `Actual Result`, and `Defect ID` stay empty at generation.

`/execute-test-steps-playwright` does not create steps. The workbook it receives already has both bands. The browser runs `PS01`, `PS02`, … only. It must not run `BS01`, `BS02`, … from that same case, and it must not fall back to `BS` rows when `PS` rows are missing.

```mermaid
flowchart TD
  sources[Transcript minutes preread] --> stories[Agent writes stories and AC]
  stories --> planE2E[business-process-author]
  planE2E --> extract[extractor writes BS rows]
  extract --> align[precondition-aligner on BS01]
  align --> ps[playwright-step-expander appends PS rows]
  ps --> write[xlsx-writer]
  write --> validate[compliance-validator]
  validate --> ado[ADO push BS then PS]
  workbook[Workbook with BS and PS] --> executeCmd[execute command]
  executeCmd --> psOnly[Run PS rows only]
  executeCmd -.->|never| bsSkip[Do not run BS rows]
```

### Contract

Update [docs/intake/msd-test-case-rulebook.yaml](docs/intake/msd-test-case-rulebook.yaml):

- `row_grain.rule`: `Step #` is `BS01..BSn` then `PS01..PSm` inside the case. `PS` may be absent. No gaps inside a band. Every `PS` row follows every `BS` row.
- `generation.steps.numbering`: replace `sequential_from_1_within_case` with that two-band rule.
- `business_process_e2e.min_steps_positive` and `precondition_step_coherence` refer to `BS01`, not Step 1. The floor does not count `PS` rows.
- `coverage_row.detailed_step_count` and `critical_step_count` count `BS` rows only. `PS` rows repeat the same case priority, so counting them would double the critical total.
- Keep the 17 register headers. Do not add a step-band column.

Mirror the numbering and `BS01` wording in [.cursor/templates/msd-test-case-rulebook-template.yaml](.cursor/templates/msd-test-case-rulebook-template.yaml) and the sample `step_number` in [.cursor/templates/msd-test-case-rows-json-template.md](.cursor/templates/msd-test-case-rows-json-template.md).

### Scripts

- [scripts/msd_test_case_xlsx_layout.py](scripts/msd_test_case_xlsx_layout.py) around the `1..n` check: accept `^(BS|PS)(\d{2})$`, require `BS` then `PS`, require `01..n` inside each band. Coverage counts count `BS` rows only. `count_register_rows` for the metrics block counts `BS` rows only.
- [scripts/msd_test_case_coherence.py](scripts/msd_test_case_coherence.py): `min_steps_positive` uses the `BS` count. Setup checks read the first `BS` step (`BS01`), not a later `PS` row. Finding text says `BS01`.
- [scripts/push-test-cases-to-ado.py](scripts/push-test-cases-to-ado.py): sort `BS` before `PS` by numeric suffix. Write both bands into `Microsoft.VSTS.TCM.Steps`. Prefix each action with its `Step #` label so the work item still shows `BS01` / `PS01` after ADO renumbers XML steps.
- Tests: [scripts/test_msd_test_case_xlsx_layout.py](scripts/test_msd_test_case_xlsx_layout.py), [scripts/test_msd_test_case_coherence.py](scripts/test_msd_test_case_coherence.py), [scripts/test_push_test_cases_to_ado.py](scripts/test_push_test_cases_to_ado.py). Add one case with `BS01–BS03` then `PS01–PS02`, and one positive case that fails when it has fewer than three `BS` rows.

### Primary agent

[.cursor/agents/test-agent.md](.cursor/agents/test-agent.md) mode `from-user-story-excel`:

- Extractor writes `BS` steps only, from the story acceptance criteria and the in-memory flow.
- After the precondition aligner, spawn **playwright-step-expander** to append `PS` steps onto the case JSON before the writer runs.
- Loop: extract-stories, optional enrich, business-process-author, extractor (`BS`), precondition-aligner (`BS01`), playwright-step-expander (`PS`), xlsx-writer, compliance-validator.
- Do not add a primary. Do not hand-author xlsx.

Mode `execute-playwright-steps` does not create Playwright steps. Creation belongs only to `from-user-story-excel`.

- Input is the finished workbook, which contains both `BS` and `PS` rows. Do not write `artifacts/intake/<date>-playwright-execution-steps.md`. Do not spawn **playwright-step-expander**. Do not accept `playwright_steps_md` as a second step source.
- Select rows whose `Step #` matches `PS` (`PS01`, `PS02`, …). The browser runs those detailed steps only.
- A row whose `Step #` matches `BS` is never executed, even when it sits in the same Test Case ID and names the same record. Do not fall back to `BS` rows when a case has no `PS` rows. That case stays unrun and is recorded as Open DQ.
- Keep the human gate. Ask whether to execute the `PS` rows in the signed-in browser. Silence is not yes. On **No**, stop. On **Yes**, run `PS` rows only. Leave **New**, **New Case**, and **Save** unclicked. Write results to `artifacts/intake/<date>-playwright-execution-results.md`. Do not rewrite the workbook.

[.cursor/agents/orchestrator-agent.md](.cursor/agents/orchestrator-agent.md): on the `/generate-test-cases-from-user-stories` route row, state that test-agent appends sitemap-grounded `PS` rows after `BS` rows, before the workbook write. Add a `/execute-test-steps-playwright` route: test-agent mode `execute-playwright-steps` runs existing `PS` rows only and must not author steps or run `BS` rows. No new primary.

### MSD subagents

- [.cursor/subagents/msd-test-case-business-process-author.md](.cursor/subagents/msd-test-case-business-process-author.md): plan `BS` steps only. Quality gate is `BS` count `>= min_steps_positive`. Do not author Playwright controls. Do not drop a stated acceptance-criteria point to shorten the path.
- [.cursor/subagents/msd-test-case-extractor.md](.cursor/subagents/msd-test-case-extractor.md): `step_number` is `BS01`, `BS02`, …. Do not emit `PS` rows. Preconditions still hand off to the aligner against `BS01`.
- [.cursor/subagents/msd-test-case-precondition-aligner.md](.cursor/subagents/msd-test-case-precondition-aligner.md): align Preconditions to `BS01` (and `BS02` when `BS01` is navigation-only). Do not treat a `PS` row as setup. Do not reorder `PS` above `BS`.
- [.cursor/subagents/msd-test-case-xlsx-writer.md](.cursor/subagents/msd-test-case-xlsx-writer.md): input is the case array after `PS` append. Register row count equals `BS` plus `PS`. Pass `step_number` through as the label. Do not renumber to integers.
- [.cursor/subagents/msd-test-case-compliance-validator.md](.cursor/subagents/msd-test-case-compliance-validator.md): the same script now also fails a non-band `Step #`, a gap, a `PS` row before a `BS` row, and a positive case under the `BS` floor. Do not waive those findings.
- [.cursor/subagents/msd-test-case-rulebook-author.md](.cursor/subagents/msd-test-case-rulebook-author.md): a future bootstrap persists the two-band numbering from the template. It does not copy integer `Step #` samples from the setup workbook into the rule.

### Playwright subagents

- [.cursor/subagents/playwright-step-expander.md](.cursor/subagents/playwright-step-expander.md): parent is only test-agent mode `from-user-story-excel`. Read draft cases, compare each case with the sitemap skill, append `PS01…` step objects (detailed step, expected result, same case-level fields, same cited `Application / ISV`). No sitemap: zero `PS` steps and an Open DQ line in the extraction notes. Do not write the markdown and do not write the xlsx. Remove the `execute-playwright-steps` parent. This subagent must not be spawned by `/execute-test-steps-playwright`.
- [.cursor/subagents/playwright-case-reader.md](.cursor/subagents/playwright-case-reader.md): still read the full register, including both bands, and keep each `Step #`. The execution handoff contains only `PS` rows, in `PS01`, `PS02` order. Do not put a `BS` row in that handoff. Do not sort labels back to integers. Do not author steps.
- [.cursor/subagents/playwright-step-validator.md](.cursor/subagents/playwright-step-validator.md): parent is `execute-playwright-steps`. Validate the run set, not a newly authored markdown file. Fail when any run step has a `BS` label, when a `PS` row from the workbook is missing, or when a run step clicks **New**, **New Case**, or **Save**. Fail a control that is in neither the sitemap skill nor that `PS` cell. Do not add steps.

### Skills, commands, and rule 07

- [.cursor/skills/msd-test-cases-from-user-stories/SKILL.md](.cursor/skills/msd-test-cases-from-user-stories/SKILL.md): insert the expander between the aligner and the writer. Row rules describe `BS` then `PS`. `min_steps_positive` is a `BS` floor. `BS` rows carry the story's stated acceptance-criteria points. This skill still does not emit a `.spec.ts`. State that `/execute-test-steps-playwright` does not create these `PS` rows.
- [.cursor/skills/playwright-steps-from-msd-cases/SKILL.md](.cursor/skills/playwright-steps-from-msd-cases/SKILL.md): drop step authoring from this skill. It is the execution skill. The only steps the browser may run are workbook rows whose `Step #` is `PS01`, `PS02`, and so on. `BS` rows are in the same input and must not be executed. A case with no `PS` rows is skipped. Sitemap unclicked-button rules still apply to those `PS` rows. Do not write `playwright-execution-steps.md`.
- [.cursor/commands/generate-test-cases-from-user-stories.md](.cursor/commands/generate-test-cases-from-user-stories.md): add phase **4c Append Playwright steps** — subagent `playwright-step-expander` — after 4b and before the write. Hardening text says `Step #` is `BS` then `PS`, preconditions establish state before `BS01`, and coverage counts `BS` rows. This command is the only creator of `PS` rows.
- [.cursor/commands/execute-test-steps-playwright.md](.cursor/commands/execute-test-steps-playwright.md): remove the author procedure (sitemap comparison, expander write, steps markdown). Required input is `msd_e2e_excel` plus `application_url`. Procedure: intake-safety, reader loads both bands, validator checks the `PS`-only run set, ask whether to execute, then on yes run `PS` rows only. Explicit rule in the command: both bands are in the workbook; the browser uses `PS` steps and must not use `BS` steps. Do not accept `playwright_steps_md`. Do not rewrite the workbook. Definition of Done drops “model wrote one section per Test Case ID” and requires “run set is `PS` rows only.”
- [.cursor/rules/07-testing-and-quality.mdc](.cursor/rules/07-testing-and-quality.mdc): one sentence that `/execute-test-steps-playwright` executes existing `PS` rows only and must not execute `BS` rows or author Playwright steps.

No change to user-story-excel-analyzer. The completed story-authoring files stay as they are.

After the test-case contract change, that command is phase-changing: orchestrator delegates harness-updater. Do not write `docs/harness/**` from this work directly.
