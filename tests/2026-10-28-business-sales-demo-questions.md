# Business sales demo — questions and talking points

**Audience:** Sales and pre-sales presenting the HeartStream workshop intake factory (`HEARTSTREAM-PHILIPS` checkout).  
**Purpose:** Questions you should be able to answer before the demo, plus questions prospects typically ask.  
**As of:** 2026-10-28 (seven public slash commands in `.cursor/PIPELINE.md`).

---

## 1. Elevator pitch and problem fit

| # | Question (sales perspective) | What to anchor on |
|---|---------------------------|-------------------|
| 1.1 | What business problem does this folder solve? | Turns workshop artifacts (transcript, minutes, prerequisites) into **structured user stories**, **test cases**, and **traceable evidence**—without inventing requirements the client never said. |
| 1.2 | Who is the buyer vs. the daily user? | **Buyer:** program lead, QA lead, transformation PM, ADO owner. **User:** BA, test lead, workshop facilitator running Cursor commands. |
| 1.3 | Is this the customer’s Dynamics 365 product, or something we install in their tenant? | This checkout is a **workshop intake factory**—Excel, CSV, HTML, JSON, and Playwright step markdown. It does **not** generate or deploy product application code. |
| 1.4 | What is the “before and after” story for a 2-day workshop? | **Before:** manual story writing, inconsistent AC, weak SOW alignment, test cases disconnected from stories. **After:** one Excel hierarchy, INVEST scorecard, optional MSD E2E workbook, optional UI execution steps against the HeartStream CRM sandbox. |
| 1.5 | How is this different from “just using ChatGPT on the transcript”? | Fixed **pipeline**, **rulebooks**, **validators**, **intake safety**, **audit trail**, and **no overwrite without consent**—outputs are repeatable and defensible, not one-off chat. |

---

## 2. The seven capabilities (what to demo in order)

| # | Question | Short answer |
|---|----------|--------------|
| 2.1 | What are the only commands we should show? | The seven in `.cursor/PIPELINE.md`—no other slash commands exist in this kit. |
| 2.2 | What does `/generate-user-stories-from-transcript` produce? | Public **User Story Excel** (Workshop → **Feature BPM** → User Stories) plus separate **INVEST scorecard CSV**. |
| 2.3 | What inputs must the client provide for story generation? | Transcript, **minutes (MoM)**, and **prerequisite** scope documents (paths configured in `.cursor/config.yaml`). |
| 2.4 | What does `/generate-test-cases-from-user-stories` produce? | **Microsoft Dynamics E2E test-case workbook** aligned to the MSD rulebook—not copied from a bootstrap execution-plan template. |
| 2.5 | When do we use `/expand-test-coverage` instead? | When you have a transcript plus catalog **`epic.json`** and **`feature.json`** (often after `/process-work-items-csv`) and need **CSV test cases** tied to Epic/Feature IDs. |
| 2.6 | What does `/process-work-items-csv` do for the sales story? | Turns an **Azure DevOps CSV export** into structured JSON (`epic.json`, `feature.json`, etc.) for downstream catalog matching. |
| 2.7 | What do `/evaluate-user-stories` and `/generate-html-for-user-stories` prove to a skeptical client? | **Evaluation:** manual vs AI-generated stories vs transcript (HTML report). **Traceability:** each CSV independently traced to transcript, MoM, pre-read, SOW—two HTML reports, not a manual-vs-AI fight. |
| 2.8 | What is `/execute-test-steps-playwright` for in a sales demo? | Shows **path from test case → UI steps → optional live run** in the HeartStream CRM workshop URL; human must approve browser execution unless the steps markdown is supplied as input. |
| 2.9 | What is the recommended demo sequence? | Stories from transcript → (optional) test cases from Excel → (optional) Playwright steps → show audit files. Add evaluation/traceability if the buyer cares about **quality metrics**. |

---

## 3. Deliverables the client can take away

| # | Question | Answer |
|---|----------|--------|
| 3.1 | What files land in `artifacts/intake/`? | Dated Excel/CSV/HTML/markdown (e.g. user stories, INVEST, MSD E2E xlsx, test-case CSV, Playwright steps/results). |
| 3.2 | Is there always an audit trail? | Yes—`artifacts/audit/<date>-<command>-<task>.md` for every public command completion or escalation. |
| 3.3 | Can we push stories straight into Azure DevOps? | The transcript command’s pipeline includes an optional **push script** phase (`scripts/push-user-stories-to-ado.py`) when configured—confirm environment and credentials with delivery, not in a generic demo. |
| 3.4 | What format are user stories in? | ADO-oriented CSV rulebook: **As a … I need to … so that …**, acceptance criteria, Dynamics **area path / entity** fields from a closed catalog—not free-text guesses. |
| 3.5 | Do test cases show Pass/Fail automatically? | Generated cases default to **Not Run**. Pass/Fail appears only after **human-approved** Playwright execution (or when executing from a supplied steps file). |

