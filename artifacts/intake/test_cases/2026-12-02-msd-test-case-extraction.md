# MSD test-case extraction

Source: data (19).csv
Date: 2026-12-02
Cases: 31

Application / ISV is empty. No story title, description, or acceptance criterion cites an application token. Story 116917 names HS D365CE_Business_Data_Dictionary.xlsx. The Opportunity sheet header reads App: Sales, Customer Insights.

## TC-116767-001
- Title: 116767-AC1 — Verify: multiple contacts can be added
- behavior_id: TC-116767-001
- statement: 116767-AC1 — Verify: multiple contacts can be added
- source_path: data (19).csv
- source_locator: data (19).csv#row-2#AC1
- confidence: explicit
- traceability: US:116767, AC:AC-116767-01

## TC-116767-002
- Title: 116767-AC2 — Verify: a contact stores one deal-specific role
- behavior_id: TC-116767-002
- statement: 116767-AC2 — Verify: a contact stores one deal-specific role
- source_path: data (19).csv
- source_locator: data (19).csv#row-2#AC2
- confidence: explicit
- traceability: US:116767, AC:AC-116767-02

## TC-116767-003
- Title: 116767-AC3 — Verify: stakeholders and their roles stay visible
- behavior_id: TC-116767-003
- statement: 116767-AC3 — Verify: stakeholders and their roles stay visible
- source_path: data (19).csv
- source_locator: data (19).csv#row-2#AC3
- confidence: explicit
- traceability: US:116767, AC:AC-116767-03

## TC-116767-004
- Title: 116767-AC4 — Verify: regional variations or exceptions
- behavior_id: TC-116767-004
- statement: 116767-AC4 — Verify: regional variations or exceptions
- source_path: data (19).csv
- source_locator: data (19).csv#row-2#AC4
- confidence: derived
- traceability: US:116767, AC:AC-116767-04
- query: Q-116767-02
- comments: The criterion asks for regional variations or exceptions and does not state them. See Q-116767-02.

## TC-116917-001
- Title: 116917-AC1/AC2 — Verify: an opportunity is created for an existing account
- behavior_id: TC-116917-001
- statement: 116917-AC1/AC2 — Verify: an opportunity is created for an existing account
- source_path: data (19).csv
- source_locator: data (19).csv#row-3#AC1
- confidence: explicit
- traceability: US:116917, AC:AC-116917-01, AC:AC-116917-02

## TC-116917-002
- Title: 116917-AC3 — Verify: dictionary fields appear on the opportunity form
- behavior_id: TC-116917-002
- statement: 116917-AC3 — Verify: dictionary fields appear on the opportunity form
- source_path: data (19).csv
- source_locator: data (19).csv#row-3#AC3
- confidence: explicit
- traceability: US:116917, AC:AC-116917-03
- query: Q-116917-03
- comments: Selling Partner, ZINFI Opportunity / Deal ID, and Market Segment / Vertical have no logical name in the Opportunity sheet and are not confirmed as built. See Q-116917-03.

## TC-116917-003
- Title: 116917-DD — Verify: Owner is captured though no criterion names it
- behavior_id: TC-116917-003
- statement: 116917-DD — Verify: Owner is captured though no criterion names it
- source_path: data (19).csv
- source_locator: data (19).csv#row-3#DD
- confidence: derived
- traceability: US:116917
- query: Q-116917-04
- comments: Owner is mandatory on the Opportunity sheet and no acceptance criterion names Owner. See Q-116917-04.

## TC-116917-004
- Title: 116917-AC4 — Verify: regional variations or exceptions
- behavior_id: TC-116917-004
- statement: 116917-AC4 — Verify: regional variations or exceptions
- source_path: data (19).csv
- source_locator: data (19).csv#row-3#AC4
- confidence: derived
- traceability: US:116917, AC:AC-116917-04
- query: Q-116917-02
- comments: The criterion asks for regional variations or exceptions and does not state them. See Q-116917-02.

## TC-116918-001
- Title: 116918-AC1 — Verify: stages appear in the agreed order
- behavior_id: TC-116918-001
- statement: 116918-AC1 — Verify: stages appear in the agreed order
- source_path: data (19).csv
- source_locator: data (19).csv#row-4#AC1
- confidence: explicit
- traceability: US:116918, AC:AC-116918-01

## TC-116918-002
- Title: 116918-AC2 — Verify: a direct opportunity uses the core stages
- behavior_id: TC-116918-002
- statement: 116918-AC2 — Verify: a direct opportunity uses the core stages
- source_path: data (19).csv
- source_locator: data (19).csv#row-4#AC2-direct
- confidence: explicit
- traceability: US:116918, AC:AC-116918-02

