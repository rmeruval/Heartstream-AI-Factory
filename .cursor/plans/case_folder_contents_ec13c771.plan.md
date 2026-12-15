---
name: Case folder contents
overview: Each test-case folder gains a details file and an evidence folder of step snapshots. Generate writes an approach for test data on the Excel sheet and does not write test-data.md. Create-test-data still writes the concrete test data.
todos:
  - id: details-file
    content: Write test-case-details.md from pack_cases using only fields already on the case
    status: pending
  - id: evidence-folder
    content: Keep step screenshots in evidence/ and embed those files in evidence.docx
    status: pending
  - id: contracts
    content: Update command, skill, and rule text in .cursor and .claude for the case folder contents
    status: pending
  - id: approach
    content: Generate writes a test-data approach on the Excel sheet and does not write test-data.md
    status: pending
  - id: tests
    content: Cover the details file, the kept screenshots, the Excel approach, and test-data leaving the other files in place
    status: pending
isProject: true
---

# Case folder contents

Each case stays at `Sprints/Sprint_1/<feature>/<user-story-id>/<Test Case ID>/`. After the three commands have run for a case that was executed, that folder holds:

- `test-case-details.md` — the case as it appears on the Test Cases sheet
- `manual-checks.md` — unchanged
- `test-data.md` — that case's test data
- `execution-result.md` — that case's execution result
- `evidence.docx` — one document, every executed step, screenshot under that step
- `evidence/` — the same screenshots, one image per step

Evidence and the execution result are written only after `/execute-test-steps-playwright` runs that case. A case that was not run, and a blocked shell, do not get an empty Word file, a Pass/Fail line, or an `evidence/` folder.

```mermaid
flowchart TD
  gen["generate-test-cases"] --> sheet["Excel Test Data approach"]
  gen --> details[test-case-details.md]
  gen --> checks[manual-checks.md]
  dataCmd["create-test-data"] --> data[test-data.md]
  execCmd["execute-test-steps"] --> result[execution-result.md]
  execCmd --> docx[evidence.docx]
  execCmd --> shots["evidence/01.png ..."]
```

## Test data approach

`/generate-test-cases-from-user-stories` does not create test data and does not write `test-data.md`. `pack_cases` stops writing that file.

The PreTest Setup cell on the Test Cases sheet is that approach. It is three numbered parts, in this order. The tester reads them and prepares the data. The text is not copied into `test-data.md`. Do not open `DQ-TC-DATA-001` to approve a `Field = value (tester data, not a story fact)` block. Story-stated outcomes stay in Step Expected.

1. Pretest Setup: one sentence on the user or access that must already be available.
2. Test Data: the record to prepare, then the fields. A named synthetic record can carry its condition in parentheses. Fields the tester must supply are listed, not given a dummy value. A confirmed length stays with the field.
3. Security Role: the role named by the case. When the exact Dynamics 365 security role is not confirmed, say Not Confirmed and cite that case's query id.

These samples are the writing style. Each case uses its own records, fields, lengths, and query id.

Example 1:

```
1) Pretest Setup: Sales test user account is available and can sign in to Dynamics 365 Sales.
2) Test Data: Test Account: "QA Test Account – Active" (synthetic, Status = Active). Unique First Name/Last Name; Email or Phone; Country/Region.
3) Security Role: Sales (exact Dynamics 365 security role name Not Confirmed — see Query Log Q-83027-01).
```

Example 2:

```
1) Pretest Setup: Sales test user account is available and can sign in.
2) Test Data: Unique B2C contact details (First Name, Last Name, Email or Phone, Country/Region); Account field left blank.
3) Security Role: Sales / Inside Sales (exact role name Not Confirmed — Q-83027-01).
```

Example 3:

```
1) Pretest Setup: Standard access to the Contact form is available; no additional configuration required.
2) Test Data: First Name / Last Name: 50-character values (confirmed max length). Email: valid-format value at 100 characters (confirmed max length). Mobile Phone / Business Phone: values at 50 characters (confirmed max length).
3) Security Role: Sales (Not Confirmed — Q-83027-01).
```

`/create-test-data` remains the command that writes the concrete `test-data.md` and the shared `prerequisite-test-data.md`.

## Who writes what

`/generate-test-cases-from-user-stories` — [scripts/sprint_output.py](scripts/sprint_output.py) `pack_cases` writes `test-case-details.md` and `manual-checks.md`. The details file copies the sheet, including the approach in PreTest Setup. A blank field stays `Not stated in the source.` It does not write `test-data.md`. `manual-checks.md` is otherwise unchanged. The workbook writer in [scripts/msd_test_case_xlsx_layout.py](scripts/msd_test_case_xlsx_layout.py) writes the approach into PreTest Setup instead of a concrete Test Data block. The `test_data` contract in [docs/intake/msd-test-case-rulebook.yaml](docs/intake/msd-test-case-rulebook.yaml) matches that.

`/create-test-data` — [scripts/write_test_data_md.py](scripts/write_test_data_md.py) still replaces only `test-data.md` and the feature `prerequisite-test-data.md`. It does not remove `test-case-details.md` or `manual-checks.md`.

`/execute-test-steps-playwright` — `write_execution_results` still writes `execution-result.md` in that case folder. `write_evidence` still builds one `evidence.docx` with the step sentence and then that step's screenshot. It stops copying the picture into the document and then deleting the file. Each screenshot is moved to `evidence/<step>.png` inside the case folder, and that file is what the document embeds. A missing step image still refuses the document.

## Contracts

Update both `.cursor` and `.claude` copies of the three command files, the Playwright steps skill, and rule 07. The case folder lists `test-case-details.md`, `manual-checks.md`, `test-data.md`, `execution-result.md`, `evidence.docx`, and `evidence/`. Generate's pack step writes the details file and the manual checks, and it does not write `test-data.md`. The sheet's Test Data part is the approach. The loose PNG is kept in `evidence/`.

## Tests

- `pack_cases` writes `test-case-details.md` with the case title, id, step text, and the approach, still writes `manual-checks.md`, and does not write `test-data.md`.
- The sheet's PreTest Setup cell is the three numbered parts. A field the tester must supply is listed, not written as `Field = value (tester data, not a story fact)`. A named synthetic record and a confirmed length stay in part 2 when that case states them.
- `write_evidence` leaves `evidence/01.png` in place, embeds it, and removes only the temporary source image outside that folder.
- `write_test_data_md.py` still writes `test-data.md` under the story id and does not delete a `test-case-details.md` already in that folder.
