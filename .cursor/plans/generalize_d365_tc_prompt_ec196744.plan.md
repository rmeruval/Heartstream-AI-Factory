---
name: Generalize D365 TC prompt
overview: "Merge the Finance functional prompt and the SCM strict generator into one registry-driven MSD365 contract: keep the ADO Test Cases sheet, add a consultant companion workbook, generate cited standard coverage, accept the extra input sources, and close create-test-data gaps without per-app command rewrites."
todos:
  - id: registry-prompt
    content: Add d365-application-registry.yaml, merged generalized prompt from Finance + SCM templates, and resolver script with Finance/CRM/SCM/DualWrite profiles, roles, modules, and validation packs
    status: pending
  - id: skill-rulebook
    content: Add d365-functional-test-cases skill and update MSD rulebook for cited standard coverage, STD traceability, extra input sources, and companion workbook contract
    status: pending
  - id: generation-agents
    content: Update generate-test-cases command, test-agent, and case specialists to load the profile, run prompt analysis, read extra sources, and write ADO plus companion outputs
    status: pending
  - id: companion-validator
    content: Write companion workbook generator and extend validators for atomic steps, observable expected results, coverage matrix, and mechanical coverage counts
    status: pending
  - id: create-test-data
    content: Generalize create-test-data application resolution, DualWrite pull, CRM/CS tokens, and profile test-data categories
    status: pending
  - id: rules-parity
    content: Update rules 07/09/11/22/31, config, denylist, and mirror .cursor/.claude; run profile tests, MSD validators, and tool_asset_parity check
    status: pending
isProject: true
---

# Generalize the Finance and SCM test-case prompts across MSD365

## Decisions already taken

- Coverage follows the Finance prompt and the SCM generator: generate applicable positive, negative, validation, boundary, limit, workflow, posting/sync, and failure cases from **cited standard D365 behavior** for the resolved application, even when the story does not spell out the failure sentence.
- Public ADO sheet stays [`docs/intake/msd-test-case-rulebook.yaml`](docs/intake/msd-test-case-rulebook.yaml) `Test Cases` with `TC-{story}-{nnn}`. A second companion workbook carries the Finance prompt columns and `TC[Module][Process]_[Sequence]` ids for consultant review.
- Provenance still holds: a standard outcome is written only when the application profile, sitemap, OOB recipe, Learn citation, story, SDD, FDD, TDD, customization note, process diagram, existing test asset, release note, or other supplied source supports it. An unverified exact message is never quoted. A missing citation is a gap or blocked shell, not a guessed fact.
- The two source prompts are merged, not kept as separate per-app prompts. Finance supplies analysis, navigation, expected-result quality, workflow, module validation, and output sections. SCM supplies the strict engine rules, extra coverage types, extra input sources, and atomic-step contract.

## Source prompts

- Finance: [`sources/workbooks/D365 Finance Functional Test Case Generation Agent Prompt.docx`](sources/workbooks/D365%20Finance%20Functional%20Test%20Case%20Generation%20Agent%20Prompt.docx)
- SCM: [`D365 F&O SCM - Testcasegenerator prompt template - HS 1 (1).txt`](D365%20F&O%20SCM%20-%20Testcasegenerator%20prompt%20template%20-%20HS%201%20(1).txt)

The generalized prompt in `docs/intake/d365-functional-test-prompt.md` keeps the SCM I-C-E-O-T shape, with application-neutral wording:

- **Instruction**: generate test cases only for a valid `/generate-test-cases-from-user-stories` or `/create-test-data` request. Do not assume intent, infer requirements, or expand scope.
- **Context**: QA / solution-architect / functional-consultant roles come from the resolved application profile. Domain facts come from cited sources. Do not assume Health Care, GxP, Commerce, or any other domain unless the story or a supplied source cites it.
- **Example**: reference format only. Do not copy sample cases into output.
- **Output**: every case has id, title, preconditions, numbered atomic steps, and expected result. Collective coverage includes functional flow, boundary, validation errors, limit-based rules, and failure/exception scenarios.
- **Tone**: professional, structured, precise, neutral.

