---
name: Design document skill
overview: Add a design-document skill that reads one SDD and the feature-matched FDD from a folder, and wire `/generate-test-cases-from-user-stories` so each user story is supported by those files when its Feature title matches.
todos:
  - id: folder
    content: Move the CRM SDD and three FDDs into inputs/design/CRM and add empty FNO SDD and FDD folders
    status: pending
  - id: skill
    content: Add the design-documents skill and a config path for inputs/design in both .cursor and .claude
    status: pending
  - id: resolver
    content: Add resolve_design_documents.py to match nearest_feature_title to one SDD and one FDD
    status: pending
  - id: corpus
    content: Scope requirement-layer supplements to the matched stories so one FDD cannot attach to another feature
    status: pending
  - id: command
    content: Update the test-case command, test-agent, and MSD skill so phase 2b resolves and scans the design folder
    status: pending
  - id: tests
    content: Add resolver tests for the three CRM features, an unknown feature, and a duplicate file
    status: pending
isProject: true
---

# Design documents for test-case generation

The four Word files sit at the repo root today. The command already accepts one optional `sdd_path` and one optional `fdd_path` for the whole run ([`.cursor/commands/generate-test-cases-from-user-stories.md`](.cursor/commands/generate-test-cases-from-user-stories.md)). It does not choose a document from the story’s Feature. [`scripts/cursor_tc_requirement_layer.py`](scripts/cursor_tc_requirement_layer.py) then token-overlaps every supplement with every story, so one FDD can leak into an unrelated story.

Use a skill plus the live Word files. Do not copy design statements into a second knowledge base. When a document is replaced in the folder, the next run reads the new file.

## Folder

Move the current files into an application folder. F&O stays empty until those documents arrive.

- `inputs/design/CRM/SDD/HeartStream_D365_CRM_SDD.docx` — one solution design for every CRM story
- `inputs/design/CRM/FDD/OOB_BPM_14-Opportunity_to_Close_Orchestration_FDD_v1.1.docx`
- `inputs/design/CRM/FDD/OOB_BPM_5-Contact_Account_Management_FDD_v1.1.docx`
- `inputs/design/CRM/FDD/67-Lead_Scoring_Qualification_FDD_V 01.docx`
- `inputs/design/FNO/SDD/` and `inputs/design/FNO/FDD/` — empty, with a placeholder so the folders stay in git

Feature titles already in this factory match those names: `67 - Lead Scoring & Qualification`, `OOB BPM 5 - Contact & Account Management`, and Opportunity to Close.

## Skill

Add [`.cursor/skills/design-documents/SKILL.md`](.cursor/skills/design-documents/SKILL.md) (and the same file under `.claude/skills/`). It tells the command:

- One SDD file per application folder. Two SDD files in one folder is a blocking question. Zero is non-blocking.
- One FDD per Feature. The filename carries the feature code (`67`, `OOB_BPM_5`, `OOB_BPM_14`) and the feature name.
- Match `nearest_feature_title` from [`scripts/msd_test_case_xlsx.py`](scripts/msd_test_case_xlsx.py) on that code first, then on the normalized name. A story gets that application’s SDD and only the matched FDD.
- No match: record a non-blocking gap and keep generating from the user story. Do not attach another feature’s FDD.
- Two files for the same code: stop and ask which file. Do not pick one. Replacing a confirmed file means removing the old one so only one version remains.
- Operator `--sdd` / `--fdd` still override the folder for that run.
- Story text stays unmodified. SDD and FDD are read-only supplements. Precedence stays story, acceptance criteria, then SDD, then FDD (rule 22). A contradiction between them stays a blocking source contradiction.

Point `.cursor/config.yaml` and `.claude/config.yaml` at `inputs/design`.

## Resolver and requirement layer

Add `scripts/resolve_design_documents.py`. After `extract-stories`, it reads the folder and writes which SDD and which FDD apply to each story locator. Intake-safety scans each resolved `.docx` before analysis, the same gate the command already uses for a supplied SDD or FDD.

Change `build_corpus` and `_related_supplements` in [`scripts/cursor_tc_requirement_layer.py`](scripts/cursor_tc_requirement_layer.py) so a supplement is limited to the stories the resolver named. Token overlap stays only for operator attachments that have no feature scope.

```mermaid
flowchart LR
  stories[User story workbook]
  extract[extract-stories]
  resolve[resolve_design_documents]
  folder[inputs/design/CRM]
  corpus[requirement corpus]
  cases[test cases]
  stories --> extract --> resolve
  folder --> resolve
  resolve --> corpus --> cases
```

## Command

Update the real command name `/generate-test-cases-from-user-stories` in both [`.cursor/commands/generate-test-cases-from-user-stories.md`](.cursor/commands/generate-test-cases-from-user-stories.md) and [`.claude/commands/generate-test-cases-from-user-stories.md`](.claude/commands/generate-test-cases-from-user-stories.md), plus the copies in [`.cursor/agents/test-agent.md`](.cursor/agents/test-agent.md), [`.cursor/skills/msd-test-cases-from-user-stories/SKILL.md`](.cursor/skills/msd-test-cases-from-user-stories/SKILL.md), and the matching `.claude` files.

Phase 2b becomes: resolve the design folder, scan those files, pass the per-story index into `prepare`. `--sdd` and `--fdd` remain optional overrides. ADO comments, attachments, and the consultant workbook stay operator-supplied only.

Add `scripts/test_resolve_design_documents.py` with the three CRM feature titles above, an unknown feature, and a duplicate-code case. The tests use filenames, not the Word contents.