---

## 4. Trust, quality, and “will the AI make things up?”

| # | Question | How to respond |
|---|----------|----------------|
| 4.1 | How do we promise the AI won’t invent requirements? | **Provenance rule:** behavior must cite a source or be flagged as assumption; validators and scope rulebooks block out-of-scope entities and silent conflicts. |
| 4.2 | What happens if the transcript mentions something not in prerequisites? | **Workshop prerequisite scope rulebook** excludes or logs out-of-scope topics; conflicts become **Open DQ** (documented gaps), not silent inclusion. |
| 4.3 | What is INVEST and why show it separately from Excel? | INVEST scorecard is a **separate CSV** so facilitators can review story quality without mixing scores into the client-facing workbook. |
| 4.4 | Can we claim evaluation scores are “certified”? | Evaluation and source-traceability HTML can be **Draft — Pending Method Review** while specific evaluation assumptions are open—position as **transparent methodology**, not a final audit sign-off. |
| 4.5 | What is “intake safety”? | Untrusted files are scanned before agents read them; serious findings **stop the run** until redaction or an approved waiver. Good story for **enterprise security** buyers. |
| 4.6 | Will the tool overwrite yesterday’s deliverable? | **No by default**—if the output path already exists, the run stops until the operator chooses **new** or **overwrite**. |

---

## 5. Microsoft Dynamics and workshop scope

| # | Question | Answer |
|---|----------|--------|
| 5.1 | Which Dynamics apps does story generation understand? | Stories map to a **closed catalog** built from workshop **Area Paths** (domain, application, business entity)—not every possible D365 module unless it’s in that catalog. |
| 5.2 | Can we demo Finance, Supply Chain, or F&O screens? | **Playwright command** is locked to **`https://heartstreamworkshop.crm.dynamics.com/`**—Sales Hub / Customer Service Hub style CRM flows, not F&O URLs. |
| 5.3 | How are features organized on the Excel? | After CSV validation, stories map to the client’s **Feature BPM** file (not generic epic/feature JSON for that Excel step). |
| 5.4 | Where do Epic/Feature IDs in test coverage come from? | **`/expand-test-coverage`** uses `epic.json` / `feature.json`; **`/generate-user-stories-from-transcript`** Excel mapping uses **Feature BPM**, not SOW.json alone for Feature rows (SOW remains part of broader catalog/traceability context). |

---

## 6. What we deliberately do **not** sell from this folder

| # | Question | Clear “no” |
|---|----------|------------|
| 6.1 | Does this implement custom plugins, integrations, or code fixes? | **No** `/fix-issue` or product implement spine—workshop corrections go through the seven intake commands only. |
| 6.2 | Does it replace consultants in the workshop? | It **accelerates documentation and test design**; facilitators still own scope decisions, Open DQs, and sign-off. |
| 6.3 | Does it auto-click Save in CRM or create production data? | Playwright policy: leave **New**, **New Case**, and **Save** unclicked; execution needs **signed-in browser** and explicit consent. |
| 6.4 | Can any industry use the same catalog out of the box? | The kit is **workshop-configured** (prerequisites, Feature BPM, entity catalog)—not a vertical SaaS with hardcoded domain rules in agents. |

---

## 7. Demo logistics (questions sales asks ops before the meeting)

| # | Question | Checklist |
|---|----------|-----------|
| 7.1 | What must be installed? | Cursor with this repo, Python deps (`scripts/requirements-intake.txt`), configured `.cursor/config.yaml`. |
| 7.2 | What sample sources do we use? | `sources/transcripts/`, `sources/mom/`, `sources/preread/`, `sources/workbooks/`—use **sanitized** workshop copies only. |
| 7.3 | How long does each command take live? | Depends on transcript size and model; plan **narrated partial runs** or pre-generated artifacts in `artifacts/intake/` for reliability. |
| 7.4 | Do we need MCP / Playwright for every demo? | **No** for story and test-case commands; **yes** for live browser execution (Playwright MCP). Steps file can be shown without running the browser. |
| 7.5 | What if the browser shows a sign-in page? | Run stops until the operator signs in—do not invent credentials in front of the client. |
| 7.6 | Can we show a failed validation on purpose? | Yes—validators failing is a **quality story** (bad CSV layout, invented steps, wrong URL). |

---

## 8. Prospect objections (questions they ask you)

