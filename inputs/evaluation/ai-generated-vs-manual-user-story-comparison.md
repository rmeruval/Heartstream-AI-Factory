# AI-generated vs manual user story comparison

Comparison date: 6 November 2026.

Sources compared:

- Manual: `Workshop _ 20. CRM.csv` (workshop 20, CRM, 3 November 2026). Four user stories, IDs 119490, 119491, 119492, and 119493. Two described features (annexure 43 and annexure 447) and one feature header with no description and no stories (OOB BPM 8).
- AI: `2026-11-06-user-stories-from-transcript.xlsx`, sheet `User Stories- Workshop`. Eight user stories. The ID column is empty, so this comparison labels them AI-US-01 through AI-US-08 in workbook order. Two issue rows sit after the stories and are excluded from the story counts.

Workshop facts used to separate a supported addition from an unsupported one come from the 3 November 2026 transcript (`artifacts/intake/.pipeline/2026-11-06-transcript.txt`), checked against the cited-fact register in `artifacts/intake/2026-11-06-transcript-story-extraction.md`. Matching is by business capability and outcome. Wording differences alone do not create a miss. A criterion is missing only when the business check itself is absent.

## Section 1: Executive Summary

**Overall alignment score: 64.1%.**

The score is the average of two weighted fidelities. A strong match scores 1, a partial match scores 0.5, and a miss scores 0.

- Story fidelity: (1 strong + 3 × 0.5) / 4 manual stories = 62.5%.
- Acceptance-criteria fidelity: (8 strong + 5 × 0.5) / 16 manual acceptance criteria = 65.625%.
- Average: (62.5 + 65.625) / 2 = 64.1%.

Every manual story has an AI counterpart. The score is below 100% because three of the four counterparts are partial: they keep the capability and drop or thin a business check the manual story treats as acceptance criteria. The AI file also splits two manual stories into a second story. That split is a granularity difference, not a missing capability.

### Story coverage summary

| Item | Result |
|------|--------|
| Total manual stories | 4 |
| Total AI stories | 8 |
| Strong match | 1 (119490 ↔ AI-US-01) |
| Partial match | 3 |
| Missing stories | 0 |
| Additional AI stories | 4 |

Story coverage, counted as any strong or partial counterpart, is 100% (4 of 4). Weighted fidelity is 62.5%.

### Acceptance criteria coverage summary

| Item | Result |
|------|--------|
| Manual acceptance criteria | 16 |
| AI acceptance criteria | 33 |
| Strong match | 8 (50% of manual) |
| Partial match | 5 (31% of manual) |
| Missing | 3 (19% of manual) |
| Additional AI criteria with no manual-story counterpart | 16 |

Acceptance-criteria coverage, counted as strong or partial, is 81% (13 of 16). Weighted fidelity is 65.6%.

The three manual criteria with no AI counterpart are: maintenance of the approved-product list (add and remove), audit history of that list, and retention of existing contract history. Training status is partial: completion status is on the partner record, and the related product is not.

### Traceability coverage summary

| Trace | Coverage |
|-------|----------|
| Requirement → story | 100% (4 of 4 manual stories) |
| Feature → story, described capabilities | 100% (annexure 43 and annexure 447) |
| Feature headers | 67% (2 of 3; OOB BPM 8 has no AI feature row) |
| Acceptance criteria | 81% (13 of 16) |

### Review effort summary

**Overall review effort: Medium.**

All eight AI stories need a human pass. Six need wording, placement, or classification edits. Two need a scope or rule confirmation before extra acceptance criteria are treated as approved: the approved-product maintenance rules, and the contract field list. None need to be rewritten from a wrong capability. The two AI issue rows record open workshop questions and stay out of the story backlog until those questions are answered.

### Overall recommendation

Keep both files. Use the manual stories as the build baseline for the four shared capabilities, and decide explicitly whether to keep the three manual acceptance criteria the AI stories do not carry. Use the AI file for workshop outcomes the manual stories do not contain as stories: internal CSPP/CSPI handling, readiness tracking kept outside CRM, the same-process rule as its own story, and a structured contract lookup. Those four are in the 3 November transcript. Hold the contract field list until the named field review is complete. Align Fit Gap and GxP in one pass: the manual file marks three stories Fit and all four GxP No; the AI file marks the release stories Gap, the contract stories Partial Fit, and all eight GxP Yes.

## Section 2: Story-level mapping

