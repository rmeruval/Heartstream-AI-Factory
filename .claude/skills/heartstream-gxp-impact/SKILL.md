---
name: heartstream-gxp-impact
description: >-
  HeartStream GxP impact criteria for a user story. Use after the story text
  exists, during /generate-user-stories-from-transcript, to set GxP Impact to
  Yes or No with a short reason, or to leave it pending. Reuse a connected
  story only when the cited text shows the same record. Need Clarification is
  written only when the operator waives that question, and the reason says
  which use is unnamed. Do not use for test cases.
---

# HeartStream GxP impact

Sources encoded here: `GxP-Knowledge Base Article.docx`, `GxP Compliance Training.pdf` (October 2026), `Role Based GxP Control Checklists.docx`, and the 29 October 2026 user-story assessment transcript `GxP Discussion based on User stories in ADO-20261029_180218-Meeting Recording-en-IN.docx`. This skill is the runtime authority. Do not re-read those files during a story run.

GxP means Good Practice. A story is GxP-relevant when the business process it supports can affect product quality, patient safety, data integrity, or a regulatory decision. The application, module, Feature name, and Title do not decide this.

The value is a delivery-team flag. It is not the client's confirmed classification. QMS facilitates the assessment. The client confirms the final classification. Write `Yes` or `No` in **GxP Impact** only when the cited text supports that value. Write why in **GxP Reasoning**. A label alone is not a reason. Do not write **Need Clarification** from this skill. That value is written only when the operator waives the question in `scripts/gxp_impact_gate.py`. Do not write a GxP sentence into Description.

## When

**gxp-impact-classifier** applies this skill after **fit-gap-classifier** has set Fit Gap Status, and before **user-story-type-classifier**. Read every User Story in the rows file before writing **GxP Impact**. Leave Workshop, Feature, Epic, Issue, Risk, Task, and Test Case blank. `/expand-test-coverage` does not use this skill.

## Before Yes or No

Group User Stories that name the same business object. The object is the record the story creates, updates, or reads: product, partner, contract, case, timer, certification, or install base. Take the name from Title 3, Description, acceptance criteria, and the cited excerpts.

Connected-story context may be reused only when the cited text establishes record identity. Identity is established when an excerpt does one of these:

- It states that the record in this story is the record in the connected story.
- Both excerpts name one identifier for that record.
- One excerpt continues a record the other excerpt has just named, and the locator shows that continuation.

Shared object type, Feature, workshop, `msd365_business_entity`, or process area alone does not establish identity. Do not copy the other story's **GxP Impact**. Reuse only a use that the connected excerpt states, and cite that story's Title 3 and transcript locator in **GxP Reasoning**.

When identity is uncertain, leave **GxP Impact** blank. The pending reason names the two records and asks whether they are the same one. Example: `Pending question: whether the product received from finance and operations is the product record used for install base, cases, warranties, parts orders, and faults. Question: Is the product received from finance and operations the same product record used for install base, cases, warranties, parts orders, and faults?`

## How to classify

Use this story's excerpt. When record identity is established, also use the connected story's cited use.

1. State what the functionality does and how the business uses it.
2. State what the control, approval, selection, status, timer, or record actually confirms.
3. Apply the decision test to that use:
   - Regulated process, regulated data or record, or regulated decision: `Yes`.
   - The cited use can affect product quality, patient safety, data integrity, compliance, a complaint or recall investigation, or a regulatory decision: `Yes`.
   - The cited use is planning, financial authority, commercial sourcing, or sales pipeline, and none of those effects are in the cited text: `No`.
4. A commercial or financial activity in the same story is not the reason for `Yes`. Name it in **GxP Reasoning** only when the cited text names that activity, and keep it separate from the reason.
5. An approval history, an audit trail, access control, or retained evidence does not make a story `Yes`. Those controls are required after a story is `Yes`. On a commercial or planning story they support accountability for that commercial or planning decision.
6. Words such as approved, validated, and accept follow what they confirm. Quality release, supplier qualification, and material specification conformance are `Yes`. A checked planning quantity, spending authority, or a commercially selected quote is `No`.

Write `Yes` or `No` only when this excerpt, or a connected excerpt whose record identity is established, names both the record and the use the decision test needs: a fault, a warranty, a complaint, device-service qualification, or another regulated use the excerpt states. Write `Failure could` only when the excerpt states that effect. That sentence restates the cited use. It does not supply a use the excerpt omits.

Leave **GxP Impact** blank and write `Pending question:` plus `Question:` when any of these are true:

- The excerpt does not name that use, and no connected excerpt with established record identity names it.
- The Yes or No depends on a `Failure could` effect the excerpt does not state.
- The same story has a commercial use and a service use, and the excerpt does not say which one the record controls.
- The classifier would be choosing between two plausible uses.
- Record identity with a connected story is uncertain.