| # | Objection / question | Response angle |
|---|---------------------|----------------|
| 8.1 | “We already have BAs writing stories in ADO.” | This **feeds ADO-shaped outputs faster** and gives INVEST + traceability; humans still approve and push. |
| 8.2 | “AI hallucinations will get us in trouble with the SOW.” | Feature BPM mapping, scope rulebooks, and **source locators** are designed so uncited behavior is blocked or flagged—not silently “Ready.” |
| 8.3 | “Our workshop is under NDA—can we use this?” | Intake safety + no secrets in audits; runs can stop on sensitive patterns; use redacted sources or waivers per governance. |
| 8.4 | “What’s the IP—ours or yours?” | Client workshop **sources and outputs** are theirs; the **factory kit** (commands, rulebooks, agents) is the accelerators you license/deploy with services. Clarify contractually. |
| 8.5 | “Does this tie to our dev/test automation?” | MSD E2E workbook is **human-readable test design**; Playwright output is **step markdown**, not generated `.spec.ts`—integration to CI is a separate engagement. |
| 8.6 | “Why not Copilot in M365 only?” | See `docs/factory/copilot-vs-cursor-comparison.md` for positioning; emphasize **validator-gated pipeline** and **artifact lineage** in this kit. |
| 8.7 | “What if our SOW features don’t match the transcript?” | Open DQs and unmatched stories appear explicitly in mapping logs and Excel ordering—**gaps are visible**, not hidden. |

---

## 9. Commercial and engagement framing (questions for your own proposal team)

| # | Question | Notes |
|---|----------|-------|
| 9.1 | What is in Phase 1 vs Phase 2 SOW? | Phase 1: kit setup, rulebooks, one pilot workshop. Phase 2: ADO push, expand-test-coverage, evaluation methodology sign-off, Playwright execution in client sandbox (if allowed). |
| 9.2 | What client artifacts shorten time-to-value? | Clean transcript, MoM, prerequisite deck, Feature BPM, Area Paths workbook, existing ADO CSV export. |
| 9.3 | What roles need training? | Facilitator (commands), BA (review Excel/INVEST), QA (MSD workbook + optional Playwright), PM (audit + Open DQs). |
| 9.4 | How do we price it? | Tie to **workshop count**, **command depth** (stories only vs stories + tests + execution), and **assumption resolution** workshops—not per-token chat. |
| 9.5 | What success metrics can we commit to in a pilot? | **Process metrics:** validator pass, story count with sources, % mapped to Feature BPM, test-case count from approved stories—not fabricated pass rates. |

---

## 10. One-page demo script (questions to ask the room)

Use these to engage the audience during the demo:

1. **“Where do your workshop notes live today—Word, Teams, ADO—and how long until stories are backlog-ready?”**
2. **“Who signs off that a user story actually came from the workshop and not from template filler?”**
3. **“Do your test cases today trace back to a specific story and transcript moment?”**
4. **“For Dynamics CRM scenarios, would seeing UI steps generated from those test cases change your UAT planning?”**
5. **“What would you need to see in an audit file to trust this in a regulated or quality-audited program?”**

---

## 11. Quick reference — command → primary output

| Command | Primary output |
|---------|----------------|
| `/generate-user-stories-from-transcript` | User Story Excel + INVEST CSV |
| `/generate-test-cases-from-user-stories` | MSD E2E test-case workbook |
| `/expand-test-coverage` | Test-case CSV (Epic/Feature matched) |
| `/process-work-items-csv` | Work-item JSON per ADO export |
| `/evaluate-user-stories` | Comparison HTML (manual vs AI vs transcript) |
| `/generate-html-for-user-stories` | Two source-traceability HTML reports |
| `/execute-test-steps-playwright` | Playwright steps markdown (+ optional results markdown) |

**Operator map:** `.cursor/PIPELINE.md` · **When to run:** `.cursor/EXECUTION-OPTIONS.md` · **Governance:** root `.cursorrules`

---

## 12. Pre-demo self-quiz (sales rep)

Answer **yes/no** before the meeting; any **no** is a gap to align with delivery:

- [ ] I can name all **seven** commands without reading slides.
- [ ] I know the **three required inputs** for story generation (transcript, MoM, prerequisites).
- [ ] I can explain why the factory **does not write product code**.
- [ ] I know the **HeartStream CRM URL** is the only allowed Playwright target in this kit.
- [ ] I can show where **audits** and **intake artifacts** live on disk.
- [ ] I will not promise **automatic Pass** on tests or **certified** evaluation scores without method review.
- [ ] I have a plan if **intake safety** or **output-path gate** stops the live demo.

---

*Generated for internal sales enablement. Update when `.cursor/PIPELINE.md` or command contracts change.*
