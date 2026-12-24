# Partner intake questionnaire build rules

Source: `inputs/design/CRM/QUESTIONNAIRE/Partner_Intake_Questionnaire_Build_Rules_v1.0.xlsx`
Status: DRAFT
SHA-256: `55e5a7ec8dff3e4ef1cee0b197d48b6f6dff4038eaeea04d7fa0b1f94024f1ee`

Build reference for the partner intake questionnaire hosted in the B2B portal: every question, its options, when it is shown, when it is required, field validations and the resulting D365 field.

Partner-facing questionnaire only: display (show/hide), mandatory and validation rules. Responds to the request in ADO 122834 for the case intake form validations, mandatory and show/hide business rules.

Case type and sub-type on the case record (116524) · Changes to answers in D365 after submission (recorded in the audit history with user and date/time; no reason required) · Initial queue assignment (120522) · Veeva transfer and updates (69191, 116535) · Case closure and reopening (116555, 122856) · Replacement orders (120219).

## Questions

- Q01 Case type — required R; shown when Always; D365 Case Type
- Q02 Case sub-type — required R; shown when Q01 answered. Options depend on Q01 (Picklists tab); D365 Case Sub Type
- Q03 Your reference (service case / ticket no.) — required C; shown when Q01 ≠ Compliment / Positive Experience; D365 Partner Reference
- Q04 Product — required C; shown when Q01 ≠ Compliment / Positive Experience; D365 Product
- Q05 Device serial number(s) — required C; shown when Q01 = Incident, or Potential Complaint = Yes; D365 Serial Number(s)
- Q06 Lot / batch number(s) — required C; shown when Q01 = Incident, or Potential Complaint = Yes; D365 Lot / Batch Number(s)
- Q07 End customer / facility name — required R; shown when Q01 = Incident, or Potential Complaint = Yes; D365 End Customer
- Q08 Country where the event occurred — required R; shown when Q01 = Incident, or Potential Complaint = Yes; D365 Event Country
- Q09 Date you first became aware — required R; shown when Q01 = Incident, or Potential Complaint = Yes; D365 Partner Awareness Date
- Q10 Brief summary — required R; shown when Q01 answered; D365 Case Title
- Q11 Description — required R; shown when Q01 answered; D365 Description
- Q12 Did any product show a problem or defect? — required R; shown when Q01 ≠ Compliment / Positive Experience; D365 Product Problem Observed
- Q13 Did anyone report a product problem? — required R; shown when Q01 ≠ Compliment / Positive Experience; D365 Product Problem Reported
- Q14 Was it in use on, or prepared for, a patient? — required R; shown when Q01 ≠ Compliment / Positive Experience; D365 Patient Use
- Q15 Was anyone harmed or treatment delayed? — required R; shown when Q01 ≠ Compliment / Positive Experience; D365 Harm or Treatment Delay
- Q16 Do you need technical help from Heartstream? — required R; shown when Q01 = Incident AND Q02 ≠ Technical support request (PSE / Tier 3); D365 Technical Help Requested
- Q17 How urgent is the technical help? — required R; shown when Technical help needed: Q01 = Incident AND (Q02 = Technical support request (PSE / Tier 3) OR Q16 = Yes); D365 Technical Help Urgency
- Q18 Troubleshooting already performed — required C; shown when Q01 = Incident; D365 Additional Details (labelled line)
- Q19 Software / firmware version — required O; shown when Q01 = Incident; D365 Software / Firmware Version
- Q20 Do you need parts for this event? — required R; shown when Q01 = Incident; D365 Parts Requested
- Q21 Part numbers (12NC) and quantities — required R; shown when Parts needed: (Q01 = Incident AND Q20 = Yes) OR (Q01 = Part Supply Only AND Q02 = Customer replacement accessory / consumable); D365 Part Numbers and Quantities
- Q22 Ship-to address — required R; shown when Parts needed: (Q01 = Incident AND Q20 = Yes) OR (Q01 = Part Supply Only AND Q02 = Customer replacement accessory / consumable); D365 Ship-To Address
- Q23 Your PO number — required O; shown when Parts needed: (Q01 = Incident AND Q20 = Yes) OR (Q01 = Part Supply Only AND Q02 = Customer replacement accessory / consumable); D365 Partner PO Number
- Q24 Shipping urgency — required R; shown when Parts needed: (Q01 = Incident AND Q20 = Yes) OR (Q01 = Part Supply Only AND Q02 = Customer replacement accessory / consumable); D365 Shipping Urgency
- Q25 Order reference (SO, delivery or PO) — required R; shown when (Q01 = Incident AND Q02 = Part or equipment defective on arrival) OR (Q01 = Part Supply Only AND Q02 = Order or delivery problem or Return unused parts); D365 Order Reference
- Q26 What is the problem with the delivery? — required R; shown when Q01 = Part Supply Only AND Q02 = Order or delivery problem; D365 Delivery Problem
- Q27 Unused parts to return — required R; shown when Q01 = Part Supply Only AND Q02 = Return unused parts; D365 Unused Parts to Return
- Q28 What benefit would this provide? — required R; shown when Q01 = Feature Request; D365 Feature Benefit
- Q29 May we share this compliment? — required O; shown when Q01 = Compliment / Positive Experience; D365 Compliment Sharing Consent
- Q30 Date the problem occurred — required R; shown when Potential Complaint = Yes; D365 Event Date
- Q31 Who first raised or found this issue? — required R; shown when Potential Complaint = Yes; D365 Issue First Raised By
- Q32a Complainant first name — required R; shown when Potential Complaint = Yes AND Q31 = Customer / user reported it to us OR Another party; D365 Complainant First Name
- Q32b Complainant last name — required R; shown when Potential Complaint = Yes AND Q31 = Customer / user reported it to us OR Another party; D365 Complainant Last Name
- Q32c Complainant role — required R; shown when Potential Complaint = Yes AND Q31 = Customer / user reported it to us OR Another party; D365 Complainant Role
- Q33a Complainant email — required R; shown when Potential Complaint = Yes AND Q31 = Customer / user reported it to us OR Another party; D365 Complainant Email
- Q33b Complainant phone — required R; shown when Potential Complaint = Yes AND Q31 = Customer / user reported it to us OR Another party; D365 Complainant Phone
- Q34 May Heartstream contact them directly? — required R; shown when Potential Complaint = Yes AND Q31 = Customer / user reported it to us OR Another party; D365 Complainant Direct Contact Permitted
- Q35 Type of problem observed or alleged — required R; shown when Potential Complaint = Yes; D365 Additional Details (labelled line)
- Q36 Error code, message or symptom — required O; shown when Potential Complaint = Yes; D365 Additional Details (labelled line)
- Q37 Were you able to confirm the problem? — required R; shown when Potential Complaint = Yes; D365 Problem Confirmed
- Q38 Current device status — required R; shown when Potential Complaint = Yes; D365 Device Status
- Q39 Is the suspect item kept for return? — required R; shown when Potential Complaint = Yes; D365 Suspect Item Retained
- Q40 Customer requested a written response? — required R; shown when Potential Complaint = Yes; D365 Written Response Requested
- Q41 Reported to a regulator? — required R; shown when Potential Complaint = Yes; D365 Additional Details (labelled line)
- Q42 Other references (customer, authority, HS) — required O; shown when Potential Complaint = Yes; D365 Other References
- Q43 Reason for reporting after 24 hours — required R; shown when Potential Complaint = Yes AND Q09 is 2 or more calendar days before the submission date; D365 Additional Details (labelled line)
- Q44 How was the device being used? — required R; shown when Potential Complaint = Yes AND Q14 = Yes or Unknown; D365 Additional Details (labelled line)
- Q45 Was a shock advised or delivered? — required R; shown when Potential Complaint = Yes AND Q14 = Yes or Unknown; D365 Additional Details (labelled line)
- Q46 Patient outcome (as known) — required R; shown when Potential Complaint = Yes AND Q14 = Yes or Unknown; D365 Patient Outcome
- Q47a Patient age band — required O; shown when Potential Complaint = Yes AND Q14 = Yes or Unknown; D365 Patient Age Band
- Q47b Patient sex — required O; shown when Potential Complaint = Yes AND Q14 = Yes or Unknown; D365 Patient Sex
- Q48 What was reported to have happened? — required R; shown when Potential Complaint = Yes AND Q15 = Yes or Unknown; D365 Reported Harm Type
- Q49 Who was affected? — required R; shown when Potential Complaint = Yes AND Q15 = Yes or Unknown; D365 Affected Person(s)
- Q50 Harm details — required R; shown when Potential Complaint = Yes AND Q15 = Yes or Unknown; D365 Additional Details (labelled line)
- Q51 Service report — required C; shown when Potential Complaint = Yes AND Q01 = Incident; D365 Service Report
- Q52 Service report status — required R; shown when Potential Complaint = Yes AND Q01 = Incident; D365 Service Report Status
- Q53 Other attachments — required O; shown when Q01 answered; D365 Other Attachments

