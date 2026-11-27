# Plan → Act → Validate → Refine

Use for **build, quality, codegen**. Max **3** iterations. Max 3 is a **ceiling**, not a quota.

## Plan
Load command contract, rules, skills, templates, `config.yaml`, `scope.yaml`, and `.claude/templates/plan-as-input-protocol.md`. Classify each gap as blocking or non-blocking in the Open DQ register. A missing Required input is a blocking hard stop. On `/generate-user-stories-from-transcript`, readable business sources are the transcript, the minutes, the pre-read, and an existing workshop knowledge base. A readable source starts Clarification. It does not start Act. A missing `prerequisite_paths` is not `missing_required_input` in that case. Do not ask which prerequisite file or which scope file to use. Do not open `DQ-US-PREREQ-001`. Blocking `missing_required_input` applies when every readable business source is unreadable, and when Role or Domain is absent. A missing Role or Domain asks the operator to specify the missing value. It is not a file-selection question. A Plan pass does not complete clarification and does not author user stories. An open blocking DQ stops Act and asks the operator, except an open prerequisite file-selection row when any readable business source can be read. Do not set that row to `answered` or `waived` unless the operator message names the id. Select subagents only for slices that are not blocked. Set acceptance threshold. The orchestrator does not set `answered` or `waived` unless the operator message names that id.

## Clarification (before Act)
This stage applies to `/generate-user-stories-from-transcript`. Other commands keep the Act checklist below.

Read the business sources that can already be read: transcript, minutes, pre-read, prerequisite text when it is supplied, and an existing workshop knowledge base. Record in-scope items, out-of-scope items, business processes, business rules, user actions, decisions, and dependencies. A gap is information those sources do not state. Do not fill the gap.

For each in-scope capability, check actor, outcome, business rule, approval, validation, exception, notification, dependency, success criteria, scope boundary, and reporting. Ask only where the source is silent, two sources disagree, or the boundary is unsettled. Do not ask a question the source already answers. A complete set of attachments does not skip this stage.

Write every business-fact question in this stage, before any user story, issue, mapping, scorecard, or workbook. Write the question for a business stakeholder. Name the topic, name the missing information, and say why the answer is required. Cite `source_path` and `source_locator` from the discussion. Use a condition that already exists in `.claude/templates/plan-as-input-protocol.md`. Do not add a condition. Do not set `status`, `answer`, or `resolved_at`. Do not decide stop or continue.

A missing product capability is not one of those questions. It does not stop this stage. After the story text exists, **fit-gap-classifier** writes `fit_gap_assessment` and the Fit Gap Status and Feasibility columns on every User Story from `.claude/skills/heartstream-fit-gap/SKILL.md` and `.claude/templates/fit-gap-assessment.md`. Description stays the user-story sentence. Reasoning stays on `fit_gap_assessment`. No close catalog match is Gap. Each question on `fit_gap_assessment` is non-blocking `fit_gap_clarification`. It is not `uncited_term`. After the workbook exists, one package-level Reviewer Guidance Summary (`.claude/templates/reviewer-guidance.md`) is shown in chat before approval. It is derived from the Fit-Gap results and does not add a business fact. It is not written on each story.

A source conflict, a requirement conflict, a missing decision, a scope ambiguity, an approval gap, and an undefined business rule are blocking. That stays true when a later story could omit the sentence. An exception, success criterion, or dependency is blocking only when the story would invent that behavior, the scope depends on the answer, or the acceptance criteria depend on the answer. Minutes that are silent, an optional recipient, and other supporting omissions stay non-blocking.

| Gap | Condition | Blocking |
|-----|-----------|----------|
| Role or notification recipient the story can omit | `step_owner_silent` | false |
| Exception or failed-validation path the story can omit | `missing_exception_evidence` | false |
| Minutes omit a need the transcript states | `mom_silent` | false |
| Approval hierarchy, approver, or approval rule is missing | `uncited_term` | true |
| In-scope or out-of-scope boundary is unsettled, including which repository is the system of record | `scope_boundary` | true |
| Business rule is referenced and not defined | `uncited_term` | true |
| Missing decision the sources do not settle | `uncited_term` | true |
| Two sources state different requirements | `clarification_conflict` | true |
| Success criterion or dependency the story would invent | `scope_boundary` | true |
| Exception path the story would invent | `missing_exception_evidence` | true |
| Minutes explicitly disagree with the transcript | `transcript_mom_conflict` | true |
| Slide 2 of this run's pre-read has no feature table | `missing_catalog` | true |
| No transcript, minutes, pre-read, or existing workshop knowledge base can be read | `missing_required_input` | true |
| Role or Domain was not supplied | `missing_required_input` | true |
| Product capability is not stated for a story that already has its business need | `fit_gap_clarification` | false |

When any readable business source can be read, ask the requirement gap. Build the fact model with `scripts/business_reconciliation.py` before any story row. The operator wording stays the question quality gate in `scripts/clarification_priority.py` and `.claude/templates/clarification-priority.md`. A note that only records a missing approval, an undefined rule, a source conflict, a scope ambiguity, or a missing decision is asked as the stakeholder decision, and it is blocking. The Role or Domain question is asked in that message, ahead of the business questions. File, workbook, path, and overwrite questions are not that message while a business question or a Role or Domain question is open. A missing prerequisite file is not a business question. `scripts/clarification_priority.py` does not change `blocking`. The reconciliation result does, for the categories in the table above, and the orchestrator copies those rows into the register.

