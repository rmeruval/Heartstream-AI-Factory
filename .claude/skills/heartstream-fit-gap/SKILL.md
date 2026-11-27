---
name: heartstream-fit-gap
description: >-
  HeartStream fit-gap from the Business Process Catalog. Use after the story
  text exists, during /generate-user-stories-from-transcript, to set Fit Gap
  Status to Fit or Gap. Do not use for test cases.
---

# HeartStream fit-gap

Source: `Business Process Catalog JUL 2026.xlsx`. This skill and `docs/intake/business-process-catalog.json` are the runtime authority. Do not reopen the workbook during a story run. Do not copy the catalog's own Fit Gap Status column onto the story.

The agent writes the classification. A script does not choose Fit or Gap.

## When

**fit-gap-classifier** applies this skill after **transcript-story-extractor** has written the user-story rows, and before **gxp-impact-classifier**. Classify each User Story from its Title 3, the Description sentence, acceptance criteria, and the cited transcript excerpt. Leave Workshop, Feature, Epic, Issue, Risk, Task, and Test Case blank. `/expand-test-coverage` does not use this skill.

## Match

Read `docs/intake/business-process-catalog.json`. Match only `Process area`, `Process`, and `Scenario` nodes. Ignore System process and Test case rows. They are not in the JSON.

1. Find the closest Process area, Process, and Scenario for the cited need.
2. Return that node's `process_sequence_id` and its `hierarchy` (End to end, Process area, Process, Scenario).
3. Set **Fit Gap Status** from the table below.

A nearby title is not a match. The cited need must be the same outcome as that Process area, Process, or Scenario. When the story already has an MSD365 application, prefer nodes whose `application_family` includes that application. A scenario in another family is Fit only when the cited need names that product.

## Classification

| Fit Gap Status | When |
|---|---|
| Fit | One Scenario covers the cited need. `process_sequence_id` is that scenario. |
| Gap | No Scenario covers the cited need. When a Process area or Process covers the need, `process_sequence_id` is that process, or the process area when no process matches. When no Process area, Process, or Scenario is a close match, `process_sequence_id` and the hierarchy are `None`. |

Feasibility is a separate judgment. A Gap is not Low. A Fit is not High. `reasoning` names the matched catalog titles and explains both judgments. It does not state a product capability the matched node does not name.

`Clarification Required` is **Yes** when the classification depends on an assumption, a missing business rule, or support the cited sources and the matched node do not confirm. Gap takes **Yes** when any of those are present. Each question asks one decision. It names the story topic and the missing fact. It does not propose a product feature. **No** is used only when the cited sources and the matched node already settle the classification. The question list is then empty.

Each **Yes** question is one Open DQ row: condition `fit_gap_clarification`, `blocking: false`, scope = story title.

## Story fields

On each User Story, set `fit_gap_assessment`:

- `classification`: `Fit` or `Gap`
- `process_sequence_id`: the matched id, or `None`
- `hierarchy`: the node's hierarchy object, or `None`
- `reasoning`: why the classification was chosen, and why the feasibility was chosen
- `feasibility`: `High`, `Medium`, or `Low`, chosen on its own
- `clarification_required`: `Yes` or `No`
- `questions`: a list; empty only when clarification is `No`

Set `Fit Gap Status` to `classification`. The CSV writer copies `Feasibility` to its column and copies `reasoning` to **Fit Gap Reasoning**. Description stays the user-story sentence. Do not copy the reasoning into Description. Do not change Title, the user-story sentence, or Acceptance Criteria. Do not set GxP Impact or User Story Type. GxP Reasoning is written by gxp-impact-classifier and is passed through on the row.
