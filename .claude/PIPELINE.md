# Pipeline (this checkout)

Public commands are the five files in `.claude/commands/`. Orchestrator routes each one to the named primary.

```
/generate-user-stories-from-transcript
        → Excel (Workshop → Feature BPM → User Stories) + INVEST CSV, then package approval. If the Feature title already exists, ask Push new, Review, or Cancel before any Azure DevOps create
/generate-test-cases-from-user-stories
        → requirement gaps and clarifications, then one test-case workbook per user story plus a traceability workbook. Source stories stay unmodified
/evaluate-user-stories
        → comparison HTML (Draft — Pending Method Review)
/execute-test-steps-playwright
        → run integer Test Step rows from the public Test Cases sheet, then Excel results (one row per executed case). Each case is one user story. Do not author steps. Do not search that sheet for a TS, BS, or PS label. Ask before the browser starts
/create-test-data
        → one shared prerequisite-test-data.md in the feature folder, and test-data.md under the user story id in each case folder with only the values that case uses during execution
```

Story Features come from the run’s Feature BPM input: the operator’s file, or slide 2 of the pre-read when that file is not supplied.

Satellites do not move a harness row unless the command says they do. Scores stay **Draft — Pending Method Review** until `ASSUMPTION-USEVAL-001` is accepted.

User stories come only from `/generate-user-stories-from-transcript`.