## Why the current commands miss the prompts

[`/generate-test-cases-from-user-stories`](.cursor/commands/generate-test-cases-from-user-stories.md) authors one case per **stated** branch, keeps recipes as navigation only, and uses `To be confirmed` on blocked shells. It has no agent persona, no module analysis, no lifecycle checklist, no workflow/posting/financial validation pack, and no prompt-shaped coverage matrix. It also does not read TDD, customization notes, existing test assets, process diagrams, release notes, or a code repo.

[`/create-test-data`](.cursor/commands/create-test-data.md) maps only `Sales` and `Finance and Operations`, pulls only `CRM` or `FNO`, and does not handle Dual-write, Customer Service Hub, or module-specific master data named in the prompts.

Application rules are copied into commands, agents, and rules 07/09/22. A new D365 app would require another calibration. The fix is one registry plus generic rules.

## Architecture

```mermaid
flowchart TD
  stories[UserStoryWorkbook] --> resolve[ResolveApplicationProfile]
  extra[ExtraCitedSources] --> gen
  resolve --> registry[d365-application-registry]
  registry --> gen[GenerateTestCases]
  gen --> ado[ADO_TestCasesSheet]
  gen --> companion[ConsultantCompanionWorkbook]
  gen --> notes[ExtractionNotes_SectionsAtoF]
  ado --> testdata[CreateTestData]
  registry --> testdata
  testdata --> prereq[prerequisite-test-data.md]
  testdata --> caseData[case_test-data.md]
```

New shared contract:

- [`docs/intake/d365-application-registry.yaml`](docs/intake/d365-application-registry.yaml) — one row per application family. Adding Field Service, Commerce, HR, or Project Operations later is a registry row plus sitemap/recipe skill, not a command rewrite.
- [`docs/intake/d365-functional-test-prompt.md`](docs/intake/d365-functional-test-prompt.md) — merged Finance + SCM prompt, generalized for every MSD365 application.
- Skill [`.cursor/skills/d365-functional-test-cases/SKILL.md`](.cursor/skills/d365-functional-test-cases/SKILL.md) loaded by both commands.

Each registry row holds: application key, client, Area Path Node2, Application/ISV tokens, sitemap skill, recipe skill, design folder, content-repo branch, Playwright flag, generate/review roles, modules, lifecycle stages, validation pack, test-data categories, and standard-behavior citations.

Unflagged selection stays: Area Path Node2, then Application/ISV fallback. `--DualWrite` stays flag-only. SCM stays inside the Finance and Operations client.

## Application profiles

**Finance** (from the Finance prompt, plus Area Paths / FNO.xlsx):

- Modules: General Ledger, Accounts Payable, Accounts Receivable, Cash and Bank Management, Fixed Assets, Budgeting and Budget Control, Tax Management, Credit and Collections, Project Management and Accounting, Financial Period Close, Financial Dimensions, Financial Workflows, Security Roles and Segregation of Duties.
- Validation pack: section 11 checks, extended to Budgeting, Tax, Credit and Collections, and Project accounting. Include a check only when it applies to that story and lifecycle.
- Generate roles: Senior Microsoft Dynamics 365 Finance Functional Consultant; D365 Finance QA Test Architect; D365 F&O Subject Matter Expert.
- Review roles: Senior D365 Finance QA Lead; Senior D365 F&O Solution Architect.

**CRM**:

- Modules: Sales (Lead to Opportunity, Opportunity to Order, Quote to Cash, Order to Cash); Customer Service (Service to Resolution); Customer Insights - Journeys (Lead to Opportunity, Service to Resolution, Record to Report).
- Validation pack: record status, required fields, ownership, related records, qualify/close, case resolution, queue/SLA, knowledge, consent, timeline activity.
- Generate roles (as given): Senior MSD365 CRM test architect; Senior MSD365 CRM QA Lead; Senior MSD 365 CRM functional consultant.
- Review roles: Senior D365 Sales functional consultant; Senior D365 Customer Service functional consultant; Senior D365 CRM Solution Architect.