## TC-116918-003
- Title: 116918-AC2 — Verify: a partner opportunity uses the core stages
- behavior_id: TC-116918-003
- statement: 116918-AC2 — Verify: a partner opportunity uses the core stages
- source_path: data (19).csv
- source_locator: data (19).csv#row-4#AC2-partner
- confidence: explicit
- traceability: US:116918, AC:AC-116918-02

## TC-116918-004
- Title: 116918-AC3 — Verify: a stage change is date-stamped
- behavior_id: TC-116918-004
- statement: 116918-AC3 — Verify: a stage change is date-stamped
- source_path: data (19).csv
- source_locator: data (19).csv#row-4#AC3
- confidence: explicit
- traceability: US:116918, AC:AC-116918-03

## TC-116918-005
- Title: 116918-AC4 — Verify: regional variations or exceptions
- behavior_id: TC-116918-005
- statement: 116918-AC4 — Verify: regional variations or exceptions
- source_path: data (19).csv
- source_locator: data (19).csv#row-4#AC4
- confidence: derived
- traceability: US:116918, AC:AC-116918-04
- query: Q-116918-02
- comments: The criterion asks for regional variations or exceptions and does not state them. See Q-116918-02.

## TC-116920-001
- Title: 116920-AC1/AC2/AC3/AC4/AC6/AC8 — Verify: an opportunity closes as Won
- behavior_id: TC-116920-001
- statement: 116920-AC1/AC2/AC3/AC4/AC6/AC8 — Verify: an opportunity closes as Won
- source_path: data (19).csv
- source_locator: data (19).csv#row-5#AC1-won
- confidence: explicit
- traceability: US:116920, AC:AC-116920-01, AC:AC-116920-02, AC:AC-116920-03, AC:AC-116920-04, AC:AC-116920-06, AC:AC-116920-08

## TC-116920-002
- Title: 116920-AC1/AC3/AC5/AC6/AC9 — Verify: a lost opportunity closes as Cancelled
- behavior_id: TC-116920-002
- statement: 116920-AC1/AC3/AC5/AC6/AC9 — Verify: a lost opportunity closes as Cancelled
- source_path: data (19).csv
- source_locator: data (19).csv#row-5#AC3-cancelled
- confidence: explicit
- traceability: US:116920, AC:AC-116920-01, AC:AC-116920-03, AC:AC-116920-05, AC:AC-116920-06, AC:AC-116920-09

## TC-116920-003
- Title: 116920-AC3/AC5 — Verify: a lost opportunity closes as Outsold
- behavior_id: TC-116920-003
- statement: 116920-AC3/AC5 — Verify: a lost opportunity closes as Outsold
- source_path: data (19).csv
- source_locator: data (19).csv#row-5#AC3-outsold
- confidence: explicit
- traceability: US:116920, AC:AC-116920-03, AC:AC-116920-05

## TC-116920-004
- Title: 116920-AC7 — Verify: competitor is captured on closure
- behavior_id: TC-116920-004
- statement: 116920-AC7 — Verify: competitor is captured on closure
- source_path: data (19).csv
- source_locator: data (19).csv#row-5#AC7
- confidence: explicit
- traceability: US:116920, AC:AC-116920-07
- query: Q-116920-06
- comments: The criterion says competitor is captured where applicable and does not state when it applies. See Q-116920-06.

## TC-116920-005
- Title: 116920-AC10 — Verify: a closed opportunity keeps its closure details
- behavior_id: TC-116920-005
- statement: 116920-AC10 — Verify: a closed opportunity keeps its closure details
- source_path: data (19).csv
- source_locator: data (19).csv#row-5#AC10
- confidence: explicit
- traceability: US:116920, AC:AC-116920-10

## TC-116920-006
- Title: 116920-AC4 — Verify: a Won close with Actual revenue empty
- behavior_id: TC-116920-006
- statement: 116920-AC4 — Verify: a Won close with Actual revenue empty
- source_path: data (19).csv
- source_locator: data (19).csv#row-5#AC4-empty
- confidence: derived
- traceability: US:116920, AC:AC-116920-04
- query: Q-116920-03
- comments: Actual revenue is mandatory for Won opportunities. The criterion does not state what the tester sees when it is empty. See Q-116920-03.

