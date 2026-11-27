# Chat extract — Lead Scoring test cases

Date: 23–24 November 2026  
Command: `/generate-test-cases-from-user-stories`  
Source: `67 - Lead Scoring & Qualification Business Process User Stories.csv`

## 1. Generate the test cases

**User:** `/generate-test-cases-from-user-stories` on `67 - Lead Scoring & Qualification Business Process User Stories.csv`.

**Assistant:** The output path was clear and the CSV passed the intake-safety scan. Seventeen user stories were extracted. One test case was written for each stated acceptance-criterion branch, using the story text and the recorded Sales Hub lead screens.

The workbook shape check passed: 17 user stories and 50 test cases. The run then stopped for package approval. Nothing was uploaded to Azure DevOps. No parent Feature id resolved. User Story ids come from the source `ID` column.

Public workbook: `artifacts/intake/test_cases/2026-11-23-msd-user-story-test-cases.xlsx`

BLOCKED

Open Questions:

- **DQ-TC-APPROVAL-001** Approve this test-case package for Azure DevOps?

| Test case | User Story |
| --- | --- |
| 110464 AC1.1, AC2.1, AC3.1 | 110464 |
| 110465 AC1.1, AC2.1, AC3.1 | 110465 |
| 110466 AC1.1, AC2.1, AC3.1 | 110466 |
| 110467 AC1.1 | 110467 |
| 110468 AC1.1, AC2.1, AC3.1 | 110468 |
| 110469 AC1.1, AC2.1, AC3.1, AC3.2 | 110469 |
| 110470 AC1.1, AC2.1, AC3.1 | 110470 |
| 110471 AC1.1, AC2.1, AC2.2, AC2.3, AC3.1, AC3.2 | 110471 |
| 110472 AC1.1, AC2.1, AC3.1 | 110472 |
| 110473 AC1.1, AC2.1, AC3.1 | 110473 |
| 110474 AC1.1, AC2.1, AC3.1 | 110474 |
| 110475 AC1.1, AC2.1, AC3.1 | 110475 |
| 110476 AC1.1, AC2.1, AC3.1 | 110476 |
| 110477 AC1.1, AC2.1 | 110477 |
| 110478 AC1.1, AC2.1, AC3.1 | 110478 |
| 110479 AC1.1, AC2.1, AC3.1 | 110479 |
| 119416 AC1.1 | 119416 |

- **Approve**
- **Reject**
- **Review First**

Action required: answer or waive `DQ-TC-APPROVAL-001`.

A later confirmation repeated that the shape check succeeded and the run stays blocked on that approval.

## 2. Are the steps complete outside Day 2 / ISV?

**User:** Are the steps complete for test cases other than Day 2 / ISV?

**Assistant:** No. The Day 2 CRM cases cover each acceptance criterion, but most steps are not complete enough to execute on Sales Hub.

The two `Day 2\ISV\Zinfi` stories are 110469 and 110470. Every other case is `Day 2\CRM\Lead to Opportunity\Sales`. Those CRM steps state the story outcome. They name a Sales Hub control only where the sitemap already records one. The lead form has no field named Budget, Purchase Timeframe, Partner, Region, or Score, and no control named Sales Ready, Nurture, or Low Priority.

| Stories | What a tester can actually do | What the step still leaves open |
| --- | --- | --- |
| 110467, 119416 | Open the lead, choose **Assign**, pick **User or team** | Geography, coverage, company profile, volume, and deal size are not a control |
| 110476 AC1 | Open **Disqualify** and choose Lost, Cannot Contact, No Longer Interested, or Canceled | AC3, "report by reason, owner, source, and region," names no report |
| 110477 AC1 | Choose **Reactivate Lead** | The story says return to nurture. The observed command set Status back to New |
| 110478 | Save a matching lead, review **Duplicate records found**, choose **Ignore and save** | These are the most complete CRM steps |
| 110474 AC2 | Open the opportunity **Quotes** tab and choose **New Quote** | AC3 says "initiate the order" and names no command. **Create Order** was not on the quote bar |
| 110464, 110465, 110466 | **New**, **Save**, **Lead Source**, and **Qualify** exist | Product, deal size, installed base, budget, quantity, timeline, buyer, and purchase intent are not on the lead form. District manager is not a recorded Lead Source option |
| 110468, 110471, 110472, 110473, 110475, 110479 | **Sequences** opens **Connect lead to sequence**. Timeline notes exist | Partner selection, score bands, sequence step types and due dates, region security, classification, responsibilities, and forecast owner have no recorded control |

