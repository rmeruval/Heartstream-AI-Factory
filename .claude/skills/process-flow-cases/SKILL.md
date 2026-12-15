# Process flow cases

Use this skill to cite a HeartStream process-flow image and, later, to combine that feature's functional test cases into process test cases. Do not use it to author `/generate-test-cases-from-user-stories`. That command still plans one user story at a time and does not walk a canonical flow.

## Source

Read only these folders:

- `UpdatedProcesFlowDiagrams/Sales/Process Flow Images_Sales`
- `UpdatedProcesFlowDiagrams/Customer Service/Process Flow Images_CS`
- `UpdatedProcesFlowDiagrams/Customer Insights/Process Flow Images_CI`

Do not read a Draw.io folder. Skip a file whose name says Do Not Use, including the misspelling Do No Use. For Campaign Strategy, Objectives, Budget and Readiness, cite the V5 image. The V3 image is the same feature and is not a cited flow. The image or PDF file is the citation. Cited lanes and activities are in `artifacts/canonical/process-flows/`. A step, branch, or outcome that is not on that image and not on a functional case for that feature is not written.

## When a process folder is written

A process case is created when every user story of that feature has functional test cases, even if those cases have not been executed. The folder is `Business_Sub_Process/<feature>/`. It does not include a sprint level. Functional cases stay in `Sprints/Sprint_<n>`.

- A feature whose stories all have functional cases is written at `Business_Sub_Process/<feature>/`.
- A feature whose stories are still split across functional sprints is skipped.

`67 - Lead Scoring & Qualification` functional cases are in `Sprints/Sprint_1/67 - Lead Scoring & Qualification` and `Sprints/Sprint_2/67 - Lead Scoring & Qualification`. The sprint plan names Sprint 2 as the sprint where that feature is complete. Its process cases are in `Business_Sub_Process/67 - Lead Scoring & Qualification`.

After that feature folder is written, run `python scripts/publish_sprint_content.py --command process-flow-cases`. A non-zero exit is non-blocking. Keep the process folder. Record `content_repo_push_failed` with `blocking: false`.

## Process case folder

There is no user-story folder. The feature folder holds the shared prerequisite once. Each process case folder holds the same files as a functional case.

- `Business_Sub_Process/<feature>/prerequisite-test-data.md`
- `Business_Sub_Process/<feature>/<Process Case ID>/test-case-details.md`
- `manual-checks.md`
- `test-data.md`
- `execution-result.md`, `evidence.docx`, and `evidence/` only after that process case is executed

The case id is `PTC-<feature-key>-<nnn>`. It is not a user-story id.

One feature can produce Core, Edge, and Conditional process cases, and only where the image or the functional cases already state that branch. A decision diamond on the image is a Conditional case. An exception, boundary, or Gap path shown on the image is an Edge case. The main path is Core. Do not add a branch the image and the functional cases do not state.