**SCM** (from the SCM prompt plus Area Paths / SCM recipes):

- Modules: Inventory Management, Warehouse and Transportation, Production Control, Master Planning, Procurement and Sourcing, Product Information Management, Engineering Change, Quality, Asset Management, Sales and marketing, Cost management, Landed cost, Rebates, Demand planning.
- Validation pack: on-hand quantity, reservation, warehouse work status, production order status, BOM/route, quality order, receipt/issue, inventory dimensions, limit-based quantity/date rules.
- Generate roles (as given): D365 Senior Dynamics SCM/Manufacturing Functional consultant; D365 F&O Solution Architect. Also from the SCM prompt: QA Manager / D365 F&O Solution architect with testing as the major domain; D365 F&O Finance Consultant/SCM/Manufacturing.
- Review roles: Senior D365 SCM QA Test Architect; Senior D365 SCM QA Lead; Senior D365 Manufacturing functional consultant.

**Dual-write**:

- Modules: setup and admin, table maps, lifecycle sync, initial sync, pause/resume, error handling, CRM-side record, F&O-side record.
- Validation pack: source record, map run, target record, direction, duplicate, error, pause. Do not invent “the data synced” unless the story or design states that outcome.
- Generate role (as given): Senior Microsoft Dynamics 365 Dual-write Integration QA Analyst.
- Review roles: Senior D365 Dual-write Integration Architect; Senior D365 Dual-write Functional Consultant; Senior D365 Integration Test Architect.

**Future apps**: registry `generic` fallback uses Senior D365 `{application}` Functional Consultant, QA Test Architect, QA Lead, and Solution Architect. Commerce, Field Service, HR, and Project Operations stay unregistered until a row and skills exist. If the application cannot be resolved, stop with `missing_application`. Do not invent modules.

## SCM rules that the current plan and commands do not yet enforce

These come from the SCM template and are not already covered by the Finance prompt or the current commands. Each is generalized for every MSD365 application.

1. **Request gate.** Generate cases only when the public command is a valid test-case or test-data request. Any other slash command stays refused. Do not assume the operator meant test cases.
2. **Unsafe content gate.** Keep intake-safety. If the workbook or a supplied source contains unsafe or prohibited content, stop. Do not generate cases from it.
3. **No inferred requirements and no scope expansion.** A case covers the story, its acceptance criteria, and cited supplements. Do not add a module scenario only because it belongs to the same D365 app.
4. **No hallucination.** Use only available cited data. If evidence is missing, record the gap. Do not fill it from product memory.
5. **Atomic numbered steps.** Each step is one clear action with its own expected result. This matches the current one-action factory contract.
6. **Required case fields.** Every case has Test Case ID, Title, Preconditions, numbered Test Steps, and Expected Result. The ADO sheet and companion workbook both carry these.
7. **Collective coverage types.** Across the story, cover functional flow, boundary conditions, validation errors, limit-based rules, and failure/exception scenarios when those categories apply and a citation exists.
8. **Validation scenarios as their own type.** A validation case is distinct from a happy-path case and from a generic negative. Test Type on the companion workbook includes Positive, Negative, Boundary, Validation, and Failure.
9. **Limit-based rules.** Quantity, amount, date, period, credit, and capacity limits become cases when the story, design, or cited standard behavior names the limit.
10. **Error and failure handling.** Cover the failure path when a citation exists. Do not invent the error text.
11. **Extra input sources.** The command accepts these optional read-only inputs, each intake-scanned before use:
    - User stories with acceptance criteria (already required)
    - Existing test assets (`existing_test_asset_paths`)
    - Technical documents: FDD, TDD, SDD, and Extensions/Customization (`sdd_path`, `fdd_path`, `tdd_path`, `customization_path`)
    - Development code repo path if available (`code_repo_path`) — read-only evidence for a customization the story already names; never a source of a new business rule
    - Business process diagram, swim lane, Visio (`process_diagram_paths`)
    - Microsoft documentation: release notes and Learn links (`release_notes_path`; Learn remains the OOB recipe source)
