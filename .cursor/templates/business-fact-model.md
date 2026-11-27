# Unified business fact model

Built by `scripts/business_reconciliation.py` before Act on `/generate-user-stories-from-transcript`. Persisted at `artifacts/intake/user_stories/<date>-business-fact-model.json`.

The model has one list for each of these buckets. A bucket is empty when no source stated that kind of fact.

- Actors
- Decisions
- Business rules
- Scope statements
- Approvals
- Repositories
- Dependencies
- Notifications
- Success criteria
- Validation rules
- Exception paths
- Reporting requirements

Each fact keeps `statement`, `source_role`, `source_path`, and `source_locator`. Roles are transcript, minutes, pre-read, knowledge base, prerequisite, and notes.

Reconciliation compares those facts before any user story is written. A conflicting pair cites every participating source. The operator question asks for the decision. It does not choose a side.

Always blocking: source conflict, requirement conflict, missing decision, scope ambiguity, approval gap, business-rule gap.

Blocking only when the story would invent the behavior, the scope depends on the answer, or the acceptance criteria depend on the answer: exception gap, success-criteria gap, dependency gap.

Non-blocking: minutes that are silent, an optional recipient, and other supporting omissions.

Exit 2 means Act does not start. Exit 0 means those business clarifications are answered or waived. The script does not write the Open DQ register. The orchestrator appends the blocking rows. `scripts/clarification_priority.py` still chooses the wording and does not itself change `blocking`.