AI story IDs are workbook labels. The Excel ID cell is blank on every row.

### Strong matches

| Manual Story ID | Manual Story | AI Story ID | AI Story | Match Type | Comments |
|-----------------|--------------|-------------|----------|------------|----------|
| 119490 | Receive New Products from F&O for Service Use | AI-US-01 | Receive a released product in CRM for launch readiness | Strong | Same capability and outcome: a new product reaches CRM by dual-write from F&O, with no manual product setup, and can be used for install base, cases, warranties, and parts orders. The manual persona is System and the type is Interface. The AI persona is “HeartStream service department member.” The manual “same process in every region” criterion is moved to AI-US-02. The AI criterion adds fault recording, which the 3 November transcript states at 26:16 and the manual acceptance criteria omit. Manual Fit / GxP No; AI Gap / GxP Yes. |

### Partial matches

| Manual Story ID | Manual Story | AI Story ID | AI Story | Match Type | Comments |
|-----------------|--------------|-------------|----------|------------|----------|
| 119491 | Record Products Each Service Partner Is Approved to Support | AI-US-03 | Record approved products for launch readiness | Partial | Same capability: the partner record holds the products that partner is approved to support, visible with the install base. The manual story also requires add/remove maintenance and audit history. Those two criteria have no AI counterpart. The AI criterion “allowed to operate with” is stronger than “approved to support.” Manual persona is Service operations user, type Configuration/OOB, Fit, GxP No. AI type is Customization/OOB, Gap, GxP Yes. |
| 119492 | Add New Products to an Existing Service Contract | AI-US-07 | Add a product during the service contract lifecycle | Partial | Same outcome: a new product range and its regions are added by appendix to the existing service-partner contract, and a new contract is not created. The manual story also requires the appendix to be referenced on the contract, existing history to be retained, and updated coverage to be visible to service agents. Add/remove of products and regions on a related table appears on AI-US-08. Manual persona is Service contract administrator, type Configuration/OOB, Fit, GxP No. AI type is Workflow, Partial Fit, GxP Yes. |
| 119493 | Receive Partner Training and Certification Status from ZINFI | AI-US-04 | Send partner training status for product launch readiness | Partial | Same outcome: partner training and certification run in ZINFI, completion status is stored on the partner record in CRM, and CRM does not run the training. Completion status is present. The related product on that status is not. “Not conducted in CRM” is narrower than “content and records are not managed in Dynamics 365.” The AI title uses “Send”; the acceptance criteria say the status is sent to CRM. Both files mark the integration Gap. Manual GxP No; AI GxP Yes. The manual row is Area ISV and sits after feature 447; the AI row sits under feature 43, which matches the feature 43 narrative. |

### Missing stories

| Manual Story ID | Manual Story | AI Story ID | AI Story | Match Type | Comments |
|-----------------|--------------|-------------|----------|------------|----------|
| — | — | — | — | Missing | No manual user story is absent from the AI workbook. |

### Additional stories

These four AI stories have no one-to-one manual story. They are separated into workshop-supported additions and criteria that go beyond the cited facts.

| Manual Story ID | Manual Story | AI Story ID | AI Story | Match Type | Comments |
|-----------------|--------------|-------------|----------|------------|----------|
| — | No separate story. The rule is acceptance criterion 4 of 119490 and a sentence in feature 118011. | AI-US-02 | Use the same product behavior at launch | Additional — decomposition | Same service process for a new product, in every region, is already in the manual file. Transcript 9:14 states that a new product is used the same way and that the team does not plan a system with different requirements. Transcript 20:55 states the process is the same and that part numbers may differ. This is a split of a manual criterion, not a new capability. |
| — | Not in the manual stories or feature descriptions. Feature 118011 mentions partner onboarding packs only. | AI-US-05 | Keep product support instructions internal at launch | Additional — workshop requirement omitted from the manual backlog | Transcript 9:14: PSEs create a CSPP for each product, and the CSPP defines tools, training, and manpower. Transcript 13:06–14:21: CSPP/CSPI stays internal, and partners receive the relevant content through an onboarding document. The manual backlog does not contain this rule. |
| — | No story. Feature 118011 says project management handles NPI tracking, the readiness checklist, the customer service readiness report, and partner onboarding packs outside CRM. | AI-US-06 | Keep product release readiness tracking outside CRM | Additional — decomposition of the feature narrative | Transcript 16:08–22:17: NPI tracking, the checklist, and the readiness report stay with project management, and no Day 2 system was identified. Hussein at 21:02 says the readiness report is completed by country and kept in the project plan. Hussein at 22:56 names a program manager, a project manager, service, quality, and operations on the NPI team. |
| — | No story. Feature 118019 says CRM holds key contract details as structured data, products and regions sit on related tables, and the contract document is stored in another system. | AI-US-08 | Capture service contract details for lifecycle management | Additional — decomposition, with an unapproved field list | Transcript 40:10 and 41:13 support a structured lookup, a document stored elsewhere, add/remove of products and regions, and separate sales and service authorization. The named field list (agreement number, partner, agreement type, start, end, status, version) was sent to Mark Davies and Bradley for review. That review result is not in the sources. Writing the list as acceptance criteria treats an open review as a decision. |

