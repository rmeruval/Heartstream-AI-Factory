# Pipeline (this checkout)

Public commands are the seven files in `.claude/commands/`. Orchestrator routes each one to the named primary.

```
/generate-user-stories-from-transcript
        → Excel (Workshop → Feature BPM → User Stories) + INVEST CSV, then package approval. If the Feature title already exists, ask Push new, Review, or Cancel before any Azure DevOps create
/generate-test-cases-from-user-stories
        → one test-case workbook per user story
/expand-test-coverage
        → test-case CSV matched to epic.json + feature.json
/process-work-items-csv
        → one JSON per ADO CSV
/evaluate-user-stories
        → comparison HTML (Draft — Pending Method Review)
/generate-html-for-user-stories
        → two source-traceability HTMLs (Draft — Pending Method Review)
/execute-test-steps-playwright
        → run existing PS rows from a user-story test-case workbook, then Excel results (one row per executed case). Each case is one user story. Do not author steps. Do not run BS rows. Ask before the browser starts
```

Story Features come from the run’s Feature BPM input: the operator’s file, or slide 2 of the pre-read when that file is not supplied. `/expand-test-coverage` is the command that reads `epic.json` and `feature.json`.

Satellites do not move a harness row unless the command says they do. Scores stay **Draft — Pending Method Review** until `ASSUMPTION-USEVAL-001` or `ASSUMPTION-USHTML-001` is accepted.

User stories come only from `/generate-user-stories-from-transcript`.