Do not guess the use. Do not write `Need Clarification` from this skill. When the cited text does not name the process, the downstream use, or what the approval, quote, case, timer, or certification controls, do not set `Yes`, do not set `No`, and do not set `Need Clarification`. Leave **GxP Impact** blank. In **GxP Reasoning**, write `Pending question: <short missing fact>. Question: <one question>?` The missing fact is a noun phrase, such as `whether this training status qualifies device service`. `scripts/gxp_impact_gate.py` opens one blocking question per pending story after User Story Type and before the working CSV. That question is not a Clarification question. Doubt is that pending row, not a Yes or No.

## GxP Reasoning

Each finished reason names the record and the use. "This is a GxP system" is not a reason. Keep the reason to one or two sentences. Do not invent a failure effect the cited text does not state.

- `Yes because <record> is used for <cited quality use> (<this story or the linked Title 3>, <locator>).`
- `No because <record> is used for <cited planning or commercial use> (<locator>).`
- `Pending question: <short missing fact>. Question: <one question>?` This is not a finished value. It must not remain on a row whose **GxP Impact** is `Yes`, `No`, or `Need Clarification`.

When the operator answers the gate, the reason is:

- `Yes because the operator answered Yes. The story <what the record is>. The cited text did not name <short missing fact>. Question: <the question that was asked>.`
- `No because the operator answered No. The story <what the record is>. The cited text did not name <short missing fact>. Question: <the question that was asked>.`
- `Need Clarification because the cited text does not name <short missing fact>. The story <what the record is>. Question: <the question that was asked>?`

The waive reason explains the unnamed use. It does not say that the operator waived the question.

## Yes

Set `Yes` when the decision test is met from the cited text:

- Batch or QA release, or who may make that release decision. Which system holds the decision can still be open.
- Inventory status, quarantine, or whether quality-held stock becomes available.
- Product or material master, BOM, product version, or mapped value from PLM used downstream. A successful interface run does not prove the values are correct.
- Genealogy, traceability, market or label variation, or reverse logistics for a product or material.
- Approved supplier status, or supplier performance when the cited metric includes quality. A vendor change on a direct material used in the regulated supply chain is `Yes` when the wrong material or an unapproved source can be purchased.
- Procurement and product receipt of GxP products or materials, including the inventory record of what was ordered and received. Invoice matching and payment in the same story stay financial and are not the reason.
- Customer feedback or cases about product failure, product quality, or a complaint, including transfer from Zinfi to Dynamics and assessment in Viva. Triage, escalation, and a customer-service chat are included when a miss or a delay can affect complaint assessment or a quality investigation.
- Investigation findings or evidence that must stay traceable.
- Installed-base end customer, owner, placement, or location. A wrong location can delay finding a device for recall or complaint.
- An integration that moves GxP-relevant data: completeness, accuracy, mapping, rejected or missing transactions, and logging.
- Migration of data elements that are in GxP scope. A one-time migration does not remove that scope.
- Training or certification status that qualifies someone to service a device or handle complaints.
- A status or timer that controls a complaint deadline or another required quality action.

## No

Set `No` only when the cited use is commercial, financial, or operational planning and the decision test is not met:

- Review and approval of planned orders from demand, safety stock, and forecasts. The approval is a planning decision about quantity and date.
- Approval of requisitions or orders by monetary value or organizational spending authority.
- RFQ, quotation comparison, and acceptance of a quote when that acceptance selects vendor and price on commercial terms and does not qualify the supplier or confirm material specification.
- Partner lead status sync, or sales opportunity stages such as Identify, Qualify, Develop, and Propose, used for pipeline and forecast.
- An SLA timer used only to measure commercial customer-service performance.
- Sales-training or certification status that does not qualify device servicing or complaint handling.
- A general product enquiry or an ordinary commercial request.

Reclassify a commercial status, timer, training record, or approval as `Yes` when the cited behavior shows it controls regulated distribution, complaint handling, servicing qualification, supplier qualification, material suitability, or another quality activity.

## Pending question

Leave **GxP Impact** blank and write the pending-question reason when the cited text is short of the use, when record identity is uncertain, and when a Yes or No would be a doubt. Doubt means the excerpt does not name both the record and the regulated use, the Yes or No depends on a `Failure could` effect the excerpt does not state, a commercial use and a service use sit in the same story and the excerpt does not say which one the record controls, the classifier would be choosing between two plausible uses, or a connected story shares only an object type. Do not write `Need Clarification` for these rows:

- Partner classification or partner data that says it feeds downstream processes and does not name those processes.
- A service case created from email when the cited text does not say whether the channel carries device failure or performance issues, or only an administrative enquiry.
- Case routing or queue assignment when the cited text does not say whether the cases include device failure, a complaint, or a compliance issue.
- An SLA timer or a certification status when the cited text does not say which deadline or which qualification it controls.
