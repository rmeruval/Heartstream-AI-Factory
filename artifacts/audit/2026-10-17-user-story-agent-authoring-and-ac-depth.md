# Agent Audit — user-story authoring and acceptance-criteria depth

| Field | Value |
|-------|-------|
| **Date** | 2026-10-17 |
| **Command / Agent** | Factory contract for `/generate-user-stories-from-transcript` |
| **Iteration** | 1 |
| **Validation** | Contract text only. Quality scripts were not changed. The v2 workbook was not regenerated. |

## What

Story text is authored by the extractor agent into the rows JSON. A Python file must not hold User Story titles, descriptions, or acceptance criteria.

Deleted:

- `artifacts/intake/.pipeline/2026-10-17-v2-build-rows.py`
- `artifacts/intake/.pipeline/2026-10-17-build-rows.py`

Acceptance criteria stay unbounded. Each `- ` line may be one sentence or several when the source states that detail. A point must come from the transcript excerpt, a corroborated minutes excerpt, or the in-scope pre-read module for that story. A pre-read-only or minutes-only need is still not a User Story.

Updated:

- `docs/intake/user-story-csv-rulebook.yaml` (`generation.acceptance_criteria` and the top-level alias)
- `.cursor/commands/generate-user-stories-from-transcript.md`
- `.cursor/skills/user-story-from-transcript/SKILL.md`
- `.cursor/agents/business-analyst-agent.md`
- `.cursor/subagents/transcript-story-extractor.md`
- `.cursor/templates/ado-user-story-rows-json-template.md`

## Why

`build-rows.py` chose the story sentences in one pass. The rulebook line "one observable outcome per bullet; testable without implementation detail" told the agent to shorten points the sources had already stated.

## How

The prohibition is in the command, the skill, the business-analyst mode, the extractor, and the rows JSON template. The CSV writer, the validators, and the SOW mapper still run after the JSON exists. They were not edited. The 24-character excerpt floor was left in place.

## Validation

No new validator run. `artifacts/intake/2026-10-17-v2-user-stories-from-transcript.xlsx` was not regenerated and was not pushed to Azure DevOps.

## Open items

The next `/generate-user-stories-from-transcript` run is the first run under this contract. The existing v2 stories still reflect the earlier one-pass Python authoring.

## Next command

`/generate-user-stories-from-transcript` when a new workshop extract is ready. Do not push to Azure DevOps unless the operator asks.