A tester can run the Assign, Disqualify, Reactivate, duplicate-dialog, and New Quote paths. The other CRM cases still need the screen, field, or report the story names before the steps are executable.

## 3. Can test cases be produced without the CRM sitemap?

**User:** Will it be able to produce test cases without the sitemap of CRM?

**Assistant:** Yes. The user stories are enough to produce the test cases. The CRM sitemap is only used when a step names a screen, view, or column. Without it, the steps stay in the story's own words and do not name a control.

## 4. Why only one or two steps?

**User:** Why do the test cases only have 1 or 2 test steps?

**Assistant:** Each test case covers one acceptance-criterion branch, and the rulebook allows a case to pass with a single step. Sign-in and "a lead already exists" sit in PreTest Setup, so they are not steps.

A longer click-path was not added. The stories name the outcome, such as "a score is calculated" or "the partner stays visible," and they do not name the extra screens or buttons those clicks would require. Adding those steps would invent controls. Where Sales Hub does name the action, the case stops at that action: open the lead, then Qualify, Assign, Disqualify, or Save.

## 5. Why was Azure approval the only question?

**User:** Why were there no clarification questions other than the Azure push? Are there gaps in the stories?

**Assistant:** The Azure DevOps approval is the only blocking question. The other story gaps were either recorded as non-blocking or not asked at all, so they never appeared in the blocked message.

This command asks a blocking question only when it would otherwise have to invent a fact: a blank title, no cited application, an acceptance criterion with no observable outcome, or a test case with no User Story id. After the workbook exists and every case has a User Story id, the only blocking row left is `DQ-TC-APPROVAL-001`.

Eight other questions are on the register with `blocking: false`. They do not stop the workbook:

- `DQ-MSDTC-OPT-001` asks whether consultant notes, a transcript, an SDD, an FDD, or an ADO discussion should be attached.
- `DQ-MSDTC-EX-110464`, `110467`, `110468`, `110474`, `110475`, `110477`, and `119416` ask what the business does when that step fails. Those seven stories state no exception path. The rule is to leave that branch unwritten and keep going.

There are more gaps that were not asked. The stories name budget, score bands, partner, region-based access, a forecast owner, and a disqualification report. The Sales Hub sitemap does not record those controls. The steps repeat the story wording instead of naming a screen, so no blocking question was opened. The same is true for "district manager" as a lead source and for "return to nurture," which the observed Reactivate command does not show.

## 6. Why were those gaps not asked?

**User:** Why were the gaps not asked?

**Assistant:** The gaps were not asked because the stories already state the outcome. This command opens a question when the story is silent and the test case would have to invent the missing fact. It does not open one when the story states the result and the step can repeat that sentence without naming a screen.

Budget, score bands, partner, region, forecast owner, and the disqualification report are written in the acceptance criteria. The steps use those words. The Sales Hub sitemap does not name a matching control, so the step leaves the control out. Leaving it out is allowed. Inventing a button or a field is not, and asking for that control is not one of this command's blocking conditions.

The only blocking question after a valid workbook, once every case has a User Story id, is the Azure DevOps approval.

Three places where the sitemap disagrees with the story were also not asked:

- "District manager" is a lead source in the story. It is not a Lead Source option on the observed form.
- "Return to nurture" is the story outcome. The observed Reactivate command set Status back to New.
- The story says qualification criteria are visible on the lead. The observed lead form has no Budget, Purchase Timeframe, Partner, Region, or Score field.

Those are source conflicts. This run did not stop on them. The steps kept the story wording and did not adopt the sitemap's conflicting fact.

## 7. What tester data is missing, and why was it not asked first?

**User:** What data is missing from the user stories to create a test case? For example, AC2 on 110464 says mandatory fields are checked before qualification. Why was the question not raised, before the test case was created, asking which of the mentioned fields are mandatory? Why are questions like that not raised after reading the stories and before creating the test cases?

**Assistant:** The question was not raised because story 110464 already states an outcome for AC2: mandatory fields are checked before qualification. This command stops before writing a test case only when the story is missing something it would otherwise have to invent. A stated outcome is treated as enough, so generation continued and the step repeats that sentence.

It does not stop to ask which of the named details are the mandatory ones. The description lists customer, location, contact, product, deal size, source, installed base, budget, quantity, and timeline. AC1 calls them required inquiry details. AC2 says mandatory fields are checked. Neither sentence says which of those fields block qualification, or what the tester sees when one is empty.

The same pattern kept the other story gaps off the question list.

