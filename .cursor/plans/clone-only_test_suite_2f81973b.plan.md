---
name: Clone-only test suite
overview: Stop writing Sprints and Business_Sub_Process inside the factory. Those folders live only in the local test-suite clone. Every command that writes them pulls first, then asks before it commits and pushes.
todos:
  - id: retarget-paths
    content: Point sprint_dir and the process root at the local test-suite clone
    status: pending
  - id: pull-ask-push
    content: Replace the factory mirror with pull, and push only after an explicit Yes
    status: pending
  - id: wire-commands
    content: Update both command trees and the process-flow skill to pull, write into the clone, and ask before push
    status: pending
  - id: tests
    content: Cover pull-stop, no push without Yes, and feature paths outside the factory
    status: pending
isProject: true
---

# Write test artifacts only in the test-suite clone

`Sprints` and `Business_Sub_Process` stay out of the factory working tree. The local clone at `../test-suite-heartstream` (from [`.cursor/config.yaml`](.cursor/config.yaml) `content_repo.local_clone`) is the only copy the commands read and write. GitHub `main` is updated only after the operator says yes.

```mermaid
flowchart TD
  start[Writer command] --> pull[Pull test-suite main]
  pull -->|fails or dirty| stop[Stop before any write]
  pull -->|ok| write[Write into the local clone]
  write --> ask[Ask whether to push]
  ask -->|Yes| push[Commit and push main]
  ask -->|No or silence| keep[Leave the files unpushed in the clone]
```

## Where files are written

[`scripts/sprint_output.py`](scripts/sprint_output.py) `sprint_dir()` today returns `<factory>/Sprints/Sprint_1`. Change it to `<local_clone>/Sprints/Sprint_1`, using `content_repo.local_clone` and `sprints.current`. `resolve` already returns that directory as `feature_path`, so case packs follow it.

Add a process root helper that returns `<local_clone>/Business_Sub_Process`. The process-flow skill uses that path. There is no sprint level under it.

Do not copy the leftover factory folders over the clone, and do not delete them. They stay gitignored.

## Pull, then ask, then push

Replace the mirror inside [`scripts/publish_sprint_content.py`](scripts/publish_sprint_content.py). That mirror copies the factory trees onto the clone and deletes anything the factory copy does not have. The clone becomes the working tree instead.

- `pull` checks out `main`, fetches, and fast-forwards. If the clone has uncommitted changes, or the histories diverge, it exits 2 and does not discard files. The command stops before it writes.
- `push --command <name>` commits only `Sprints` and `Business_Sub_Process` in the clone, then pushes `main`. It runs only after the operator answers **Yes**. Silence is not yes. **No** leaves the new files unpushed in the clone.
- The configured author stays Santhosh Madhavan, `314653@ust.com`. The factory git config is not changed.
- Azure DevOps approval is unchanged. This question does not approve an ADO push, and an ADO approval does not push the test-suite repo.

## Commands

Apply the same three steps in both [`.cursor/commands/`](.cursor/commands/) and [`.claude/commands/`](.claude/commands/), and in both process-flow skills:

- `/generate-user-stories-from-transcript`
- `/generate-test-cases-from-user-stories`
- `/create-test-data`
- `/execute-test-steps-playwright`
- process-flow cases

Before the first write into those trees, run `python scripts/publish_sprint_content.py pull`. Pass `--out` and `--feature-dir` from `sprint_output.py resolve`, which will be a path under the clone. After the write succeeds, ask **Should I push Sprints and Business_Sub_Process to the test-suite repo?** Only **Yes** runs `push`.

Update the tests in [`scripts/test_publish_sprint_content.py`](scripts/test_publish_sprint_content.py) and the sprint-path cases in [`scripts/test_sprint_output.py`](scripts/test_sprint_output.py) so they use a temporary clone and no longer expect a factory `Sprints` folder or an automatic mirror push.
