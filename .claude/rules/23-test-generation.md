---
description: Template-owned JUnit generation
globs:
  - "**/*Test.java"
  - "**/*IT.java"
  - "**/java_test_templates/**"
  - "**/docs/test-cases.md"
alwaysApply: false
paths:
  - "**/*Test.java"
  - "**/*IT.java"
  - "**/java_test_templates/**"
  - "**/docs/test-cases.md"
---

# Test Generation

- Agents extract variables; `java_test_templates/` own JUnit structure via the template registry.
- Stop on `# AMBIGUITY` — do not invent test structure.
- Registry files own harness (`@WebMvcTest`, Mockito, Testcontainers), standard CRUD methods, and the traceability header. Forbidden: `Thread.sleep()`, `new Random()`, `LocalDateTime.now()`, `UUID.randomUUID()` in tests.
- Agent-owned extras are sibling `*RegressionTest` / `*SecurityTest` classes (or `AGENT-OWNED TEST` blocks) whose IDs exist in `docs/test-cases.md` and `agent_driven_scenarios`.
- Persist/reuse `artifacts/templates/<resource>-vars.yaml`. `tools/templates/render_check.py --check test` must PASS before DoD.
- This checkout has no Java test tree and no `/implement-api` or `/run-tests` command. Workshop cases are the CSV and MSD workbook in rule 07.
