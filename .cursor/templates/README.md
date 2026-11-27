# Templates

Contracts for the public commands. Use these files — do not invent a parallel doc shape.

## By command

| Template | Used by |
|----------|---------|
| `user-story-csv-rulebook-template.yaml` | `/generate-user-stories-from-transcript` one-time rulebook bootstrap |
| `transcript-story-extraction-template.md` | `/generate-user-stories-from-transcript` |
| `ado-user-story-rows-json-template.md` | row JSON before `ado_user_story_csv.py write` |
| `msd-test-case-rulebook-template.yaml` | `/generate-test-cases-from-user-stories` one-time MSD rulebook bootstrap |
| `msd-test-case-extraction-template.md` | `/generate-test-cases-from-user-stories` extraction notes |
| `msd-test-case-rows-json-template.md` | case JSON before `msd_test_case_xlsx.py write` |
| `gherkin-story-template.md` | `gherkin-acceptance-criteria-writer` |
| `generic-step-denylist.md` | `/generate-test-cases-from-user-stories` step text |
| `plan-as-input-protocol.md` | orchestrator when a governed plan or story artifact is supplied |
| `subagent-io-template.md` | subagent return contract |
| `audit-trail-template.md` | every public command |
| `user-story-evaluation-metrics.yaml` | `/evaluate-user-stories` metric contract |
| `user-story-evaluation-report-template.md` | `/evaluate-user-stories` evaluation JSON shape |