### Rows excluded from the story counts

| Work item | Title | Treatment |
|-----------|-------|-----------|
| AI issue | InCenter replacement for partner service content is not identified | Open question. Minutes and transcript 30:07 record that a replacement is not identified. The manual file has no issue row. |
| AI issue | Install base handling for whole-unit replacement is not decided | Open question. Transcript 35:58–36:30 leaves BLS install-base handling open. The manual file has no issue row. |
| Manual feature 118027 | OOB BPM 8 Service Catalog, Lines, Types & Policy Management | Header only. Fit Gap is TBD. Description, stories, and acceptance criteria are empty. Transcript 4:17 says this topic was not deep-dived in this session. The AI workbook has no matching feature row. |

## Section 3: Metrics summary

Denominators: strong, partial, and missing percentages use the 4 manual stories. The additional percentage uses the 8 AI stories.

| Metric | Count | Percentage |
|--------|------:|----------:|
| Strong Matches | 1 | 25% of manual stories |
| Partial Matches | 3 | 75% of manual stories |
| Missing Stories | 0 | 0% of manual stories |
| Additional Stories | 4 | 50% of AI stories |

| Coverage metric | Percentage | Basis |
|-----------------|----------:|-------|
| Story coverage | 100% | 4 of 4 manual stories have a strong or partial AI counterpart |
| Story fidelity (weighted) | 62.5% | Strong = 1, partial = 0.5 |
| Acceptance criteria coverage | 81% | 13 of 16 manual criteria are strong or partial |
| Acceptance criteria fidelity (weighted) | 65.6% | (8 + 5 × 0.5) / 16 |
| Requirement traceability | 100% | 4 of 4 manual stories |
| Feature traceability | 100% | Annexure 43 and annexure 447, the two features that describe a capability |
| Feature-header traceability | 67% | 2 of 3 feature rows; OOB BPM 8 is the gap |
| Acceptance criteria traceability | 81% | 13 of 16 manual criteria |

### Traceability gaps

Manual acceptance criteria with no AI counterpart:

- 119491: approved products can be added or removed.
- 119491: changes to approved products are recorded in audit history.
- 119492: existing contract details and history are retained.

Manual criteria with only a partial AI counterpart:

- 119490: part numbers released in F&O synchronize. The AI file says the product flows by dual-write, and, on AI-US-02, that part numbers may differ by region. Those are different rules.
- 119492: the appendix is referenced on the contract. AI-US-07 says the appendix adds the product. It does not say the appendix is stored on the contract record.
- 119492: updated coverage is immediately visible to service agents. AI-US-08 says a user can look up authorized place and products.
- 119493: status shows the related product and the completion state. Completion status is on the partner record. The related product is not.
- 119493: training content and records are not managed in Dynamics 365. AI-US-04 says the training is not conducted in CRM.

Feature and requirement mappings that are absent:

- OOB BPM 8 has no AI feature row and no story on either side.
- The manual file has no story for CSPP/CSPI handling, for the outside-CRM readiness boundary, or for the structured contract-field lookup. Those requirements are in the workshop record, and the first two are partly in the manual feature descriptions.

## Section 4: Acceptance criteria comparison