## Rules

- Rule 1 (Section display): Show Section 1 (Case and device).
- Rule 2 (Section display): Show Section 2, Potential Complaint Screen.
- Rule 3 (Section display): Show Section 3, Request details. Each question follows its own 'Shown when' condition.
- Rule 4 (Section display): Show Section 4, Complaint details. Show a notice at the top of the section that Complaint Handling will review the submission and that any requested parts or technical help continue in parallel.
- Rule 5 (Section display): Show Section 5, Attachments.
- Rule 6 (Potential Complaint flag): Set Potential Complaint = Yes on the form; otherwise No. Compliment / Positive Experience is never a Potential Complaint (screen not asked). The flag is recalculated whenever a driving answer changes before submission.
- Rule 7 (Dependent picklist): Q02 shows only the sub-types for the selected case type (Picklists tab). If Q01 changes and the current Q02 value is not valid for the new case type, clear Q02.
- Rule 8 (Display): Show device and event fields Q05–Q09. Q04 becomes required.
- Rule 9 (Mandatory): At least one of Q05 (serial) or Q06 (lot) is required. "Unknown" is an accepted value.
- Rule 10 (Mandatory): Q03 is required; otherwise optional.
- Rule 11 (Display + mandatory): Show Q17 (required). Q18 becomes required.
- Rule 12 (Display): Show Q21–Q24.
- Rule 13 (Display): Show complainant questions.
- Rule 14 (Display): Show patient questions. Q53 help text asks for device/event logs.
- Rule 15 (Display): Show harm questions.
- Rule 16 (Display + derived field): Show Q43 (required). Set Reported Late = Yes; otherwise No. Today or yesterday counts as on time.
- Rule 17 (Evidence): Show Q51 and Q52. Q51 is required unless Q52 = Not yet available. 'Not yet available' never blocks submission; the partner can add the service report later on the same submission.
- Rule 18 (Dynamic help text): Build the help text from the answers: patient use (rule 14) → device / event logs (required unless unavailable — explain in description); Q35 includes physical damage, consumable, accessory, label or wrong/missing component, or a delivery defect (rule 6f) → photos of the item, serial / lot label and any damage; Q01 = Part Supply Only AND Q02 = Order or delivery problem → packing list / proof of delivery. If none apply: "Optional: photos, logs, correspondence or other evidence."
- Rule 19 (Help text display): Help text is always visible under the field, not a tooltip or hover.
- Rule 20 (Hidden questions): Clear its answer. Hidden answers are not submitted and their D365 fields stay blank.
- Rule 21 (Submission validation): Block submission until every shown required question is answered (Multi = at least one option selected). List the missing questions to the partner.
- Rule 22 (Length validation): Maximum 150 characters.
- Rule 23 (Configuration): 50 characters or fewer. Longer guidance goes in help text under the field.
- Rule 24 (Auto-fill): Partner organization, partner ID and reporter are filled from the authenticated partner portal account. They are not questions and cannot be edited on the form.
- Rule 25 (D365 storage): Each answer is stored in its own D365 field (Questions tab), except Q18, Q35, Q36, Q41, Q43, Q44, Q45 and Q50, which are stored as labelled lines in one Additional Details field. The questions themselves stay on the form.
- Rule 26 (Date validation): Cannot be a future date.
- Rule 27 (Phone validation): Valid phone number in local or international format.

