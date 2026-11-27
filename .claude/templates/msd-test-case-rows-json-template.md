# MSD test-case rows JSON (input to `msd_test_case_xlsx.py write`)

> Agents produce this file; **never** hand-author the Excel. Keys under each case/step are **role names** from the rulebook (`columns.register.roles`). The writer maps roles → header labels.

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

Coverage and ISV sheets are **derived by the writer**. Do not include them here.

`step_number` is `BS01`, `BS02`, … then `PS01`, `PS02`, …. `PS` rows follow every `BS` row. `PS` may be absent. Do not use integer step numbers.

```json
{
  "meta": {
    "source_excel": "<user-story workbook path>",
    "project_label": "<from config or rulebook fallback>"
  },
  "cases": [
    {
      "scenario_id": 1,
      "business_process": "<this user story title>",
      "source_locator": "<story source_locator>",
      "source_story_title": "<this user story title>",
      "happy_path_criteria": ["<each happy-path acceptance criterion>"],
      "test_case_id": "<from id_patterns.test_case_id>",
      "test_case_title": "<short headline>",
      "test_type": "<allowed test_types value>",
      "priority": "<allowed priority value>",
      "preconditions": "<cited setup only>",
      "coverage_focus": "<acceptance criteria this case covers>",
      "provenance": {
        "behavior_id": "TC-<id>",
        "source_path": "<user-story excel>",
        "source_locator": "<sheet/row or story ID>",
        "confidence": "derived"
      },
      "steps": [
        {
          "step_number": "BS01",
          "detailed_test_step": "<business handoff cited from AC/need>",
          "step_owner": "<role from story or named actor>",
          "application_isv": "<cited Dynamics/integration token(s)>",
          "test_data": "<cited values or empty>",
          "expected_result": "<observable outcome>"
        },
        {
          "step_number": "PS01",
          "detailed_test_step": "<sitemap-grounded Playwright action>",
          "step_owner": "<same cited role or blank>",
          "application_isv": "<same cited token as the BS rows>",
          "test_data": "<cited values or empty>",
          "expected_result": "<what that screen must show>"
        }
      ]
    }
  ]
}
```
