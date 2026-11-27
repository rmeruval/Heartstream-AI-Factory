---
description: Prevent invented behavior
alwaysApply: true
---

# Behavior Provenance and Anti-Invention

Every non-trivial behavior statement must carry: `behavior_id`, `statement`, `source_path`, `source_locator`, `confidence` (`explicit` | `derived` | `assumption`).

If sources are silent on a business fact the output would have to state, open a **blocking** DQ (`uncited_term`, or the matching condition in `.claude/templates/plan-as-input-protocol.md`). Do not fill the fact and do not mark Ready/Done while that row is `open`. On `/generate-user-stories-from-transcript`, do not author the user story that would state that fact until the row is `answered` or `waived`.

If sources are silent and the output can omit the fact, open a **non-blocking** DQ and leave the field blank or record the absence. Examples: no exception evidence, silent minutes, blank test data, a blank step owner, an omitted optional enrich file. An observation that a decision is missing is still asked as a stakeholder question. The question does not fill the missing fact. A file, path, or overwrite question does not replace that stakeholder question. A source conflict, a missing decision, a scope ambiguity, an approval gap, and an undefined business rule are blocking even when a story could omit the sentence. An exception, success criterion, or dependency stays non-blocking when the story can omit it.

`ASSUMPTION-USEVAL-*` and `ASSUMPTION-USHTML-001` stay non-blocking method assumptions. The evaluation report stays Draft. They do not block command delivery.

Prohibited without explicit source: new domain rules, user-facing microcopy, error semantics, authz decisions, merge/dedupe policy, a platform or application name, a parent Feature, a failure path, a column, or a catalog id.

Conflicts: `BLOCKED_CONFLICT` is a blocking DQ. Do not pick a side. Precedence: approved story/BRD → approved UX → approved API contract → existing implementation.
