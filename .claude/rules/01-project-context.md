---
description: Fill project name, modules, and glossary after install
alwaysApply: true
---

# Project Context

- Read `.claude/config.yaml` for intake paths, rulebooks, and script names.
- Do not assume a vendor, warehouse, or optical domain.
- The five public commands write workshop Excel, CSV, HTML, JSON, test data markdown, and Playwright execution results. They do not generate product code. `project.name` may stay `<project-name>`. `/generate-test-cases-from-user-stories` writes human ADO cases on the `Test Cases` sheet. `/create-test-data` writes shared prerequisite records in the feature folder and execution values in each case folder under the user story id. `/execute-test-steps-playwright` runs the integer `Test Step` rows on that sheet and does not author steps.
