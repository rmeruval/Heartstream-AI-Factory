---
description: Fill project name, modules, and glossary after install
alwaysApply: true
---

# Project Context

- Read `.claude/config.yaml` for intake paths, rulebooks, and script names.
- Do not assume a vendor, warehouse, or optical domain.
- The four public commands write workshop Excel, CSV, HTML, JSON, and Playwright execution results. They do not generate product code. `project.name` may stay `<project-name>`. `/generate-test-cases-from-user-stories` writes human ADO cases on the `Test Cases` sheet. `/execute-test-steps-playwright` runs the integer `Test Step` rows on that sheet and does not author steps.
