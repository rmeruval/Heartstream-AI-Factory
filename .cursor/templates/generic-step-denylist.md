# Generic step denylist

Fail any TC whose **Steps** or **Expected Result** contain these phrases (substring match, case-insensitive). `/generate-test-cases-from-user-stories` must not emit them. Shared by `automation-companion-author` / `test-case-generator` (must not emit) and `tc-step-quality-validator` (must fail).

| Phrase | Why it fails |
|--------|----------------|
| `Execute the workflow step matching the BR statement` | Placeholder, not executable |
| `Trigger the negative path described in the BR statement` | Placeholder, not executable |
| `Enter data that violates the BR constraint (see checklist statement)` | Generic constraint — no BR-specific invalid data |
| `Validation error is returned (or domain-specific code per BR)` | Error-code laundry list instead of the BR’s actual code |
| `Verify API/UI response matches legacy intent` | Sole verification with no observable assertion |
| `Verify {rule_name}` as the **Summary** (or `Verify ` + checklist rule name only) | Summary is not a user-visible outcome |
| `Reject {rule_name}` as the **Summary** with no failure-mode detail | Same as above for negatives |
| `Open the form.` / `Open the relevant form.` | Generic navigation |
| `Enter the details.` | Generic entry |
| `Validate the data.` | Generic validation |
| `Perform the transaction.` | Generic action |
| `Check the workflow.` | Generic workflow |
| `Verify the output.` / `Verify the result.` | Generic verification |
| `Complete the process.` | Generic close |
| `Navigate to the transaction screen.` | Invented or incomplete navigation |
| `To be confirmed.` / `TBD.` / `TBC.` on an executable case | Placeholder expected result |
| `System should display an error.` | Unverified generic error |
| `Appropriate error message should appear.` | Unverified generic error |
| `System should work correctly.` | Unobservable expected result |
| `Transaction should be processed successfully.` | Generic success |
| `As expected.` | Placeholder expected result |

Also fail when:

- A Constraint **negative** lists a slash-separated code set instead of the one code owned by that BR.
- Expected results name no observable UI text, HTTP status, field, or error code, **and** the TC is not Blocked.
- A Step Action on the MSD workbook path collapses a standard Dynamics 365 action that an OOB recipe defines (for example "Create a call on the opportunity timeline", "Select Close as won"). The recipe's `triggers` in `.cursor/skills/d365-crm-oob-recipes/recipes/*.yaml`, `.cursor/skills/d365-fno-oob-recipes/recipes/*.yaml`, and `.cursor/skills/d365-dualwrite-oob-recipes/recipes/*.yaml` are the pattern list, so this file does not keep a copy. `scripts/validate-msd-test-case-xlsx.py` enforces it through `generation.steps.oob_recipes`.

There is no step-count floor on the MSD path. `CLAUDE.md` forbids failing a case for one. The earlier "fewer than 2 concrete steps" rule applied to the retired BR/API generators only and is removed.

Allow a denylist phrase only if the **same TC** also contains BR-specific data that makes the phrase unnecessary — in practice, rewrite the step; do not keep the placeholder.
