---
description: Fill project name, modules, and glossary after install
alwaysApply: true
---

# Project Context

- Read `.claude/config.yaml` for intake paths, rulebooks, and script names.
- Do not assume a vendor, warehouse, or optical domain.
- The seven public commands write workshop Excel, CSV, HTML, JSON, and Playwright execution results. They do not generate product code. `project.name` may stay `<project-name>`. Playwright `PS` rows are written by `/generate-test-cases-from-user-stories`. `/execute-test-steps-playwright` runs those `PS` rows and does not author steps.
