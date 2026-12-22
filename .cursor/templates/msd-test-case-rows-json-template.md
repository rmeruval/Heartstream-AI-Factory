# MSD test-case rows JSON (input to `msd_test_case_xlsx.py write`)

> Agents produce this file; **never** hand-author the Excel. The writer maps these keys onto the `Test Cases` sheet. The ADO `ID` column stays blank.

## Path

`artifacts/intake/test_cases/<input-stem>/<YYYY-MM-DD>-msd-test-case-rows.json`

## Write command

```bash
python scripts/msd_test_case_xlsx.py write \
  --json artifacts/intake/test_cases/<input-stem>/<YYYY-MM-DD>-msd-test-case-rows.json \
  --out Sprints/Sprint_1/<feature>/<YYYY-MM-DD>_TestCases_<FeatureName>.xlsx
python scripts/validate-msd-test-case-xlsx.py --xlsx Sprints/Sprint_1/<feature>/<YYYY-MM-DD>_TestCases_<FeatureName>.xlsx --cases-json artifacts/intake/test_cases/<input-stem>/<YYYY-MM-DD>-msd-test-case-rows.json
```

## Shape

The writer emits the single `Test Cases` sheet. Do not add a sheet the rulebook does not name.

`test_case_title` is `{storyId}-AC{n} — Verify: {one outcome}`. Use `AC1/AC2`, `DD`, or `N/A` when that prefix applies. An agent writes the title and the steps. A Python script does not compose them. When `description` already contains `Test Case ID:` and `Execution Status:`, the writer keeps it. Otherwise the writer builds Description from the story, the public id `TC-{storyId}-{nnn}`, Requirement, Priority, Overall Expected Result, and Execution Status. `pretest_setup` uses `1) Pretest Setup`, `2) Test Data`, and `3) Security Role`. Test Data lists only required fields and records the case says must exist. Steps use `step_action` and `step_expected`, name those Test Data fields, and do not copy tester values. The writer numbers them 1, 2, 3. A positive save case ends with a reopen step. `story_class` is the classification. `meta.acceptance_criteria` lists every stated criterion so a missing case fails validation. `gaps` holds requirement gaps. A gap is not a test case. An implied unsettled branch is a blocking full-step gap before case JSON. After a waive, that case may remain a blocked shell. `branch_stated` is true only when the story states that branch.

`traceability` is required on every case. The MSD writer ignores it. `scripts/cursor_tc_requirement_layer.py attach-traceability` writes it to the companion workbook. Source type is `US`, `AC`, `SDD`, `FDD`, `ADO`, `CQ`, `BR`, or `OOB`.

```json
{
  "meta": {
    "source_excel": "<user-story workbook path>",
    "project_label": "<from config or rulebook fallback>"
  },
  "cases": [
    {
      "scenario_id": 1,
      "user_story_id": "<source story id or blank>",
      "business_process": "<this user story title>",
      "source_locator": "<story source_locator>",
      "source_story_title": "<this user story title>",
      "happy_path_criteria": ["<each happy-path acceptance criterion>"],
      "test_case_id": "<story key> AC1.1",
      "test_case_title": "<story id>-AC1 — Verify: <one outcome>",
      "story_class": "Configuration",
      "branch_stated": true,
      "path_type": "Happy",
      "ac_ids": ["AC1"],
      "ac_text": ["<criterion text>"],
      "area_path": "<source story area path or blank>",
      "pretest_setup": "<sign-in, hub access, and any record the criterion assumes>",
      "description": "User Story: <id> — <title>\nAcceptance Criteria: AC1 <criterion text>\nPath: Happy\nTrace: <story key> AC1.1",
      "test_type": "<allowed test_types value>",
      "test_case_description": "<business sentences joined with a space>",
      "priority": "<allowed priority value>",
      "preconditions": "<cited setup only>",
      "coverage_focus": "<acceptance criteria this case covers>",
      "traceability": [
        {
          "source_type": "AC",
          "source_reference": "<AC id from the requirement corpus>",
          "related_business_rule": null
        }
      ],
      "provenance": {
        "behavior_id": "TC-<id>",
        "source_path": "<user-story excel>",
        "source_locator": "<sheet/row or story ID>",
        "confidence": "derived"
      },
      "steps": [
        {
          "step_action": "On the left-hand list, under the cited area, click the list named in the story.",
          "step_expected": "The list named in the story opens."
        }
      ]
    }
  ],
  "gaps": [
    {
      "gap_id": "GAP-<story key>-01",
      "category": "Missing Business Data",
      "description": "<what the story does not state>",
      "impact": "cannot generate <path> case",
      "information_required": "<question for the functional SME>",
      "status": "BLOCKED",
      "user_story_id": "<story key>",
      "path_type": "Negative",
      "question": "<same question>"
    }
  ]
}
```