## Open items

- Q12–Q15: Can the partner portal show help text permanently under the field?
- Q51, Q52: Can the partner add the service report to the same submission after it is submitted?
- Submission reference: Does the portal need its own submission ID, or is the D365 Case ID enough?
- Q32c: Confirm the full Veeva Complaint Contact Occupation list.
- Q47a, Q47b: Retrieve the Veeva Age Category and Patient's Sex values.

## Conflicts

- QC-001 [RESOLVED_DICTIONARY] Brief summary length: Questionnaire Q10 validation is 'Maximum 150 characters'. Dictionary Case row Brief summary description says 'Maximum 200 characters' and Additional Data says 'Max length: 150'.
  Governing fact: Dictionary Case row Brief summary: Display Brief Summary, logical name title, Description 'Maximum 200 characters.' Additional Data 'Max length: 150' is not used.
  Note: The operator chose the data dictionary Description and not Additional Data.
- QC-002 [RESOLVED_DICTIONARY] Device serial number control: Questionnaire Q05 is Long text, one serial number per line. Dictionary Case row Device Serial Number is a Lookup to Install Base.
  Governing fact: Dictionary Case row Device Serial Number: Display Serial Number, logical name hscrm_installbaseid, Lookup, Targets Install Base. Select the installed base record (device serial number) of the affected device.