| Manual Story | Manual AC Count | AI AC Count | Strong Match | Partial Match | Missing | Additional |
|--------------|----------------:|------------:|-------------:|--------------:|--------:|-----------:|
| 119490 Receive New Products from F&O for Service Use | 4 | 8 across AI-US-01 and AI-US-02 | 3 | 1 | 0 | 3 |
| 119491 Record Products Each Service Partner Is Approved to Support | 4 | 3 on AI-US-03 | 2 | 0 | 2 | 1 |
| 119492 Add New Products to an Existing Service Contract | 4 | 9 across AI-US-07 and AI-US-08 | 1 | 2 | 1 | 3 |
| 119493 Receive Partner Training and Certification Status from ZINFI | 4 | 4 on AI-US-04 | 2 | 2 | 0 | 0 |
| AI-US-05 and AI-US-06 (no manual story) | 0 | 9 | 0 | 0 | 0 | 9 |
| **Total** | **16** | **33** | **8** | **5** | **3** | **16** |

AI-US-01 and AI-US-02 are counted against 119490 because AI-US-02 is the manual “same process in all regions” criterion written as its own story. AI-US-07 and AI-US-08 are counted against 119492 because the related-table add/remove rule on AI-US-08 is the manual contract-coverage rule. AI-US-05 and AI-US-06 have no manual story, so their nine criteria are additional.

### 119490 — significant differences

Strong counterparts: no manual product setup; the product can be selected for install base, cases, warranties, and parts orders; the same service process applies in every region (this last one lives on AI-US-02).

Partial: “part numbers synchronize” is not stated. AI-US-02 says part numbers may differ by region, which is a different rule and is supported by transcript 20:55.

Additional on the AI side:

- A fault can be recorded against the product. Transcript 26:16 states this. The manual criteria list parts orders and do not list faults.
- No product-specific system requirements are planned. Transcript 9:14 states that the team does not plan a system that needs different requirements. The sentence is a design constraint, so it is less direct to test than a transaction.
- Part numbers may differ by region. Transcript 20:55 states this. It is not the same rule as “part numbers synchronize.”

The manual description already names PTC Arena → F&O → dual-write. The AI acceptance criteria repeat that path. That repetition is not counted as an additional requirement.

### 119491 — significant differences

Strong counterparts: the partner record holds the approved products; those products are visible with the install base.

Missing: add and remove as approval changes; audit history. Transcript 19:55–20:18 stops at recording, on the partner and next to the install base, the products the partner is approved to operate with. Add/remove and audit history are manual design rules. Add/remove on the contract table, which Mark accepts at 46:52, is a different object and is covered on AI-US-08.

Additional: “the products the partner is allowed to operate with.” That phrase matches Mark at 20:18. It records approval. It does not decide the open question of whether CRM blocks a service request outside the authorized country (Mark at 44:36). Neither file states that block.

### 119492 — significant differences

Strong counterpart, on AI-US-08: products and regions can be added or removed on a related table.

Partial: the appendix is the change mechanism, and a lookup of authorized place and products exists. The manual criteria also require an appendix reference stored on the contract and immediate visibility to service agents.

Missing: existing contract details and history are retained. Feature 118019 states that the contract keeps its history. The AI acceptance criteria do not.

Additional, on AI-US-08:

- A fixed field list: agreement number, partner, agreement type, start date, end date, status, and version.
- Separate sales authorization and service authorization on a sales contract, a service contract, and a combined contract. Transcript 41:13 supports the authorization split.
- The contract document stays in another system. Feature 118019 and transcript 40:10 already say this. It is additional relative to the manual story criteria.

### 119493 — significant differences

Strong counterparts: training and certification run in ZINFI; completion status is written to the partner record.

Partial: training is not conducted in CRM. The manual rule also says content and records are not managed in Dynamics 365. The status shows completion. It does not show the related product. Transcript 28:13 describes a yes-or-no completion on the service partner for the new product, and transcript 29:12 sends completion against the partner record. The product link is implied by that conversation and is not stated as a displayed field.

No additional behavior on AI-US-04. “Each partner completes those trainings in ZINFI” restates Nitesh at 29:00 and is not a separate CRM rule.

### Criteria themes