If any blocking row is `open`, stop. Do not start Act. Do not write user-story rows, issues, the working CSV, the INVEST scorecard, the coverage ledger, the mapping log, or the public workbook. Non-blocking rows are recorded and do not stop Act. Act starts only after every blocking row is `answered` or `waived`.

Clarification may write the workshop knowledge base and the cited-fact and business-gap sections of the extraction notes. It does not write the candidate backlog.

## Act
Produce enterprise-grade code/docs/tests. No workarounds. Stay inside `scope.yaml` write allowlist.

On `/generate-user-stories-from-transcript`, Act starts only when every blocking row is `answered` or `waived`. Generate user stories once. After the story text exists, **fit-gap-classifier** writes `fit_gap_assessment` and the Fit Gap Status and Feasibility columns from `.claude/skills/heartstream-fit-gap/SKILL.md` and `.claude/templates/fit-gap-assessment.md`. Description stays the user-story sentence. Reasoning stays on `fit_gap_assessment`. The agent writes the classification. A script does not. Do not write Reviewer Guidance on the story. One package-level Reviewer Guidance Summary (`.claude/templates/reviewer-guidance.md`) is shown in chat before approval and does not add a business fact. The classification is a catalog match. Do not state a product capability the matched node does not name. When no Process area, Process, or Scenario is a close match, classify Gap. Choose feasibility separately from how complete and practical the requirement is. A Gap is not Low feasibility, and a Fit is not High feasibility. Reasoning explains both. Add the clarification questions. Record each Yes question as non-blocking `fit_gap_clarification`. Then generate issues that the sources evidence, map to the slide 2 feature BPM file (`artifacts/intake/.pipeline/<date>-feature-bpm.json`), run validations, and write the workbook. Do not author a story whose acceptance criteria depend on an open blocking assumption. Each user story is one independently testable outcome grounded in the resolved decision and the confirmed scope. Do not run extraction again to rediscover business questions. If Act finds a blocking business gap that Clarification missed, return that row and write no story rows.

Other commands still analyze sources before any `open_dq[]` row. Read the transcript, minutes, prerequisite, pre-read, and an existing workshop knowledge base when the command has them. Record in-scope items, out-of-scope items, business processes, business rules, user actions, decisions, and dependencies. A gap is information those sources do not state. Do not fill the gap.

For each in-scope capability on those other commands, check actor, outcome, business rule, approval, exception, and validation. Ask only where the source is silent or the boundary is unsettled. Do not ask a question the source already answers.

Write the question for a business stakeholder. Name the topic, name the missing information, and say why the answer is required. Cite `source_path` and `source_locator` from the discussion. Use a condition that already exists in `.claude/templates/plan-as-input-protocol.md`. Do not add a condition. Do not set `status`, `answer`, or `resolved_at`. Do not decide stop or continue.

| Gap | Condition | Blocking |
|-----|-----------|----------|
| Role, approver, or notification recipient not named | `step_owner_silent` | false |
| Exception, failed validation, or rejection path not stated | `missing_exception_evidence` | false |
| In-scope or out-of-scope boundary the agent would otherwise choose | `scope_boundary` | true |
| Term or rule the agent would otherwise invent | `uncited_term` | true |
| Minutes explicitly disagree with the transcript | `transcript_mom_conflict` | true |
| No transcript, minutes, pre-read, or existing workshop knowledge base can be read | `missing_required_input` | true |

When any readable business source can be read, ask the requirement gap. Use the same question quality gate as Clarification. The Role or Domain question is asked ahead of the business questions. File, workbook, path, and overwrite questions are not the primary message while a business question or a Role or Domain question is open. A missing prerequisite file is not that case. User-story generation uses the Clarification table, not this Act table. The gate does not change `blocking`.

## Validate
Run named validators (tests, linters, coverage, eval cases) and `scripts/open-dq-gate.py` on this run's register. Score against command Definition of Done. **Never skip Validate.** Absence of a validator run is not a pass. A shape or schema pass is not success while any blocking DQ is `status: open` or the gate exits 2.

## Refine
**Only from findings.** Patch in place from Validate failures. Increment iteration.
If Validate is clean and the Open DQ gate exits 0, do not Refine.
Do not Refine by answering or waiving a blocking DQ.

## Exit
- Iteration 1 Validate meets the command Definition of Done and no blocking DQ is `open` → **stop**. Do not start iteration 2 or 3.
- A shape or schema pass with an open blocking DQ → stop as `BLOCKED`. Do not start iteration 2 to clear it.
- Other findings remain → Refine, then Act again (count includes the first pass; max 3).
- Still unmet after iteration 3 → escalate with audit gaps and owners. Do not mark `COMPLETE`.

Record `iteration` in the audit (use `1` when the first Validate passed).

## Completion
`COMPLETE` requires no blocking row with `status: open`. Open non-blocking rows are listed and do not prevent `COMPLETE`.
When status is `COMPLETE`, tell the user **Next command** from the command file.
When status is `BLOCKED`, the user message is the question-quality-gate primary list: the Role or Domain question first, then business decisions. File, path, and overwrite questions are not that message while a business question or a Role or Domain question is open. Do not announce Next command as success.