- QC-003 [RESOLVED_DICTIONARY] Partner reference mandatory: Questionnaire Q03 is conditionally required when Q01 = Incident / Corrective Maintenance. Dictionary Case row Your reference says Non Mandatory in Dynamics CRM but editable.
  Governing fact: Dictionary Case row Your reference (service case / ticket no.): Display Partner Reference Number, logical name hscrm_partnerreferencenumber, Mandatory No. Non Mandatory in Dynamics CRM but editable.
- QC-004 [RESOLVED_DICTIONARY] Patient age band and sex lists: Questionnaire Q47a and Q47b say the Veeva Age Category and Patient's Sex values are to be confirmed. Dictionary Case rows Patient age band and Patient sex list Child(Under 18), Adult, Older Adult (65+), Unknown and Male, Female, Unknown.
  Governing fact: Dictionary Case row Patient age band: logical name hscrm_patientageband, options Child(Under 18); Adult; Older Adult (65+); Unknown. Dictionary Case row Patient sex: logical name hscrm_patientsex, options Male; Female; Unknown.
- QC-005 [RESOLVED_DICTIONARY] Additional Details storage: Questionnaire rule 25 stores Q18, Q35, Q36, Q41, Q43, Q44, Q45 and Q50 as labelled lines in one Additional Details field. The dictionary Case sheet gives dedicated fields for those questions: Q18 dictionary logical name hscrm_troubleshootingperformed; Q35 dictionary logical name hscrm_observedproblemtype; Q36 dictionary logical name hscrm_errorcodesymptom; Q41 dictionary logical name hscrm_reportedtoregulator; Q43 dictionary logical name hscrm_latereportingreason; Q44 dictionary logical name hscrm_deviceusemode; Q45 dictionary logical name hscrm_shockadvisedordelivered; Q50 dictionary logical name hscrm_harmdetails.
  Governing fact: Dictionary Case sheet stores the questions as dedicated fields: Q18 hscrm_troubleshootingperformed; Q35 hscrm_observedproblemtype; Q36 hscrm_errorcodesymptom; Q41 hscrm_reportedtoregulator; Q43 hscrm_latereportingreason; Q44 hscrm_deviceusemode; Q45 hscrm_shockadvisedordelivered; Q50 hscrm_harmdetails.