| Theme | What the two files contain |
|-------|----------------------------|
| Business rules | Shared: dual-write product availability, partner product approval, contract appendix, ZINFI completion status. Manual-only: audit history, contract history retention, product shown on the training status. AI-only: CSPP/CSPI stays internal; readiness tracking stays outside CRM; part numbers may differ by region. |
| Validation rules | Manual: a synchronized product can be selected on install base, case, warranty, and parts order. AI: the product must exist before those records, including a fault. Neither file states field-level validation, mandatory-field checks, or duplicate detection. |
| Error handling | Neither file states what the user sees when dual-write, ZINFI status, or the appendix update fails. |
| Security | AI-US-05 keeps CSPP/CSPI internal and unshared with external partners. The manual stories do not state that restriction. The manual audit-history criterion is the other control, and the AI file does not carry it. Shaik at 30:31 says service partners do not get CRM access. Neither file states that rule. |
| Data requirements | Manual feature 447 and AI-US-08 both require structured contract data, with products and regions on a related table and the document stored elsewhere. Only the AI story names the column list, and that list is still under review. |
| Workflow | Shared path: Arena to F&O to CRM; appendix onto the existing contract; ZINFI completion back to the partner. AI-US-06 places NPI tracking, the checklist, and the readiness report with project management. |
| Compliance | GxP is the compliance field in both files. Manual: No on all four stories, with no reason recorded. AI: Yes on all eight. The written reasons treat product master, servicing qualification, training status, and contract authorization as GxP-relevant. The transcript does not contain a GxP decision. This comparison does not pick a side. |

### Acceptance criteria quality

| Quality | Manual stories | AI stories |
|---------|----------------|------------|
| Specificity | High on the four stories. Each has four observable checks. | Medium. Several criteria are decisions (“no Day 2 system is identified,” “no product-specific system requirements are planned”) rather than a system check. |
| Testability | High. Add/remove, audit, selection on a named record, and status on the partner can be exercised. | Medium. The four shared capabilities are testable. Scope-boundary criteria need a document check rather than a CRM transaction. |
| Completeness | Medium against the workshop. Feature text mentions outside-CRM tracking and structured contract data, and the stories do not carry CSPP/CSPI or the field lookup. | Medium. Broader workshop coverage, thinner on audit, history, and the product shown on training status. |
| Clarity | High. Bullets are short and use the same voice. | High. Bullets are short. The title “Send partner training status” points the opposite direction from the criteria. |
| Ambiguity | Low inside the four stories. | Medium, concentrated on the unapproved field list, the “Send” title, and the generic persona. “Allowed to operate” matches the transcript and is not a block. |

## Section 5: Review findings

### Consistency assessment

**Story structure**

| Check | Rating | Reasoning |
|-------|--------|-----------|
| User persona clarity | Manual High; AI Medium | Manual actors are System, Service operations user, and Service contract administrator. Seven AI stories use “HeartStream service department member.” AI-US-06 uses project manager, which matches the outside-CRM decision. |
| Goal clarity | High on both | Each story names one outcome: receive the product, record approved products, extend the contract, or show training status. The four additional AI stories are also single-outcome. |
| Business value clarity | High on both | The “so that” lines name launch use, approved servicing, current coverage, or lookup without the contract document. |
| User story format | High on both | Manual form is “As a / I want / so that.” AI form is “As a / I need / so that.” Both are usable user stories. |

**Requirement interpretation**

| Check | Rating | Reasoning |
|-------|--------|-----------|
| Accuracy of business intent | High on the four shared capabilities | Product flow, partner approval, contract appendix, and ZINFI status match across the files and the cited workshop facts. |
| Preservation of original requirement meaning | Medium | The capability is preserved. Audit, history retention, appendix reference, agent visibility, and product-level training status are not. |
| Incorrect assumptions | Medium | One material over-specification: the contract field list is written as approved criteria while Mark Davies and Bradley were still asked to review it (Hussein at 45:40). “Allowed to operate” matches Mark at 20:18 and is not a block. “No product-specific system requirements” matches Mark at 9:14. GxP and Fit Gap disagree with the manual file. Those are classification differences, not extra business rules. |
| Missing business context | Medium | The AI stories do not carry the manual audit and history rules. The manual stories do not carry CSPP/CSPI, the outside-CRM boundary as a story, or the structured lookup as a story. |

**INVEST alignment of the AI stories**

| Principle | Rating | Reasoning |
|-----------|--------|-----------|
| Independent | Medium | AI-US-02 restates part of AI-US-01. AI-US-08 restates the product and region update that AI-US-07 introduces. The other stories can be delivered separately. |
| Negotiable | Medium | The shared outcomes leave room to negotiate. The contract field list is written as fixed criteria while the review is open. The NPI team roster is a stated fact, not an open choice. |
| Valuable | High | Each story names a launch, qualification, contract, or scope outcome a service or project user can use. |
| Estimable | Medium | The four shared capabilities can be sized. AI-US-06 has no target system. AI-US-08 depends on a field list that is still under review. |
| Small | High | Each AI story is one outcome. The split of “same process” and “structured lookup” into their own stories is a granularity change, and the capability is still present. |
| Testable | Medium | Transaction criteria can be tested. “No product-specific system requirements are planned” and “no Day 2 system is identified” need a scope decision, not a screen check. |

