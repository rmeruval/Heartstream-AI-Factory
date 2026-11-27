# Fit-Gap Assessment

Every User Story authored by `/generate-user-stories-from-transcript` carries this section. It is an informed reading of the sources already in the run. It is not a confirmed product capability.

Write it in Act, on the story, after every blocking clarification row is `answered` or `waived`. Do not wait for this section before Act. A missing product capability is not a blocking `uncited_term`. The business need still comes from the transcript. The section records how far the known context supports delivering that need.

## What may be used

- The transcript excerpt for that story
- A corroborated minutes excerpt
- The in-scope pre-read module for that story
- The matched MSD365 catalog row (`domain`, `application`, `business_entity` only)
- `docs/intake/business-process-catalog.json` (`Process area`, `Process`, and `Scenario` nodes only)

**fit-gap-classifier** writes this section after the story text exists, from `.claude/skills/heartstream-fit-gap/SKILL.md`. The agent chooses Fit or Gap. A script does not. Do not reopen `Business Process Catalog JUL 2026.xlsx` during a story run. Do not copy the catalog workbook's Fit Gap Status column.

## What may not be used

- A screen, entity, configuration step, API, or feature the sources do not name
- A catalog title as proof that the product performs the business behavior when the cited need is not the same outcome
- A prior workshop, a bootstrap workbook, or a general product memory

When no Process area, Process, or Scenario in the catalog JSON is a close match, the classification is **Gap**. Say that the support is not confirmed. Do not fill the gap with a product feature.

Potential Classification and Feasibility are separate judgments. Do not derive one from the other. A Gap is not Low feasibility. A Fit is not High feasibility.

## Potential Classification

Judge this from the closest Process area, Process, and Scenario in `docs/intake/business-process-catalog.json`.

| Potential Classification | Use when |
|--------------------------|----------|
| Fit | One Scenario covers the cited need. |
| Gap | No Scenario covers the cited need. A Process area or Process may still match. When nothing matches, the classification is still Gap. |

## Feasibility

Judge this from how complete and practical the requirement is. Use the same sources. Do not copy the classification.

| Feasibility | Use when |
|-------------|----------|
| High | The requirement is well understood and appears practical to implement with the information available. |
| Medium | Some dependencies, assumptions, or missing details exist, and implementation still appears achievable. |
| Low | Significant ambiguity, missing information, major dependencies, or implementation concerns exist. |

## Clarification

`Clarification Required` is **Yes** when the classification depends on an assumption, a missing business rule, a missing implementation detail, or support that the sources do not confirm. Gap takes **Yes** when any of those are present. Each question asks one decision. It names the story topic and the missing fact. It does not propose a product feature.

`Clarification Required` is **No** only when the cited sources already settle the classification and no assumption remains. The question list is then `- None`.

Each **Yes** question is also one Open DQ row: condition `fit_gap_clarification`, `blocking: false`, scope = story title. These rows do not stop Act, the workbook, or `COMPLETE`. They are not the primary Clarification message. The section on the story is where they are read.

## Story fields

On the row JSON:

- `Description` stays the `As a … I need to … so that …` sentence. The writer does not append this section or its reasoning.
- `Fit Gap Status` is the Potential Classification (`Fit` or `Gap`).
- `Feasibility` is its own column (`High`, `Medium`, or `Low`), copied from this assessment. It is not derived from the classification.
- `fit_gap_assessment` holds `classification`, `process_sequence_id`, `hierarchy`, `reasoning`, `feasibility`, `clarification_required` (`Yes` or `No`), and `questions` (a list; empty only when clarification is `No`). Set `feasibility` on its own. The writer does not fill it from `classification`.
- `process_sequence_id` is the matched catalog id. `hierarchy` is that node's End to end, Process area, Process, and Scenario titles. A Gap that matches a Process area or Process keeps that node. A Gap with no match uses `None` for both.
- `reasoning` explains both judgments: why the classification was chosen, and why the feasibility was chosen. Name the matched catalog titles.

Acceptance criteria stay the cited business outcomes. Do not put this section or its reasoning in Description or Acceptance Criteria.

## Output format

This shape is stored on `fit_gap_assessment`. It is not written into Description.

```
Fit-Gap Assessment
------------------

Potential Classification: <Fit | Gap>

Process sequence ID: <id, or None>
Process hierarchy: <End to end > Process area > Process > Scenario, or None>

Reasoning:
<Why the classification was chosen, and why the feasibility was chosen. Name the matched catalog titles, and name the assumption, dependency, or missing information.>

Feasibility: <High | Medium | Low>

Clarification Required: <Yes | No>

Clarification Questions:
- <Question, or None>
```

A Gap can still be Medium when the business need is clear and the product support is not. This shape is an illustration, not a HeartStream requirement:

```
Potential Classification: Gap

Process sequence ID: None
Process hierarchy: None

Reasoning:
The catalog has no Process area, Process, or Scenario that covers this need. The business outcome is specific enough to implement once the rule is confirmed.

Feasibility: Medium

Clarification Required: Yes

Clarification Questions:
- What recommendation logic should be used?
- Are there existing models or services that can be reused?
```
