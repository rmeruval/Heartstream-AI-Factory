---
description: Prevent invented behavior
alwaysApply: true
---
# Behavior Provenance and Anti-Invention

Every non-trivial behavior statement must carry: `behavior_id`, `statement`, `source_path`, `source_locator`, `confidence` (`explicit` | `derived` | `assumption`).

If sources are silent on a business fact the output would have to state, open a **blocking** DQ (`uncited_term`, or the matching condition in `.claude/templates/plan-as-input-protocol.md`). Do not fill the fact and do not mark Ready/Done while that row is `open`. On `/generate-user-stories-from-transcript`, do not author the user story that would state that fact until the row is `answered` or `waived`.

If sources are silent and the output can omit the fact, open a **non-blocking** DQ and leave the field blank or record the absence. Examples: no exception evidence, silent minutes, blank test data, a blank step owner, an omitted optional enrich file. An observation that a decision is missing is still asked as a stakeholder question. The question does not fill the missing fact. A file, path, or overwrite question does not replace that stakeholder question. A source conflict, a missing decision, a scope ambiguity, an approval gap, and an undefined business rule are blocking even when a story could omit the sentence. An exception, success criterion, or dependency stays non-blocking when the story can omit it.

`ASSUMPTION-USEVAL-*` stays a non-blocking method assumption. The evaluation report stays Draft. It does not block command delivery.

Prohibited without explicit source: new domain rules, user-facing microcopy, error semantics, authz decisions, merge/dedupe policy, a platform or application name, a parent Feature, a failure path, a column, or a catalog id.

Conflicts: `BLOCKED_CONFLICT` is a blocking DQ. Do not pick a side. Precedence: approved story/BRD → approved UX → approved API contract → existing implementation.

## Out-of-box recipes (`/generate-test-cases-from-user-stories`)

`.claude/skills/d365-crm-oob-recipes/`, `.claude/skills/d365-fno-oob-recipes/`, `.claude/skills/d365-scm-oob-recipes/`, and, on a `--DualWrite` run, `.claude/skills/d365-dualwrite-oob-recipes/` are explicit sources for **navigation only**: the controls and the order a user clicks to perform a standard Dynamics 365 action. On an unflagged run, Area Path Node2 selects the library: Node2 CRM uses the CRM skill, Node2 Finance uses the FNO skill, and Node2 SCM uses the SCM skill. Application / ISV Finance and Operations does not override Node2. If Area Path has none of CRM, Finance, or SCM, keep the Application / ISV token fallback. When that fallback cites both applications, or none, or more than one Node2 library appears, do not pick a recipe library. A `--DualWrite` run is the exception: the flag identifies Dual-write, Application / ISV chooses the app library for that case part, and Dual-write actions use the Dual-write skill. Finance or Finance and Operations uses FNO recipes, except Area Path Node2 SCM uses SCM recipes for that F&O-side action. Do not infer Dual-write from story text. `confidence` is `explicit` when Microsoft Learn states the step and `derived` otherwise. It is never confirmed tenant behavior while `tenant_verified` is `false`.

- Precedence for a step: the story, acceptance criteria, answered clarifications, FDD, TDD, SDD, customization notes, process diagrams, existing test assets, ADO comments; then the sitemap skill for that application (`crm-sitemap-map` or `fno-sitemap-map`, observed in the tenant); then the OOB recipe, Learn citation, or release note. A lower source never overrides a higher one. Record a difference in the traceability workbook. Do not pick a side silently.
- A recipe never supplies a business rule, a default value, a required field the sources do not state, an expected business outcome, or a HeartStream-specific behavior. Cited standard D365 behavior from the application profile may support a validation, negative, boundary, limit, workflow, posting/sync, or failure outcome. Uncited product memory may not. A missing citation is a blocking gap before case JSON. After a waive, that case may remain a blocked shell. An unverified exact message is never quoted.
- A recipe label that differs from the story's word (for example Phone Call and call) is written with the recipe label. The difference is recorded on the recipe, not guessed per case.
- A named customization is not replaced with standard D365 behavior. A code repo is read-only evidence for a customization the story already names.
