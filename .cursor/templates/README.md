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
| `prerequisite-test-data-template.md` | `/create-test-data` feature file |
| `test-data-md-template.md` | `/create-test-data` case file |
| `gherkin-story-template.md` | `gherkin-acceptance-criteria-writer` |
| `work-items-output.schema.json` | not used by the four public commands |
| `work-items-summary-template.md` | not used by the four public commands |
| `test-cases-template.md` | legacy case-body shape; not a public command output |
| `test-matrix-template.md` | not used by the four public commands |
| `test-cases-br-coverage-template.md` | br-coverage-validator |
| `test-package-review-template.md` | not used by the four public commands |
| `br-tc-taxonomy.md` | not used by the four public commands |
| `generic-step-denylist.md` | `/generate-test-cases-from-user-stories` step denylist |
| `test-case-quality-metrics-template.md` | not used by the four public commands |
| `intake-manifest.schema.md` | not used by the four public commands |
| `bdd-test-case-template.md` | not used by the four public commands |
| `plan-act-validate-refine-loop.md` | build/quality loop for the public commands |
| `plan-as-input-protocol.md` | orchestrator when a governed plan or story artifact is supplied |
| `ooda-self-heal-loop.md` | quality-agent (self-heal inner loop only) |
| `subagent-io-template.md` | subagent return contract |
| `audit-trail-template.md` | every public command |
| `user-story-evaluation-metrics.yaml` | `/evaluate-user-stories` metric contract |
| `user-story-evaluation-report-template.md` | `/evaluate-user-stories` evaluation JSON shape |
| `user-story-source-analysis-contract.yaml` | not used by the four public commands |
| `user-story-source-analysis-report-template.md` | not used by the four public commands |
