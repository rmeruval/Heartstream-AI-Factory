---
name: Author and app branches
overview: Stop using a fixed author and stop pushing main. The first run asks for the operator's GitHub name and email and stores them. CRM writes go to branch crm, and FNO writes go to branch fno.
todos:
  - id: author-gate
    content: Clear the hardcoded author and ask on first run, then store the answer in both configs
    status: pending
  - id: app-branches
    content: Pull and push crm or fno from the run's application, and refuse main
    status: pending
  - id: wire-commands
    content: Pass the application into pull and push in both command trees and both process-flow skills
    status: pending
  - id: tests
    content: Cover a missing author, a refused main push, and a CRM push that leaves main unchanged
    status: pending
isProject: true
---

# Operator author and CRM or FNO branches

`content_repo` in [`.cursor/config.yaml`](.cursor/config.yaml) and [`.claude/config.yaml`](.claude/config.yaml) still has `branch: main` and Santhosh Madhavan, `314653@ust.com`. [`scripts/publish_sprint_content.py`](scripts/publish_sprint_content.py) pulls and pushes that one branch.

## Author

Clear `author_name` and `author_email` in both configs. Do not write a default.

On `pull` and `push`, if either value is blank, exit 2 and ask: **What is the GitHub author name and email?** Do not pull or push. When the operator answers, `python scripts/publish_sprint_content.py record-author --name "<name>" --email "<email>"` writes those two fields in both configs. The agent cannot invent or answer this. Later runs use the stored values and do not ask again.

The factory git config stays unchanged. Commits in the test-suite clone use the stored name and email only.

## Branches

Replace `branch: main` with:

- CRM -> `crm`
- FNO -> `fno`

`pull` and `push` take `--application CRM` or `--application FNO` and use that branch. A request for `main`, or any other name, exits 2 and does not push.

The application comes from the run, using the tokens already in `playwright_execution.applications`: Sales, Sales Hub, Customer Service Hub, and CRM select `crm`. Finance and Operations selects `fno`. If the run cites both, or cites neither, stop and ask which one. Do not pick.

One local clone stays at `../test-suite-heartstream`. `pull --application CRM` checks out `crm` and fast-forwards it. `pull --application FNO` does the same for `fno`. A dirty tree still stops before the switch and does not discard files. If that branch is not on the remote yet, create it locally from the current checkout and do not push `main`. The existing `main` history stays where it is.

```mermaid
flowchart TD
  start[Writer command] --> author{Author stored}
  author -->|no| askAuthor[Ask GitHub name and email]
  askAuthor --> start
  author -->|yes| app{One application}
  app -->|CRM| pullCrm[Pull branch crm]
  app -->|FNO| pullFno[Pull branch fno]
  app -->|both or neither| askApp[Ask which branch]
  pullCrm --> write[Write into the clone]
  pullFno --> write
  write --> askPush[Ask whether to push]
  askPush -->|Yes| pushBranch[Push that branch only]
  askPush -->|No or silence| keep[Leave files unpushed]
```

## Commands

In both [`.cursor/commands/`](.cursor/commands/) and [`.claude/commands/`](.claude/commands/), and in both process-flow skills, pass `--application CRM` or `--application FNO` to `pull` and to `push`. The question stays **Should I push Sprints and Business_Sub_Process to the test-suite repo?** and names the branch. Only **Yes** pushes. Silence is not yes. Azure DevOps approval is unchanged.

Update [`scripts/test_publish_sprint_content.py`](scripts/test_publish_sprint_content.py) so a missing author exits 2, `main` is refused, and a CRM push updates `crm` without updating `main`.
