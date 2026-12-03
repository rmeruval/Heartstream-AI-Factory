# ADO user story rows JSON (input to `ado_user_story_csv.py write`)

> Agents produce this file; **never** hand-author the CSV. Template: one object per CSV row, keys = rulebook `columns.stories.order` headers (`csv.column_order` is an alias).

## Path

`artifacts/intake/user_stories/<YYYY-MM-DD>-user-story-rows.json`

## Write command

```bash
python scripts/ado_user_story_csv.py write \
  --json artifacts/intake/user_stories/<YYYY-MM-DD>-user-story-rows.json \
  --out artifacts/intake/user_stories/<YYYY-MM-DD>-user-stories-working.csv
python scripts/validate-user-story-csv.py --csv artifacts/intake/user_stories/<YYYY-MM-DD>-user-stories-working.csv
```

## Minimal shape (abbreviated)

Do not add Epic/Feature objects here. Mapping writes matched catalog Epic/Feature rows (with IDs) into the public Excel.

```json
[
  {
    "Work Item Type": "Workshop",
    "Title 1": "WS-<id> - <topic summary>",
    "Description": "<session scope>",
    "Area Path": "<Iteration>\\<Area>",
    "State": "In Review"
  },
  {
    "Work Item Type": "User Story",
    "Title 3": "<short title>",
    "Description": "As a <role>, I need to <need>, so that <benefit>.",
    "Acceptance Criteria": "- <criterion one>\n- <criterion two>",
    "GxP Impact": "Yes",
    "User Story Type": "Configuration",
    "State": "New"
  },
  {
    "Work Item Type": "Issue",
    "Title 3": "<issue title>",
    "Description": "Risk: ...\nImpact: ...\nMitigation: ...",
    "Area Path": "<Iteration>\\<Area>"
  }
]
```

The extractor agent writes this JSON directly, one slide 2 topic at a time, after the cited-fact pass. It does not set **Fit Gap Status**, **GxP Impact**, or **User Story Type**. **fit-gap-classifier** sets **Fit Gap Status** to `Fit` or `Gap` on every User Story after this JSON exists, from `.cursor/skills/heartstream-fit-gap/SKILL.md`. A process match with no single Scenario is Gap and keeps that process id. It leaves Fit Gap Status blank on every other work item type. **gxp-impact-classifier** then sets **GxP Impact** to `Yes` or `No` when the cited text supports that value, with **GxP Reasoning** that says why, or leaves it blank and writes **GxP Reasoning** starting with `Pending question:` and including `Question:`. Before Yes or No, reuse a connected story's cited use only when the cited text establishes record identity. It does not write `Need Clarification`. It leaves both fields blank on every other work item type. **user-story-type-classifier** then sets **User Story Type** to `Workflow`, `Report`, `Interface`, `Conversion`, `Customization/OOB`, or `Configuration` on every User Story, including when some GxP cells are still pending, and leaves it blank on every other work item type. `scripts/gxp_impact_gate.py` then asks each pending story before the working CSV. Yes or No writes that value and why. A waive writes `Need Clarification`, and the reason explains the missing use. Do not put either value in Description. Do not create a Python file whose string literals are the User Story title, description, or acceptance criteria. `acceptance_criteria_cell()` and `issue_description_cell()` in `scripts/ado_user_story_csv_layout.py` stay inside the CSV writer. They do not choose the story text. Each Acceptance Criteria line starts with `- ` and may be one sentence or several when the source states that detail.
