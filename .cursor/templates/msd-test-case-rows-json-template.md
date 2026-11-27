# MSD test-case rows JSON (input to `msd_test_case_xlsx.py write`)

> Agents produce this file; **never** hand-author the Excel. The writer maps these keys onto sheet `in`. The ADO `ID` column stays blank.

## Path

`artifacts/intake/test_cases/<YYYY-MM-DD>-msd-test-case-rows.json`

## Write command

```bash
python scripts/msd_test_case_xlsx.py write \
  --json artifacts/intake/test_cases/<YYYY-MM-DD>-msd-test-case-rows.json \
  --out artifacts/intake/test_cases/<YYYY-MM-DD>_TestCases_<FeatureName>.xlsx
python scripts/validate-msd-test-case-xlsx.py --xlsx artifacts/intake/test_cases/<YYYY-MM-DD>_TestCases_<FeatureName>.xlsx --cases-json artifacts/intake/test_cases/<YYYY-MM-DD>-msd-test-case-rows.json
```

## Shape

The writer emits sheet `in` and the QA package sheets. Do not add a sheet the rulebook does not name.

`test_case_title` is `Verify {outcome}` in business language. The example must not contain the user story id. `description` quotes the covered criteria and lists `Trace: {story key} AC{n}.{k}` for every criterion that case covers. A case tied to more than one criterion lists every id. An agent writes the title and the steps. A Python script does not compose them. `pretest_setup` uses Environment, Feature enablement and dependencies, Test Data, and Security Roles. Test Data lists only required fields and records the case says must exist. Steps use `step_action` and `step_expected`, name those Test Data fields, and do not copy tester values. The writer numbers them 1, 2, 3. `story_class` is the classification. `meta.acceptance_criteria` lists every stated criterion so a missing case fails validation. `gaps` holds requirement gaps. A gap is not a test case. `branch_stated` is true only when the story states that branch.

`traceability` is required on every case. The MSD writer ignores it. `scripts/cursor_tc_requirement_layer.py attach-traceability` writes it to the companion workbook. Source type is `US`, `AC`, `SDD`, `FDD`, `ADO`, `CQ`, or `BR`.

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
      "test_case_title": "Verify <expected outcome in business language>",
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
