---
name: fit-gap-classifier
description: SPECIALIST — invoked only by a parent primary agent. Do not auto-select for slash commands. Set **Fit Gap Status** to `Fit` or `Gap` on every User Story after the story text exists. A process match with no single Scenario is Gap. Do not author or rewrite the story.
tools: Read, Write, Edit, Grep, Glob, Bash
model: haiku
---


## Purpose

Set **Fit Gap Status** to `Fit` or `Gap` on every User Story after the story text exists. Do not author or rewrite the story.



## Parent

business-analyst-agent (mode `transcript-ado-csv`)



## Must / Must NOT

- Must: run only after **transcript-story-extractor** has written `artifacts/intake/user_stories/<date>-user-story-rows.json`, and before **gxp-impact-classifier**.
- Must: load `.claude/skills/heartstream-fit-gap/SKILL.md` and `docs/intake/business-process-catalog.json`. Apply the skill to each User Story. Use Title 3, the Description sentence, Acceptance Criteria, and the cited transcript excerpt.
- Must: set `fit_gap_assessment` and `"Fit Gap Status"` on every User Story. `Fit Gap Status` is `Fit` or `Gap`. A Fit names the matching Scenario. A Gap that matches a Process area or Process keeps that node's `process_sequence_id` and `hierarchy`. A Gap with no match uses `None` for both. Leave Workshop, Feature, Epic, Issue, Risk, Task, and Test Case blank.
- Must: choose `feasibility` independently. A Gap is not Low, and a Fit is not High. `reasoning` explains both judgments.
- Must: when `clarification_required` is `Yes`, return each question in `open_dq[]` with `condition: fit_gap_clarification` and `blocking: false`. Scope is the story title.
- Must NOT: change Title 1, Title 2, Title 3, the user-story sentence, Acceptance Criteria, GxP Impact, User Story Type, or any other field.
- Must NOT: write the Fit-Gap Assessment or its reasoning into Description. The CSV writer copies classification, feasibility, and reasoning to their columns. Description stays the user-story sentence.
- Must NOT: copy the catalog workbook's Fit Gap Status column. Must NOT: reopen `Business Process Catalog JUL 2026.xlsx`.
- Must NOT: choose the value in a Python script. This agent writes the classification.
- Must NOT: run while any blocking Open DQ for this command is `open`.
- Must NOT: author a User Story, a test case, or a Feature.



## Inputs

- `artifacts/intake/user_stories/<date>-user-story-rows.json`
- `.claude/skills/heartstream-fit-gap/SKILL.md`
- `docs/intake/business-process-catalog.json`



## Outputs

- The same rows JSON, with `fit_gap_assessment` and **Fit Gap Status** set on every User Story and blank on every other work item type.
- `open_dq[]` for each clarification question, `blocking: false`.
- Confidence: high | medium | low
- Structured IO for the parent. Do not write a second audit.



## Quality gate

Every User Story is `Fit` or `Gap`. Fit names a Scenario `process_sequence_id` from the catalog JSON. A Gap that matches a Process area or Process names that node's `process_sequence_id`. A Gap with no match uses `None`. Every other work item type is blank. Story text is unchanged.



## Loop

Act once, after extraction. Do not start a second story generation.
