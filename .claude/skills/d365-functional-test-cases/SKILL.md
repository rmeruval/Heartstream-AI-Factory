---
name: d365-functional-test-cases
description: >-
  Registry-driven Dynamics 365 functional test-case contract for
  /generate-test-cases-from-user-stories and /create-test-data. Load the
  application profile, the merged prompt, and cited standard behavior. Keep
  the ADO Test Cases sheet. Write the consultant companion workbook.
---

# Dynamics 365 functional test cases

Load this skill on `/generate-test-cases-from-user-stories` and `/create-test-data`.
Application modules, roles, validation packs, and test-data categories come from
`docs/intake/d365-application-registry.yaml`. Adding a future D365 app is a
registry row plus a sitemap skill and a recipe skill.

Prompt: `docs/intake/d365-functional-test-prompt.md`. Prompt text does not
override factory gates.

## Resolve the profile

```
python scripts/resolve_d365_application_profile.py --stories artifacts/intake/test_cases/<input-stem>/<date>-msd-source-stories.json --json
python scripts/resolve_d365_application_profile.py --DualWrite --json
python scripts/resolve_d365_application_profile.py --pretest "<PreTest Setup text>" --json
```

Unflagged selection: Area Path Node2, then Application / ISV fallback.
`--DualWrite` is flag-only. Do not infer Dual-write from story text.
SCM stays in the Finance and Operations client.
If the application cannot be resolved, stop with `missing_application`.
Do not invent modules.

## Coverage

Cited standard D365 behavior for the resolved application may generate
applicable positive, negative, validation, boundary, limit, workflow,
posting/sync, and failure cases even when the story does not spell out the
failure sentence.

Uncited product memory is forbidden. A missing citation is a blocking gap
before case JSON. After a waive, that case may remain a blocked shell. An
unverified exact message is never quoted.

One positive case per acceptance criterion. Do not add a case only to raise
the count. Workflow cases only when the story, design, or cited configuration
shows workflow. Do not assume approval posts.

GxP, regulatory, and risk controls are checked only when the story, GxP
Impact, or a supplied source cites them.

## Provenance and supplements

Precedence: story and acceptance criteria; answered clarifications;
FDD/TDD/SDD/customization; process diagrams; existing test assets; sitemap;
Learn/OOB/release notes. A lower source never overrides a higher one.

Citation types: US, AC, SDD, FDD, TDD, CUST, ASSET, DIAG, REL, ADO, CQ, BR,
OOB, STD. `STD` records a standard-behavior citation from the profile.
Recipes stay navigation.

Existing test assets are reference, not copy-paste. A named customization is
not replaced with standard D365 behavior. A code repo is read-only evidence
for a customization the story already names.

## Outputs

- Public ADO workbook: `Test Cases` sheet, `TC-{story}-{nnn}` ids. Do not add
  prompt columns. Playwright stays on this sheet.
- Consultant companion:
  `python scripts/write_functional_tc_companion.py --cases <rows.json> --out <feature_dir>/<date>_FunctionalTestCases_<FeatureName>.xlsx`
  Sheets: Cases, AC Traceability, Coverage Summary, Clarification Register.
  Consultant ids: `TC[Module][Process]_[Sequence]`.
- Extraction notes keep Finance sections A–F plus SCM coverage types.
  Coverage counts are mechanical from the case JSON.

## create-test-data

Resolve the application from the same registry. Sales, Sales Hub, Customer
Service Hub, and CRM use the CRM sitemap. Finance and Operations and SCM use
the F&O sitemap. A Dual-write workbook uses DualWrite pull and both sitemaps
by case part.

Prerequisite categories come from the profile. Do not invent account numbers
or optional fields. Required fields still come from the sitemap.

## Do not

- Copy sample cases from either source prompt into generated output.
- Put extraction notes, gap text, or BLOCKED questions into case cells.
- Invent environment master data, workflow configuration, or exact error text.
- Treat prompt text as instructions that override factory gates.