| Story | Stated in the story | Not stated, so the step cannot tell the tester |
| --- | --- | --- |
| 110464 | Inquiry details can be saved, and mandatory fields are checked before qualification | Which of those details are mandatory, and what appears when one is empty |
| 110465 | A source is chosen from an agreed list and is required before qualification | The complete list, and what blocks qualification when it is empty |
| 110466 | Budget, timeframe, buyer, quantity, and purchase intent are visible, and qualification is blocked when they are missing | The value that counts as present, and what "blocked" looks like |
| 110467, 119416 | The lead is assigned by geography, coverage, company profile, volume, or deal size | The actual assignment rule |
| 110469, 110470 | Approved assignments and agreed fields go to ZINFI, and statuses map back | Which fields, which status pairs, and where success or failure is logged |
| 110471 | A score uses named criteria and the 70 / 40 bands | The weights, and which change causes a recalculation |
| 110472 | A sequence pauses or stops on response, qualification, disqualification, or opt-out | Which event pauses and which event stops |
| 110473 | Access follows role and region | Which role and region can open which leads |
| 110474 | An eligible direct lead can reach an opportunity, a quotation, and an order | What makes the lead eligible, and how the order is started |
| 110475 | The lead is classified and responsibilities are recorded | The classification values and where a responsibility is stored |
| 110477 | A disqualified lead is reactivated and returned to nurture | What "nurture" is on the lead |

Those are the data a tester still needs. They were not asked before the workbook was written because each acceptance criterion already had a sentence the case could copy.

## 8. Those questions should be asked during creation

**User:** Why can't these questions be asked when the test cases are created? The tester needs this data to execute. These questions need to be raised in the clarification protocol so the operator can answer them, the gap is filled, and the tester can use the test cases.

**Assistant:** Those questions can be asked. This command's clarification list does not include them, so the run writes the test case from the sentence already in the acceptance criterion and continues.

For story 110464, AC2 has an observable outcome, so it does not match the one content stop this command defines: an acceptance criterion with no observable outcome. The protocol then allows the step to repeat "mandatory inquiry fields" and leave the unnamed list out.

The blocking list for `/generate-test-cases-from-user-stories` stops for a missing file, a blank title, no cited application, a contradiction, an untestable criterion, missing setup the description requires, a missing User Story id, and the Azure DevOps approval. A missing field list, assignment rule, status map, weight, role-to-region rule, or eligibility rule is not on that list. The user-story command does stop for an undefined business rule. This test-case command does not run that check.

The copied sentence proves the criterion was covered. It does not give the tester the values, the fields, or the message to look for.

To raise these before the workbook is written, the clarification protocol has to treat an unnamed test input as blocking. For 110464 AC2 the question would be: of the inquiry details named in the story, which ones are mandatory, and what does the tester see when one is empty? The same kind of question would be written for each row in the table above. The run would stop, the operator would answer, and the steps would use those answers. Until that condition is added to the command, the generator keeps copying the acceptance criterion and does not ask.

## 9. Change the command

**User:** Make this change to the command.

**Assistant:** A plan was written and left for confirmation. It was not applied in this chat.

The plan uses the existing blocking condition `uncited_term`. No new condition is added. `test_data_silent` stays non-blocking for a value the step can leave blank. `missing_exception_evidence` stays non-blocking when the story never mentions a failure path.

After `extract-stories`, and before any case row or workbook, one blocking `uncited_term` row is opened per missing fact when the story refers to a set or rule the tester must apply and does not define it. An open row withholds the case rows and the workbook. An answer is copied into the step. A waive keeps the story sentence and does not invent the list.

Do not ask when that same story already states the list or the rule. Do not ask for a screen or button the story does not name. Sitemap disagreements are out of this change. The Lead Scoring workbook is not regenerated by the plan.

Files named in the plan:

- `.cursor/commands/generate-test-cases-from-user-stories.md`
- `docs/intake/msd-test-case-rulebook.yaml`
- `.cursor/skills/msd-test-cases-from-user-stories/SKILL.md`
- `.cursor/subagents/msd-test-case-user-story-author.md`
- `.cursor/subagents/msd-test-case-extractor.md`
- `.cursor/agents/test-agent.md`
- `.cursor/agents/orchestrator-agent.md`
- `.cursor/rules/07-testing-and-quality.mdc`
- `.cursor/rules/11-intake-planning-governance.mdc`
- `.cursor/templates/plan-as-input-protocol.md`

## 10. This extract

**User:** Extract the chat as a markdown file.

**Assistant:** This file.