## TC-116920-007
- Title: 116920-AC5 — Verify: a Lost close with Lost revenue empty
- behavior_id: TC-116920-007
- statement: 116920-AC5 — Verify: a Lost close with Lost revenue empty
- source_path: data (19).csv
- source_locator: data (19).csv#row-5#AC5-empty
- confidence: derived
- traceability: US:116920, AC:AC-116920-05
- query: Q-116920-04
- comments: Lost revenue is mandatory for Lost opportunities. The criterion does not state what the tester sees when it is empty. See Q-116920-04.

## TC-116920-008
- Title: 116920-AC6 — Verify: a close with Close date empty
- behavior_id: TC-116920-008
- statement: 116920-AC6 — Verify: a close with Close date empty
- source_path: data (19).csv
- source_locator: data (19).csv#row-5#AC6-empty
- confidence: derived
- traceability: US:116920, AC:AC-116920-06
- query: Q-116920-05
- comments: Close date is mandatory. The criterion does not state what the tester sees when it is empty. See Q-116920-05.

## TC-116920-009
- Title: 116920-AC9 — Verify: a Lost close without a status reason
- behavior_id: TC-116920-009
- statement: 116920-AC9 — Verify: a Lost close without a status reason
- source_path: data (19).csv
- source_locator: data (19).csv#row-5#AC9-empty
- confidence: derived
- traceability: US:116920, AC:AC-116920-09
- query: Q-116920-07
- comments: A Lost close must have a status reason before closure. The criterion does not state what the tester sees when it is empty. See Q-116920-07.

## TC-116920-010
- Title: 116920-AC11 — Verify: regional variations or exceptions
- behavior_id: TC-116920-010
- statement: 116920-AC11 — Verify: regional variations or exceptions
- source_path: data (19).csv
- source_locator: data (19).csv#row-5#AC11
- confidence: derived
- traceability: US:116920, AC:AC-116920-11
- query: Q-116920-02
- comments: The criterion asks for regional variations or exceptions and does not state them. See Q-116920-02.

## TC-116937-001
- Title: 116937-AC1 — Verify: activities appear in chronological order
- behavior_id: TC-116937-001
- statement: 116937-AC1 — Verify: activities appear in chronological order
- source_path: data (19).csv
- source_locator: data (19).csv#row-6#AC1
- confidence: explicit
- traceability: US:116937, AC:AC-116937-01

## TC-116937-002
- Title: 116937-AC2 — Verify: a user can create an email
- behavior_id: TC-116937-002
- statement: 116937-AC2 — Verify: a user can create an email
- source_path: data (19).csv
- source_locator: data (19).csv#row-6#AC2-email
- confidence: explicit
- traceability: US:116937, AC:AC-116937-02

## TC-116937-003
- Title: 116937-AC2 — Verify: a user can create a call
- behavior_id: TC-116937-003
- statement: 116937-AC2 — Verify: a user can create a call
- source_path: data (19).csv
- source_locator: data (19).csv#row-6#AC2-call
- confidence: explicit
- traceability: US:116937, AC:AC-116937-02

## TC-116937-004
- Title: 116937-AC2 — Verify: a user can create a meeting
- behavior_id: TC-116937-004
- statement: 116937-AC2 — Verify: a user can create a meeting
- source_path: data (19).csv
- source_locator: data (19).csv#row-6#AC2-meeting
- confidence: explicit
- traceability: US:116937, AC:AC-116937-02

## TC-116937-005
- Title: 116937-AC2 — Verify: a user can create a note
- behavior_id: TC-116937-005
- statement: 116937-AC2 — Verify: a user can create a note
- source_path: data (19).csv
- source_locator: data (19).csv#row-6#AC2-note
- confidence: explicit
- traceability: US:116937, AC:AC-116937-02

## TC-116937-006
- Title: 116937-AC2 — Verify: a user can create a task
- behavior_id: TC-116937-006
- statement: 116937-AC2 — Verify: a user can create a task
- source_path: data (19).csv
- source_locator: data (19).csv#row-6#AC2-task
- confidence: explicit
- traceability: US:116937, AC:AC-116937-02

## TC-116937-007
- Title: 116937-AC3 — Verify: a Teams workspace can be linked
- behavior_id: TC-116937-007
- statement: 116937-AC3 — Verify: a Teams workspace can be linked
- source_path: data (19).csv
- source_locator: data (19).csv#row-6#AC3
- confidence: explicit
- traceability: US:116937, AC:AC-116937-03

## TC-116937-008
- Title: 116937-AC4 — Verify: the Copilot opportunity summary is visible
- behavior_id: TC-116937-008
- statement: 116937-AC4 — Verify: the Copilot opportunity summary is visible
- source_path: data (19).csv
- source_locator: data (19).csv#row-6#AC4
- confidence: explicit
- traceability: US:116937, AC:AC-116937-04