12. **Supplement precedence.** Story and acceptance criteria first; then answered clarifications; then FDD/TDD/SDD/customization; then process diagrams; then existing test assets; then sitemap; then Learn/OOB/release notes. A lower source never overrides a higher one. A contradiction stays blocking.
13. **Existing test assets are reference, not copy-paste.** Reuse a cited step or expected result only when it matches this story. Do not import unrelated cases.
14. **Customization stays distinct from standard behavior.** If the story or TDD/extension note names a customization, do not replace it with standard D365 behavior.
15. **Tone and no filler in case cells.** Step Action, Step Expected, Title, and Preconditions stay executable text. Extraction notes, audits, and BLOCKED questions stay factory artifacts; they are not copied into case cells.
16. **100% functional coverage of cited requirements.** Every acceptance criterion has a positive case. Applicable validation, boundary, limit, and failure cases are present or explicitly gapped. Coverage is never marked complete while a required scenario is blocked.
17. **Example isolation.** Sample cases in either prompt are format references only. They are never written into a generated workbook.

## Rules kept from the current factory, even though the SCM template is silent

The SCM template says “No extra text. No headings. No explanations.” The factory still writes extraction notes, gap registers, audits, companion sheets, and BLOCKED questions. Those stay. Case cells stay free of filler.

The SCM template also says “Do NOT infer requirements.” Cited standard D365 behavior from the application profile, Learn, sitemap, or a supplied design is allowed because the operator chose that coverage rule. Uncited product memory is still forbidden.

GxP, regulatory, and risk controls are checked only when the story, GxP Impact, or a supplied source cites them. The factory does not assume a Health Care domain.

## What generation will do

Load the merged prompt and the resolved profile, then:

1. Functional analysis: objective, module, process, forms, roles, configuration, lifecycle, workflow, validations, limits, posting/sync, security, integration, customization.
2. One positive case per acceptance criterion. Extra positives when the criterion states distinct conditions.
3. Applicable validation, negative, boundary, limit, and failure cases from cited standard behavior when the story’s transaction makes that category meaningful. Do not add a case only to raise the count.
4. Workflow cases only when the story, design, or cited configuration shows workflow. Do not assume approval posts.
5. Lifecycle steps only when applicable: navigate, open, enter, save, submit, approve, post/sync, verify status, verify impact.
6. Navigation from sitemap then recipe. Unverified path is a gap. No invented menus.
7. Step Action stays one executable action.
8. Step Expected is observable. Executable cases never use `To be confirmed`, `TBD`, or “system should display an error”. Blocked shells keep the factory blocked status and put the gap in Comments / the clarification register.
9. Exact messages only when verified. Otherwise describe the blocking behavior and record the missing message evidence.
10. Extraction notes carry Finance sections A–F plus the SCM coverage types. Coverage summary counts are mechanical from the case JSON.

ADO sheet mapping:

- Module, role, navigation, transaction status, and AC coverage go into Description, PreTest Setup part 3, Step 1, and Step Expected.
- Companion workbook columns: User Story ID, Title, AC ID, consultant Test Case ID, Title, D365 Module, Business Process, Test Type, Priority, Preconditions, Test Data, Step No, Step Action, Step Expected, Navigation Path, User Role, Expected Transaction Status, Requirement Coverage.
- Companion sheets: Cases, AC Traceability, Coverage Summary, Clarification Register.

Standard-behavior citations live on the profile (`source_path`, Learn URL or recipe id, `confidence`). Recipes stay navigation. A new `STD` traceability type records a standard-behavior citation beside `OOB`. New citation types for extra sources: `TDD`, `CUST`, `ASSET`, `DIAG`, `REL`.

## create-test-data gaps to close

