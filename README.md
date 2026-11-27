# HEARTSTREAM-1

Workshop intake factory: transcript → user stories Excel → one test case workbook per user story. Stories must cite a source; agents do not invent business behavior.

Workshop sources live under `sources/`:

| Folder | Contents |
|--------|----------|
| `sources/transcripts/` | Word transcripts (`.docx`) |
| `sources/mom/` | Minutes (`.pdf`) |
| `sources/preread/` | Pre-read decks (`.pptx`) |
| `sources/workbooks/` | Source CSV and Excel |

Generated user stories stay in `artifacts/intake/user_stories/`. Test cases stay in `artifacts/intake/test_cases/`. Execution results stay in `artifacts/intake/execution_results/`.

```
/generate-user-stories-from-transcript
        → Excel (Workshop → SOW Feature → User Stories) + INVEST CSV
/generate-test-cases-from-user-stories
        → one test-case workbook per user story
```

Every slash command is routed by **orchestrator-agent** to a named primary. The primary loads a **skill** and a **rulebook**, spawns **subagents**, and writes files through Python scripts. Untrusted files are scanned first (`intake-safety-scan.py`). Existing outputs are not overwritten unless you choose **new** or **overwrite**.

---

## Intake files (`docs/intake/`)

These are the runtime contracts. Agents load them every run. They do not contain story text from a prior workshop.

**`user-story-csv-rulebook.yaml`**  
Layout contract for the user-story working CSV and public Excel: column order, Title 1/2/3 by work item type, `As a … I need to … so that …`, AC bullets, and Workshop → SOW Feature → User Story row order. Used by `/generate-user-stories-from-transcript` and by `/expand-test-coverage` for test-case CSV columns.

**`workshop-prerequisite-scope-rulebook.yaml`**  
Scope contract: a User Story is emitted only when the transcript, the MoM, and the prerequisite knowledge base all support it. Out-of-scope topics are excluded and logged; MoM vs transcript conflicts become Open DQ, not silent choices.

**`msd365-business-entity-scope-rulebook.yaml`**  
Closed-world Dynamics 365 rule: every User Story maps to exactly one catalog triple (domain, application, business entity). Built once from `sources/workbooks/Area Paths.xlsx`; agents must not reread that workbook at runtime.

**`msd365-business-entity-catalog.json`**  
The allow-list produced from `sources/workbooks/Area Paths.xlsx` sheet Details (columns 2–4). Runtime lookup for `msd365_domain` / `msd365_application` / `msd365_business_entity` on each story. Entities not in this file are not authored as User Stories.

**`msd-test-case-rulebook.yaml`**  
Layout and case-model contract for `/generate-test-cases-from-user-stories`: Test Coverage + User Story Test Cases sheets, `TCxx-P/Nxx` IDs, one scenario per user story, acceptance-criteria coverage, and precondition rules. Domain steps come from that user story, not from a bootstrap execution-plan workbook.

---

## Process

```
1. Scan intake files          intake-safety
2. Prerequisite knowledge     workshop-prerequisite-analyzer
3. Extract stories            one pass per SOW topic; transcript excerpt; minutes corroborated or silent
4. Write working CSV          ado_user_story_csv.py
5. Validate                   workshop scope + entity + CSV
6. INVEST scorecard           separate CSV (not on the Excel)
7. Map Feature BPM            public Excel
8. (optional) Test cases      User Story Excel → one workbook per user story
```

Story features come from the run’s Feature BPM file: the operator’s file, or slide 2 of the pre-read. Feature rows: Title 2 = `{annexure id} - {topic}` when that row states an annexure id, otherwise the topic. ID blank. Annexure ID1 is that id, or blank. User Story ID stays blank.

---

## Commands

| Command | What it does | Primary |
|---------|----------------|---------|
| `/generate-user-stories-from-transcript` | Transcript + MoM + prerequisites → one Excel + INVEST CSV | business-analyst-agent, then work-item-mapping-agent |
| `/generate-test-cases-from-user-stories` | User Story Excel → one test-case workbook per user story | test-agent (`from-user-story-excel`) |
| `/expand-test-coverage` | Transcript requirements matched to `epic.json` / `feature.json` → test-case CSV | quality-agent → test-agent (`from-transcript`) |
| `/process-work-items-csv` | ADO CSV export → JSON under `artifacts/work-items/` | work-item-csv-agent |
| `/evaluate-user-stories` | Manual CSV vs AI CSV vs transcript → one HTML report | user-story-evaluation-agent |
| `/generate-html-for-user-stories` | Manual CSV and AI CSV each vs workshop sources → two HTML reports (no comparison) | user-story-evaluation-agent (`source-traceability-html`) |

Required for story generation: `transcript_path`, `mom_paths`, `prerequisite_paths`.

---

## Agents

| Agent | Work |
|-------|------|
| **orchestrator-agent** | Routes the slash command, enforces gates, announces Next command. Does not write stories. |
| **business-analyst-agent** | Prerequisite KB → extract → working CSV → validate → INVEST. Does not fill Feature IDs. |
| **work-item-mapping-agent** | After CSV PASS: match stories to `SOW.json` and write the public Excel. |
| **test-agent** | `from-user-story-excel`: one test-case workbook per user story. `from-transcript`: catalog-matched test-case CSV. |
| **quality-agent** | Coordinates `/expand-test-coverage` only. Not used for MSD-from-Excel. |
| **work-item-csv-agent** | One CSV → one JSON (`epic.json`, `feature.json`, `work-items.json`). |
| **user-story-evaluation-agent** | Compare-CSV HTML, or two independent source-traceability HTMLs. |

Subagents do one bounded step (extract, write, validate, score) and return to the parent. Parents reject failed validation.

---

## Skills

| Skill | When |
|-------|------|
| `intake-safety` | Before any untrusted transcript, MoM, Excel, or CSV is sent to an agent |
| `workshop-prerequisite-analysis` | Build the prerequisite knowledge base (scope) |
| `user-story-from-transcript` | Extract and author ADO user stories from transcript + MoM |
| `work-item-mapping` | Map stories to `SOW.json` and write the public Excel |
| `msd-test-cases-from-user-stories` | Build one test-case workbook per user story from User Story Excel |
| `test-cases-from-transcript` | Match transcript requirements to epic/feature JSON, then write test-case CSV |
| `csv-intake-safety` / `work-item-json-authoring` | `/process-work-items-csv` |
| `user-story-evaluation` | `/evaluate-user-stories` (plus one skill per metric) |
| `user-story-source-traceability` | `/generate-html-for-user-stories` |

---

## Outputs

| File | From |
|------|------|
| `artifacts/intake/user_stories/<date>-user-stories-from-transcript.xlsx` | `/generate-user-stories-from-transcript` |
| `artifacts/intake/user_stories/<date>-invest-scorecard.csv` | same command (separate from the Excel) |
| `artifacts/intake/test_cases/<date>-msd-user-story-test-cases.xlsx` | `/generate-test-cases-from-user-stories` |
| `artifacts/intake/execution_results/<date>-playwright-execution-results.xlsx` | `/execute-test-steps-playwright` |
| `artifacts/audit/<date>-<command>-<task>.md` | every command |

Setup: copy `.cursor/` + `.cursorrules`. Fill `.cursor/config.yaml` before generating product code. Python deps: `scripts/requirements-intake.txt` (PyYAML, openpyxl).
