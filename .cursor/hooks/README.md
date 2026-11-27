# Hooks

- `beforeSubmitPrompt` ensures `artifacts/audit`, `artifacts/intake`, `docs/intake`, and `docs/harness` when the prompt names one of the four public commands (`failClosed: false`). The same hook ensures `artifacts/intake/user_stories` for `/generate-user-stories-from-transcript`, `artifacts/intake/test_cases` for `/generate-test-cases-from-user-stories`, and `artifacts/intake/execution_results` for `/execute-test-steps-playwright`.
- `beforeSubmitPrompt` also starts a workflow metrics run for those commands. `stop` and `afterAgentResponse` merge model and token usage from the hook payload. ADO push scripts start and close their own run around `push-user-stories-to-ado.py` and `push-test-cases-to-ado.py`. Metrics never block the command (`failClosed: false`).
- `beforeSubmitPrompt`, `stop`, and `afterAgentResponse` append raw traced fields to `artifacts/metrics/hook-payload-trace.jsonl` and `hook-payload-trace.md` (no renaming). View with `python scripts/workflow_metrics.py show-payload-trace`.
- `beforeShellExecution` on commit/push runs artifact policy (`failClosed: true`).