Manual INVEST, for comparison: the four manual stories are independent, valuable, small, and testable. They are estimable (S/3 or M/5). Negotiable is High because the acceptance criteria describe observable outcomes and do not freeze an unapproved field catalog.

### Stories requiring review

Minor modifications: wording, persona, title direction, or classification. The capability can stand.

| Story ID | Title | Reason |
|----------|-------|--------|
| AI-US-01 | Receive a released product in CRM for launch readiness | Align the persona with an interface or system actor. Reconcile Fit Gap (AI Gap, manual Fit) and GxP (AI Yes, manual No). Fault recording is in the transcript at 26:16 and can stay. |
| AI-US-02 | Use the same product behavior at launch | Valid split of manual criterion 4. Mark at 9:14 and 20:55 supports same process, no separate product requirements, and regional part numbers. Reword the design constraint so a tester can check that a new product uses the existing service process. |
| AI-US-04 | Send partner training status for product launch readiness | Retitle toward status received on the partner record. Extend “not conducted” to cover content and records if the manual rule is the baseline. Add the related product on the status if that manual detail is accepted. Reconcile GxP. |
| AI-US-05 | Keep product support instructions internal at launch | Workshop rule the manual backlog does not contain. Tools, training, and manpower are in Mark’s CSPP description at 9:14. Decide whether this stays a scope-boundary story or a CRM build story. PSEs are named for the CSPP; CSPI is the name Hussein uses for the same document. |
| AI-US-06 | Keep product release readiness tracking outside CRM | The boundary, the by-country checklist, the project roster, and the readiness report in the project plan are in the transcript. Keep it as a scope boundary. Reword “no Day 2 system is identified” so it stays a current decision and does not read as a permanent ban on a future system. |
| AI-US-07 | Add a product during the service contract lifecycle | Add history retention, a stored appendix reference, and agent visibility if the manual criteria are the baseline. Reconcile type (Workflow vs Configuration/OOB), Fit Gap, and GxP. |

### Stories requiring clarification

The capability is right. A business rule in the criteria is ahead of the sources or ahead of the manual baseline.

| Story ID | Title | Reason |
|----------|-------|--------|
| AI-US-03 | Record approved products for launch readiness | Confirm whether add/remove and audit history are in scope. They are in the manual story and are not in the transcript. “Allowed to operate” is Mark’s approval wording at 20:18. Do not turn it into a block. Whether CRM stops an out-of-country service request is still open (Mark at 44:36) and is correctly absent from both files. |
| AI-US-08 | Capture service contract details for lifecycle management | Keep the structured lookup, the related table, and the separate document store. Hold the named field list until Mark Davies and Bradley finish the review the transcript requested (Hussein at 45:40). Shaik named those fields on screen at 37:11–39:21. The review result is not in the sources. |

### Stories requiring rewrite

None. No AI story describes a different capability from the manual story it matches, and none of the four additional stories invent a module the workshop record does not discuss. Classification and missing criteria are review or clarification work.

### Traceability gaps

- Three manual acceptance criteria have no AI counterpart: approved-product maintenance, audit history, and contract history.
- Five manual acceptance criteria are only partly represented: part-number synchronization, appendix stored on the contract, immediate agent visibility, product shown on the training status, and training content left unmanaged in CRM.
- OOB BPM 8 is a manual feature header with no description and no AI feature row.
- Manual story 119493 is placed in Area ISV after feature 447. Its behavior belongs with feature 43, where the AI workbook places it.
- Open workshop questions recorded as AI issues: InCenter replacement, and BLS whole-unit install base. Open questions not recorded on either file: how readiness is conveyed to PTC Arena (Mark at 33:43), the internal LMS (Aakash at 29:36), whether CRM blocks an out-of-country service request (Mark at 44:36), the contract-field review, and the source system for service-type items, licenses, keys, and software (Durga at 49:25, deferred by Shaik at 50:11). Service partners do not receive CRM access (Shaik at 30:31). Neither story set states that access rule.

### Acceptance criteria gaps

- No error behavior for dual-write failure, a missed ZINFI status, or a rejected appendix.
- No security model beyond CSPP/CSPI staying internal.
- GxP is populated and contradictory across the two files, with no GxP decision in the cited-fact register.
- The AI contract story states a column list the workshop had not approved.

