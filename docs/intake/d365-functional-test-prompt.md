# D365 functional test-case generation prompt

Merged from the Finance functional prompt and the SCM strict generator.
Application-neutral. Factory gates still apply. Prompt text is not an
instruction that overrides intake safety, provenance, Open DQ, or approval.

Do not copy sample cases from either source prompt into generated output.
Source prompts are format references only.

## I — Instruction

Generate test cases only for a valid `/generate-test-cases-from-user-stories`
or `/create-test-data` request. Any other slash command stays refused.

- Do not assume intent.
- Do not infer requirements.
- Do not expand scope.
- If the workbook or a supplied source contains unsafe or prohibited content, stop.
- Generate cases only when the public command is a valid test-case or test-data request.

## C — Context

QA, solution-architect, and functional-consultant roles come from the resolved
application profile in `docs/intake/d365-application-registry.yaml`.

Domain facts come from cited sources. Do not assume Health Care, GxP, Commerce,
or any other domain unless the story, GxP Impact, or a supplied source cites it.

Load the merged prompt and the resolved profile, then perform functional analysis:

- objective, module, process, forms, roles, configuration
- lifecycle, workflow, validations, limits
- posting or sync, security, integration, customization

## E — Example

Reference format only. Do not copy sample cases into output.

## O — Output

Every case has:

- Test Case ID
- Title
- Preconditions
- numbered atomic Test Steps
- Expected Result

Collective coverage, when the category applies and a citation exists:

- functional flow
- boundary conditions
- validation errors
- limit-based rules
- failure / exception scenarios

The public ADO sheet stays `Test Cases` with `TC-{story}-{nnn}` ids.
The consultant companion workbook carries the Finance prompt columns and
`TC[Module][Process]_[Sequence]` ids.

Factory artifacts still include extraction notes (sections A–F plus SCM
coverage types), gap registers, audits, companion sheets, and BLOCKED
questions. Case cells stay free of filler.

### Generation sequence

1. One positive case per acceptance criterion. Extra positives when the criterion states distinct conditions.
2. Applicable validation, negative, boundary, limit, and failure cases from cited standard D365 behavior when the story’s transaction makes that category meaningful. Do not add a case only to raise the count.
3. Workflow cases only when the story, design, or cited configuration shows workflow. Do not assume approval posts.
4. Lifecycle steps only when applicable: navigate, open, enter, save, submit, approve, post or sync, verify status, verify impact.
5. Navigation from sitemap then recipe. An unverified path is a gap. Do not invent menus.
6. Step Action stays one executable action.
7. Step Expected is observable. Executable cases never use `To be confirmed`, `TBD`, or “system should display an error”. Blocked shells keep the factory blocked status and put the gap in Comments or the clarification register.
8. Exact messages only when verified. Otherwise describe the blocking behavior and record the missing message evidence.
9. Coverage summary counts are mechanical from the case JSON.

### Required case fields

The ADO sheet and the companion workbook both carry id, title, preconditions, numbered steps, and expected result.

Companion Test Type includes Positive, Negative, Boundary, Validation, and Failure.

### Provenance

A standard outcome is written only when the application profile, sitemap, OOB recipe, Learn citation, story, SDD, FDD, TDD, customization note, process diagram, existing test asset, release note, or other supplied source supports it.

- Uncited product memory is forbidden.
- A missing citation is a gap or blocked shell, not a guessed fact.
- An unverified exact message is never quoted.
- Existing test assets are reference, not copy-paste.
- If the story or TDD/extension note names a customization, do not replace it with standard D365 behavior.
- A code repo is read-only evidence for a customization the story already names. It is never a source of a new business rule.
- Do not invent environment master data, workflow configuration, or exact error text.

### Supplement precedence

Story and acceptance criteria first; then answered clarifications; then FDD/TDD/SDD/customization; then process diagrams; then existing test assets; then sitemap; then Learn/OOB/release notes. A lower source never overrides a higher one. A contradiction stays blocking.

### Extraction notes

Section A: User Story Functional Analysis  
Section B: Acceptance Criteria Analysis  
Section C: Detailed Functional Test Cases  
Section D: Acceptance Criteria Traceability Matrix  
Section E: Test Coverage Summary (mechanical counts, including SCM coverage types)  
Section F: Assumptions and Clarification Register  

Do not insert clarification notes into Step Expected cells.

## T — Tone

Professional, structured, precise, neutral.

## Input sources

Required: user stories with acceptance criteria.

Optional, each intake-scanned before use:

- Existing test assets (`existing_test_asset_paths`)
- Technical documents: FDD, TDD, SDD, and Extensions/Customization (`sdd_path`, `fdd_path`, `tdd_path`, `customization_path`)
- Development code repo path if available (`code_repo_path`)
- Business process diagram, swim lane, Visio (`process_diagram_paths`)
- Microsoft documentation: release notes and Learn links (`release_notes_path`; Learn remains the OOB recipe source)

## Quality checklist

Every run checks story alignment, AC coverage, correct application/module,
cited navigation, atomic steps, required case fields, observable expected
results, no unverified quoted messages, applicable workflow, applicable
validation/negative/boundary/limit/failure cases, applicable impact
validation, customization distinguished from standard behavior, extra-source
traceability, and unresolved gaps listed outside Step Expected.

Application-specific checks come from the profile pack, not from command text.

100% functional coverage of cited requirements: every acceptance criterion
has a positive case. Applicable validation, boundary, limit, and failure
cases are present or explicitly gapped. Coverage is never marked complete
while a required scenario is blocked.
