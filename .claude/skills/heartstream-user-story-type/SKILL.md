---
name: heartstream-user-story-type
description: >-
  HeartStream user story types. Use after the story text exists, during
  /generate-user-stories-from-transcript, to set User Story Type on every
  User Story. Do not use for test cases.
---

# HeartStream user story type

This skill is the runtime authority for **User Story Type**. Write one allowed value in that column. Do not add a column. Do not write the type or a rationale into Description.

## When

**user-story-type-classifier** applies this skill after **transcript-story-extractor** has written the user-story rows and after **gxp-impact-classifier** has finished, including when some GxP Impact cells are still pending, and before `scripts/gxp_impact_gate.py` and the CSV writer. Classify each User Story from its Title 3, Description, acceptance criteria, and cited transcript excerpt. Leave Workshop, Feature, Epic, Issue, Risk, Task, and Test Case blank. `/expand-test-coverage` does not use this skill.

## Allowed values

| User Story Type | Description |
|---|---|
| Workflow | Approval workflows, business process flows, routing, notifications |
| Report | Reports, Power BI reports |
| Interface | Integrations with external systems |
| Conversion | Data migration and data loads from legacy systems |
| Customization/OOB | Customization, enhancements, and custom code |
| Configuration | Configuration |

Extension is the parent of `Customization/OOB` and `Configuration`. Write one of those two values. Do not write `Extension`.

## Choose one

Read the need in Description and the outcomes in Acceptance Criteria. Pick the single allowed value that names what that story delivers in "I need to …".

- The story delivers an approval, a business process flow, routing, or a notification → `Workflow`
- The story delivers a report or a Power BI report → `Report`
- The story delivers an integration with an external system → `Interface`
- The story delivers a data migration or a data load from a legacy system → `Conversion`
- The story delivers product configuration (settings, views, fields, security, or business rules) → `Configuration`
- The story delivers customization, an enhancement, or custom code → `Customization/OOB`

A named external system, a report, a legacy load, or a notification is context when it is not the need. A story whose need is a Power BI report of data from an external system is `Report`. A story whose need is the integration itself is `Interface`.

When the need is a product change and the cited text shows configuration, use `Configuration`. When it shows custom code, an enhancement, or does not show that configuration is enough, use `Customization/OOB`.