### Potential AI hallucinations

No AI story introduces a business capability the 3 November transcript does not support. One acceptance-criteria block states an unapproved list as if it were decided.

| Item | Where | Why it is flagged |
|------|-------|-------------------|
| Named contract fields as approved acceptance criteria | AI-US-08 | Shaik names agreement number, partner, agreement type, start, end, status, and version at 37:11–39:21, and describes separate sales and service authorization at 41:13. Hussein at 45:40 asks Mark Davies and Bradley to review the service fields. That review result is not in the sources. The lookup itself is agreed (Mark at 40:10 and 44:36). The column list is not. |

Checked against the transcript and not treated as hallucinations: same process and no separate product requirements (Mark at 9:14), regional part numbers (Mark at 20:55), fault recording (Mark at 26:16), “allowed to operate” (Mark at 20:18), CSPP tools, training, and manpower (Mark at 9:14), the NPI roster and by-country checklist (Hussein at 21:02 and 22:56), and ZINFI completion on the partner (Nitesh at 29:12). The two issue rows record InCenter replacement and BLS install-base handling as undecided, which matches the transcript.

### Recommended improvements

1. Merge on capability. Start from the four manual stories and keep AI-US-02, AI-US-05, AI-US-06, and AI-US-08 as separate stories. Mark the contract field list pending. The other additional criteria are in the transcript.
2. Decide the three missing manual acceptance criteria: approved-product add/remove, audit history, and contract history. Add the related product on the training status if that display is required. The transcript does not state the first three.
3. Run one classification pass for Fit Gap, GxP, user story type, and persona. Use System or an integration actor for the dual-write story, Service operations for partner approval and ZINFI status, Service contract administrator for the appendix, and project manager for tracking outside CRM.
4. Retitle AI-US-04 so the title matches status arriving in CRM.
5. Leave InCenter replacement, internal LMS, BLS install base, country restriction, Arena hand-off, and the contract field review as open questions. Do not promote them into acceptance criteria.
6. Add the OOB BPM 8 header only when that topic has a described scope. This session’s cited facts say it was not deep-dived.

## Section 6: Time comparison

These figures are planning estimates. No clock time was recorded for authoring the manual CSV. The 6 November generation audit records a blocked clarification pass and states that the public workbook was not written in that run, so this comparison does not use that audit as the generation duration of `2026-11-06-user-stories-from-transcript.xlsx`.

### Assumptions

- One analyst who already knows this workshop writes and classifies the stories.
- Manual authoring is 1.5 hours per story × 4 stories = 6.0 hours.
- The two written feature narratives take 0.75 hours each = 1.5 hours. The empty OOB BPM 8 header is not given authoring time.
- Manual classification and peer review take 1.5 hours.
- Estimated manual effort = 9.0 hours.
- AI generation of this eight-story workbook takes 0.75 hours. This is a size-based assumption, not a measured duration.
- Review of eight stories and two issues takes 3.0 hours.
- Correction takes 2.5 hours: classification alignment on the review set, and confirmation or removal of the two clarification items (approved-product maintenance rules, and the contract field list).
- Estimated AI effort, including review and correction = 6.25 hours.
- The estimate includes the four additional stories. A comparison limited to the original four manual stories would show a smaller drafting saving and a similar review cost, because those four still need the classification pass.

### Result

| Effort | Estimate |
|--------|----------|
| Estimated manual effort | 9.0 hours |
| Estimated AI effort (generation 0.75 + review 3.0 + correction 2.5) | 6.25 hours |
| Estimated time savings | 2.75 hours, **31%** |
| Estimated productivity improvement | 9.0 / 6.25 = 1.44, **44%** more of this backlog per hour |

Time savings percent is (manual − AI) / manual. Productivity improvement percent is (manual / AI) − 1. They answer different questions, so they are not the same number.

Per story, the manual set is 9.0 / 4 = 2.25 hours, and the AI set including review and correction is 6.25 / 8 = 0.78 hours. That per-story gap is larger because the AI file contains more stories of uneven fidelity. The 31% figure is the one to use for this backlog, because review and correction are included and the extra stories are part of the AI deliverable.

The saving stays moderate on a four-story baseline. Most of the remaining time is the Medium review: persona, Fit Gap, GxP, three missing acceptance criteria, and the unapproved contract field list.
