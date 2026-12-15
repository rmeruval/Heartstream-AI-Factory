import json

p = r"artifacts/intake/execution_results/2026-12-12-playwright-execution-results.json"
d = json.load(open(p, encoding="utf-8"))
obs = d["observations"]
row = {
    "test_case_id": "TC-121020-001",
    "actual_result": (
        "- 1. Leads page is displayed.\n"
        "- 2. New Lead is displayed.\n"
        "- 3. Topic is HS-LEAD-121020-001.\n"
        "- 4. Last Name is Hale.\n"
        "- 5. Company was cleared. The form shows Company: Required fields must be filled in.\n"
        "- 6. Save did not complete. The notification is Company : Required fields must be filled in.\n"
        "- 7. More commands was not opened. The lead is still unsaved.\n"
        "- 8. Process was not selected. The lead is still unsaved.\n"
        "- 9. Qualify was not selected. The lead is still unsaved.\n"
        "- 10. Qualify in the dialog was not selected. The lead is still unsaved.\n"
        "- 11. Finish was not selected. The lead is still unsaved.\n"
        "- 12. The lead was not reopened. It was not saved."
    ),
    "pass_fail_status": "Fail",
}
row_skip = {
    "test_case_id": "TC-110479-003",
    "actual_result": (
        "- 1. Opportunities page is displayed.\n"
        "- 2. HS-OPP-110479 is open.\n"
        "- 3. Create a timeline record lists Task.\n"
        "- 4. Quick Create: Task is displayed.\n"
        "- 5. Subject is Collaboration task.\n"
        "- 6. Save and Close put the task on the timeline as Active.\n"
        "- 7. The reopened task still shows Collaboration task, regarding HS-OPP-110479."
    ),
    "pass_fail_status": "Pass",
}
row2 = {
    "test_case_id": "TC-110478-001",
    "actual_result": (
        "- 1. Leads page is displayed.\n"
        "- 2. New Lead is displayed.\n"
        "- 3. Topic is HS-LEAD-110478-NEW.\n"
        "- 4. Last Name is Hale.\n"
        "- 5. Email is hs.lead.110478@example.com.\n"
        "- 6. Save opens Duplicate records found.\n"
        "- 7. The matched lead is Hale with the same email, modified 12/12/2026 1:55 PM.\n"
        "- 8. Ignore and save completed. The header shows Saved.\n"
        "- 9. The reopened record still shows HS-LEAD-110478-NEW."
    ),
    "pass_fail_status": "Pass",
}
if any(o["test_case_id"] == row["test_case_id"] for o in obs):
    print("exists", len(obs))
else:
    obs.append(row)
    json.dump(d, open(p, "w", encoding="utf-8"), indent=2)
    print("appended", len(obs))