- Resolve application from the same registry: Sales / Sales Hub / Customer Service Hub / CRM → CRM sitemap; Finance and Operations / SCM → F&O sitemap; Dual-write workbook → DualWrite pull and both sitemaps by case part.
- Pull/push `DualWrite` the same way generate-test-cases already does.
- Prerequisite categories from the profile: legal entity/company, security role, journal name, main account, vendor, customer, bank, asset, dimensions, currency, period, workflow approver, Dual-write map/table, warehouse, item, BOM. Still do not invent account numbers or optional fields.
- Required fields still come from the sitemap. Uncited required set stays non-blocking `required_field_uncited`.

## Files to change

Registry, prompt, skill, and companion writer (new):

- `docs/intake/d365-application-registry.yaml`
- `docs/intake/d365-functional-test-prompt.md`
- `.cursor/skills/d365-functional-test-cases/SKILL.md` and `.claude` twin
- `scripts/resolve_d365_application_profile.py`
- `scripts/write_functional_tc_companion.py`
- `scripts/test_d365_application_profile.py`

Runtime contract:

- [`docs/intake/msd-test-case-rulebook.yaml`](docs/intake/msd-test-case-rulebook.yaml): load registry; allow cited standard validation/negative/boundary/limit/failure cases; extra citation types; companion output path; keep ADO columns.
- [`scripts/validate-msd-test-case-xlsx.py`](scripts/validate-msd-test-case-xlsx.py) and layout helpers: fail generic expected results on executable cases; require module/role/navigation evidence in the mapped cells; validate companion workbook; fail a case missing id, title, preconditions, atomic steps, or expected result.
- [`scripts/cursor_tc_requirement_layer.py`](scripts/cursor_tc_requirement_layer.py): accept `STD`, `TDD`, `CUST`, `ASSET`, `DIAG`, and `REL` citations; intake-scan the new optional paths.
- [`scripts/resolve_design_documents.py`](scripts/resolve_design_documents.py) and [`.cursor/skills/design-documents/SKILL.md`](.cursor/skills/design-documents/SKILL.md): add optional TDD and customization folders or operator overrides without inventing a missing file.
- [`.cursor/skills/intake-safety/SKILL.md`](.cursor/skills/intake-safety/SKILL.md) and rule 31: scan the new optional sources.

Commands, agents, rules (both `.cursor` and `.claude`):

- [`.cursor/commands/generate-test-cases-from-user-stories.md`](.cursor/commands/generate-test-cases-from-user-stories.md)
- [`.cursor/commands/create-test-data.md`](.cursor/commands/create-test-data.md)
- [`.cursor/agents/test-agent.md`](.cursor/agents/test-agent.md)
- specialists: `msd-test-case-user-story-author`, `msd-test-case-extractor`, `msd-test-case-precondition-aligner`, `msd-test-case-compliance-validator`, `requirement-gap-analyzer`, `test-data-case-reader`, `test-data-classifier`
- skills: `msd-test-cases-from-user-stories`, `create-test-data`, `design-documents`, `intake-safety`
- rules `07`, `09`, `11`, `22`, `31`
- [`.cursor/config.yaml`](.cursor/config.yaml) pipeline keys and optional input paths
- [`.cursor/templates/generic-step-denylist.md`](.cursor/templates/generic-step-denylist.md): add the Finance prompt’s prohibited generic actions/results

Keep Playwright execution on the ADO sheet. Do not add prompt columns there.

## Validation checklist (Finance section 16 plus SCM coverage types)

Every run checks: story alignment, AC coverage, correct application/module, cited navigation, atomic steps, required case fields, observable expected results, no unverified quoted messages, applicable workflow, applicable validation/negative/boundary/limit/failure cases, applicable impact validation (financial, inventory, CRM status, or Dual-write target), customization distinguished from standard behavior, extra-source traceability, and unresolved gaps listed outside Step Expected.

Application-specific checks come from the profile pack, not from command text.

## Out of scope

- New OOB recipe batches or sitemap tours.
- Changing ADO Test Case IDs or Playwright step source.
- Inventing environment master data, workflow configuration, or exact error text.
- Treating a code repo as a source of new business rules.
- Registering Field Service / Commerce / HR until those rows and skills exist; the registry shape will already accept them.
- Copying either prompt’s sample cases into generated output.
