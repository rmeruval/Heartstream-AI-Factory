# Clarification priority

Use this order when composing the operator-facing question list. The mechanical pass is `scripts/clarification_priority.py`.

The script collects findings first, then classifies, then sorts. It does not write the Open DQ register, does not change `blocking`, does not add a condition id, and does not call `scripts/open-dq-gate.py`.

## Reconciliation first

Before the question list is ordered, collect what is already written:

1. Open rows in `artifacts/intake/user_stories/<date>-open-dq.json`
2. Extraction notes and `open_dq` arrays (`*-notes.json`, cited-fact notes, `*-extraction.md`)
3. Pre-read and knowledge-base gap lists (`open_gaps`, `scope_gaps`, `assumptions`, `questions`)
4. Clarification notes already on disk

Answered register rows are not asked again. A note is promoted only when it has an id and it is a business finding in the categories below.

## Priority model

Existing condition ids stay as they are. Category is an internal label for sort order.

| Priority | Category | Asked as | Existing condition used as the label |
|----------|----------|----------|--------------------------------------|
| 1 | `requirement_conflict` | The sources disagree. Which source should govern? | `clarification_conflict` or `evaluation_conflict` |
| 1 | `source_conflict` | The transcript and the minutes disagree. Which source should govern? | `transcript_mom_conflict` |
| 1 | `missing_decision` | What decision is required? | `uncited_term` |
| 1 | `scope_ambiguity` | Which option is in scope? | `scope_boundary` |
| 2 | `approval_gap` | Who is authorized to approve, and in what order? | `uncited_term` |
| 2 | `business_rule_gap` | What business rule governs this? | `uncited_term` |
| 2 | `exception_gap` | What should happen when validation fails? | `missing_exception_evidence` |
| 2 | `success_criteria_gap` | What success criterion applies? | `scope_boundary` |
| 2 | `dependency_gap` | What dependency must be settled? | `uncited_term` |
| 3 | `catalog_gap` | The catalog is missing or empty. | `missing_catalog` |
| 4 | `intake_safety` | Safety hold on the file. | `intake_safety` |
| 5 | `output_selection` | Choose new or overwrite. | `output_path_conflict` |
| 6 | `input_selection` | Which file or workbook, and only as a last question. | `missing_required_input` or `missing_optional_input` |

Display order inside a priority follows the table from top to bottom. Priorities 1 and 2 are business questions. Priorities 3 through 6 are operational questions. A denied disagreement ("no disagreement", "not a conflict") is not a source conflict. "Which file", "which workbook", "overwrite", and "redact" stay operational even if the same sentence mentions a business word.

`fit_gap_clarification` stays on the User Story Fit-Gap Assessment. It is collected and then left out of the primary message and the deferred operational list. It does not change `blocking`. It does not replace a blocking reconciliation question.

Reject, and do not show, a question that asks which transcript, attachment, file, workbook, or requirement to prioritize, use, or take, and a question that asks what to prioritize. An output-path choice (**new** or **overwrite**) stays askable. It is not one of those rejected questions.

## Question quality gate

Before a question is shown, apply this test:

Can this question be answered without understanding the workshop, the process, the requirements, the business rules, or a stakeholder decision?

- Yes → operational. It is not the primary message while any business question exists. A missing Role or Domain, scope `role`, `domain`, or `both`, is asked in that message ahead of the business questions.
- No → business. Turn the observation into the decision the stakeholder must make. Do not leave it as "missing" or "do not invent."

Examples of that transformation:

| Observation | Decision question |
|-------------|-------------------|
| Approval hierarchy missing | Who is authorized to approve campaigns and in what order? |
| Repository ownership unclear | Should option A or option B be treated as the system of record? |
| Regional sending rule undefined | What business rule governs regional sending restrictions? |
| Failure behavior missing | What should happen when validation fails? |

## Promotion

These note categories are copied into the operator question list when they are still only in notes:

- source conflict
- requirement conflict
- missing decision
- scope ambiguity
- approval gap
- business-rule gap
- exception gap
- success-criteria gap
- dependency gap

The question uses words from the note. It does not add a business fact the note does not contain. The promoted row is presentation-only: `blocking` is left unset, and the register is not updated. `blocking_row_count` and `open_blocking_ids` still come from the register and the gate.

## Operator message

The primary message asks the Role or Domain question first, then the business questions, when either is open. Overwrite, path, workbook, and file questions are not in that message. One line states that run mechanics follow after those questions are resolved. When no Role or Domain question and no business question exist, the operational questions are the message, in the priority order above.

`metrics.business_question_ratio` is the share of the primary message that is business, excluding the Role or Domain question. The target is 0.80.

When the gate is already blocked, the message keeps this frame:

```
BLOCKED

Open Questions:
- <id> <business question>

Additional run mechanics exist and will be presented after business clarification is resolved.

Action Required:
Answer or waive the listed DQs.
```
