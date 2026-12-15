# Hooks

Claude wires these in `.claude/settings.json`. They sit on top of the factory directories the commands write.

- `UserPromptSubmit` runs `scaffold-from-command.mjs`, then `workflow-metrics.mjs prompt`. Scaffold creates `artifacts/audit`, `artifacts/intake`, `docs/intake`, and `docs/harness` when the prompt names a public command. It also creates `artifacts/intake/user_stories` for `/generate-user-stories-from-transcript`, `artifacts/intake/test_cases` for `/generate-test-cases-from-user-stories`, `artifacts/intake/execution_results` for `/execute-test-steps-playwright`, and `artifacts/intake/test_data` for `/create-test-data`.
- `Stop` and `SubagentStop` run `workflow-metrics.mjs` so a command run and a specialist return can close or refresh metrics.
- `PreToolUse` on Bash runs `secret-guard.mjs`, `verify-artifacts.mjs`, and `workflow-metrics.mjs shell-start`. The secret guard and the artifact check stay in front of the shell. Do not remove them to match Cursor's narrower matcher.
- `PreToolUse` on Write and Edit runs `scope-guard.mjs`.
- `PostToolUse` on Write and Edit runs `provenance-guard.mjs`.
- `PostToolUse` and `PostToolUseFailure` on Bash run `workflow-metrics.mjs shell-finish`.

`secret-guard`, `scope-guard`, and `provenance-guard` are Claude controls. Cursor's `hooks.json` does not replace them.
