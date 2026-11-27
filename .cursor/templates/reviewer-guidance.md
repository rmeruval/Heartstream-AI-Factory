# Reviewer Guidance

`/generate-user-stories-from-transcript` produces **one** package-level **Reviewer Guidance Summary** per run.

Individual User Stories do **not** carry Reviewer Guidance:

- Description is the user-story sentence. Fit Gap Status and Feasibility stay in their columns. Do not append a Fit-Gap Assessment, its reasoning, or a Reviewer Guidance section.
- The working CSV and the public Excel do **not** include a `Reviewer Guidance` column.

The summary is derived from every User Story `fit_gap_assessment` in the rows JSON. It does not copy Fit-Gap reasoning or acceptance criteria into Description, and it does not add a business fact. It groups open clarification questions into review topics, drops duplicate questions, and states why each topic matters and what fails if it stays open.

## When it appears

1. After all user stories are generated, validated, and mapped to the public Excel.
2. In the **chat window first**, immediately before the Human Approval Gate (`scripts/package_approval.py` / **DQ-US-APPROVAL-001**).
3. Optionally in `artifacts/intake/user_stories/<date>-reviewer-guidance-summary.md`. The same text is the review context on the approval question.

Run:

```bash
python scripts/reviewer_guidance_summary.py --json artifacts/intake/user_stories/<date>-user-story-rows.json --out-md artifacts/intake/user_stories/<date>-reviewer-guidance-summary.md
```

## Overall Review Priority (package)

Apply the first matching row across **all** stories (per-story priority still comes from Fit-Gap classification, feasibility, and Clarification Required):

| Overall Review Priority | Use when |
|-------------------------|----------|
| High | Any story is Gap, Low feasibility, or Clarification Required Yes. |
| Medium | Any story is Medium feasibility and no story is Gap, Low feasibility, or Clarification Required Yes. |
| Low | Every story is Fit, High feasibility, and Clarification Required No. |

## Approval Recommendation (package)

| Approval Recommendation | Use when |
|-------------------------|----------|
| Review Required Before Approval | Package priority is High or Medium. |
| Ready for Review | Package priority is Low. |

When the recommendation is Ready for Review, key areas, validation lanes, and review recommendations are `None`.

## Output format

```
Reviewer Guidance Summary
-------------------------

Overall Review Priority:
<High | Medium | Low>

Key Areas Requiring Attention:
- <topic>
  - Why it matters: <why>
  - Impact if not validated: <impact>

Human Validation Required:
- Business decisions requiring confirmation
  - <decision>
- Scope decisions requiring confirmation
  - <decision>
- Integration decisions requiring confirmation
  - <decision>
- Data ownership/source-of-truth decisions requiring confirmation
  - <decision>

Review Recommendations:
- Recommended review focus areas
  - <topics in review order>
- Recommended review order
  - 1. <topic>

Approval Recommendation:
<Ready for Review | Review Required Before Approval>
```

Topics are grouped and ordered for the reviewer. Do not repeat one story per bullet. Do not report a count without saying what decision is open.

## Do not

- Append Reviewer Guidance to each User Story Description.
- Add a `Reviewer Guidance` column to the working CSV or the public Excel.
- Author `reviewer_guidance` on row JSON at story level (the CSV writer strips a legacy field).
- Change Fit-Gap Assessment, Feasibility, Fit Gap Status, clarification, reconciliation, or the approval decision itself.

Per-story Fit-Gap Assessment and non-blocking `fit_gap_clarification` rows are unchanged.
