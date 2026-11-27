# User-story generation Q&A — 2026-10-17 v2

Marketing Day 03, 30 September 2026. Public workbook: `artifacts/intake/2026-10-17-v2-user-stories-from-transcript.xlsx`. Audit: `artifacts/audit/2026-10-17-generate-user-stories-from-transcript-v2.md`.

The answers below match the review of that run. Azure DevOps was not updated.

---

## 1. What backend process wrote the user stories?

The v2 stories were produced by `/generate-user-stories-from-transcript` on 17 October 2026, written under the suffix `v2`. The factory scripts did the checks and the Excel. The story text itself was assembled in `artifacts/intake/.pipeline/2026-10-17-v2-build-rows.py` from quotes taken out of the three source extracts.

### 1.1 Stop if today's files already exist

Before any public file was written, `scripts/output-path-gate.py` checked the 17 October paths. One file already existed:

`artifacts/intake/.pipeline/2026-10-17-user-stories-working.csv`

The operator chose **new**, so every output for this run uses `-v2` and that CSV was left alone. A second gate on the v2 names returned **CLEAR**.

### 1.2 Turn the three sources into plain text

| Source | Extract | Script |
|--------|---------|--------|
| `Transcript 03. Marketing - 1 - Workshop Meeting Transcript_30.09.2026.docx` | `artifacts/intake/.pipeline/2026-10-17-v2-transcript.txt` (167,338 characters) | `scripts/extract-docx-text.py` (reads `word/document.xml`) |
| `MOM_Marketing 1 - 30092026 (1).pdf` | `artifacts/intake/.pipeline/2026-10-17-v2-mom.txt` | PDF text extract (12 pages) |
| `Pre- read material - 03. D365_CE_ Day 03_Marketing 1_30092026.pptx` | `artifacts/intake/.pipeline/2026-10-17-v2-preread.txt` | Slide XML from the PowerPoint (28 slides) |

No separate prerequisite file was supplied. The pre-read was used as both the pre-read and the scope document. `CRM - Workshop Stories.xlsx` was not opened.

### 1.3 Intake safety

`scripts/intake-safety-scan.py` scanned the three text files for prompt-injection patterns and PII-shaped values. Result: **CLEAN** (exit 0). Only then was story text allowed to be written.

### 1.4 Scope knowledge base from the pre-read

`artifacts/work-items/SOW.json` already lists the six topics (`WS-CE-01` through `WS-CE-06`). The pre-read was turned into:

`artifacts/intake/2026-10-17-v2-workshop-prerequisite-knowledge-base.json`

- **6 objectives** (`OBJ-001`–`OBJ-006`), one per topic (slides 4, 8, 12, 16, 20, 24).
- **19 modules** (`MOD-001`–`MOD-019`), the process steps on slides 6, 10, 14, 18, 22, and 26 (ingest, unify, refresh, research sources, content approval, journeys, readiness, KPIs, and so on).
- **1 out-of-scope note:** the pre-read says standard Customer Insights, no customization assumed.

A module is allowed scope. It does not become a story by itself.

### 1.5 How a user story was accepted

For each SOW topic the builder only kept a need when all of these were true:

1. **The transcript states it.** `transcript_excerpt` is a real span of the normalized transcript, at least 24 characters. `scripts/workshop_prerequisite_scope.py` rejects a quote that is not in the file. The survey line `"We haven't in years"` failed that length check and was replaced with the longer sentence that includes `"Do we do customer surveys?"`.
2. **It fits a module or objective.** Each row has `prerequisite_refs` such as `MOD-001` and `OBJ-001`.
3. **Minutes are either the same need or silent.** `mom_support` is `corroborated` only when `mom_excerpt` is a real span of the minutes. If the minutes never mention it, the story is still kept and marked `silent`. Ship-to, Amazon, the 24-hour lead KPI, the dentist tracing, and the Power BI aside are silent. A minutes-only statement was not turned into a story.
4. **One need per story.** Consolidation, duplicate resolution, match keys, and profile refresh are four stories, not one paragraph.
5. **Acceptance criteria have no fixed count.** Each bullet restates an outcome in that story's excerpts. Most stories have 3 bullets. MediaValet, landing pages, consent, and the hospital/EMS segment have 4, because those excerpts stated one more outcome.
6. **The story is filed on the SOW topic its wording matches.** `scripts/sow_coverage.py` compares title and description tokens with each SOW topic name. A clear mismatch fails the run.
7. **The Microsoft Dynamics entity is from the catalog.** Almost every story is `CRM / Customer Insights / Lead to Opportunity`. The Power BI story and the 24-hour KPI story use `Record to Report`. The complaint-on-timeline story uses `Service to Resolution`. Those three triples exist in `docs/intake/msd365-business-entity-catalog.json`.

Four pre-read steps were inventoried and then left **unauthored** with reason `not_in_transcript`: standardizing metrics across sources, multi-language content, a written readiness checklist, and a separate annual-goals record. They are in `artifacts/intake/2026-10-17-v2-sow-coverage-ledger.json`, not in the Excel as user stories. The multi-language line is weaker than the other three: the pre-read extract does not state multi-language content. See section 5.

The stakeholder absence is an **Issue**, taken from the minutes, not a user story.

Description text must match `As a <role>, I need to <need>, so that <benefit>.` The first CSV check failed on rows that said "I need" without "to". Those sentences were corrected and the CSV was written again.

### 1.6 What each checker did

| Step | Script | v2 result |
|------|--------|-----------|
| Quotes, modules, minutes | `scripts/validate-user-story-workshop-scope.py` | PASS, 25 stories |
| Every SOW topic has stories or an exclusion, inventory is complete, topic affinity holds | `scripts/validate-sow-coverage.py` | PASS, 6 topics |
| Entity triple is in the catalog | `scripts/validate-user-story-business-entity-scope.py` | PASS |
| Column order, description pattern, `- ` bullets, no duplicate bullets | `scripts/ado_user_story_csv.py write` then `scripts/validate-user-story-csv.py` | PASS, 27 rows (1 workshop + 25 stories + 1 issue) |

The working CSV is internal only: `artifacts/intake/.pipeline/2026-10-17-v2-user-stories-working.csv`. Traceability fields (`transcript_excerpt`, `sow_refs`, `msd365_*`) stay on `artifacts/intake/2026-10-17-v2-user-story-rows.json`. They are not Excel columns.

### 1.7 INVEST scorecard

`artifacts/intake/2026-10-17-v2-invest-scorecard.csv` is a separate file. Each story was scored on Independent, Negotiable, Valuable, Estimable, Small, and Testable. All 25 are **Pass**. Nothing was written back into the story sheet to force a higher score.

### 1.8 Excel hierarchy

`scripts/map-user-stories-to-sow-features.py` read the working CSV and the row JSON. It did not use `epic.json` or `feature.json`. It placed each story by `sow_refs`.

The log says **25 matched, 0 unmatched**, rationale `sow_refs`. The workbook is:

`artifacts/intake/2026-10-17-v2-user-stories-from-transcript.xlsx`

Layout: Workshop, then each SOW feature (`70 - External Analytics…`, and the other five), then that feature's user stories. Feature `ID` is blank. `Annexure ID1` is the SOW minutes (70, 61, 54, 38, 58, 60). User Story `ID` is blank.

### 1.9 What did not run

- `scripts/push-user-stories-to-ado.py` was not called.
- `docs/harness/progress.md` was not updated.

The trace of titles, minutes support, and acceptance-criteria counts is in `artifacts/intake/2026-10-17-v2-transcript-story-extraction.md`.

Story counts by SOW: `WS-CE-01` 9, `WS-CE-02` 3, `WS-CE-03` 5, `WS-CE-04` 4, `WS-CE-05` 2, `WS-CE-06` 2. Minutes support: 17 corroborated, 8 silent.

---

## 2. Were all the input documents leveraged?

Yes. All four inputs were used on the v2 run. They do not have equal weight. A user story exists only when the **transcript** states the need. The other documents set scope, confirm, classify, or file that need.

| Input | Role on this run | Can it create a user story by itself? |
|-------|------------------|----------------------------------------|
| Transcript | The requirement. Every one of the 25 stories has a real transcript excerpt. | Yes. This is the only source that can. |
| Pre-read (also the prerequisite) | Scope. It produced 6 objectives and 19 modules. Each story must point at one of those. | No. Pre-read steps the transcript never states stay unauthored. |
| Minutes | Confirmation. 17 stories are `corroborated` (the minutes state the same need). 8 are `silent` (the minutes never mention it, and the story was still kept). The stakeholder-absence item is an Issue taken from the minutes, not a user story. | No. A minutes-only decision is not a user story. |
| SOW (`artifacts/work-items/SOW.json`) | Filing. Each story is placed under `WS-CE-01` through `WS-CE-06`. All six topics received stories. | No. A SOW topic title is not copied into a story. |

The Microsoft Dynamics catalog is a fifth input of a different kind. It only assigns the domain, application, and entity (mostly Lead to Opportunity). It does not add business behavior. The manual workbook `CRM - Workshop Stories.xlsx` was not an input.

---

## 3. Is the agent aligned toward one particular input?

Yes. It is aligned to the **transcript** for what the story says.

That is the contract in `docs/intake/workshop-prerequisite-scope-rulebook.yaml`: a user story requires a transcript span, a match to an in-scope objective or module, and minutes that either confirm the same need or stay silent. The pre-read is the scope authority. The minutes are a check. The SOW is the folder the story is filed in.

The 8 silent stories show the alignment in practice. Ship-to, match keys, profile refresh, Amazon, the Power BI dashboard, the 24-hour lead measure, dentist shipments, and hospital/retail overlap are in the Excel because the transcript states them, even though the minutes do not. The unauthored pre-read steps show the other side: a scope item that the transcript never states does not become a story.

---

## 4. Did this session follow every guardrail (rules and templates)?

The content guardrails held. The process guardrails did not all run.

### Followed

| Guardrail | What happened |
|-----------|----------------|
| Output-path gate | Stopped on the existing working CSV. The operator chose **new**. The `v2` names were clear before writing. |
| Intake safety | The three extracts scanned **CLEAN** before stories were written. |
| Provenance | Every story has a transcript excerpt, a scope id, and minutes marked corroborated or silent. The manual workbook was not read. |
| Scope and SOW | Knowledge base has 6 objectives and 19 modules. The coverage ledger covers all six SOW topics. Stories were not copied from SOW titles. |
| Entity catalog | Only catalog triples were used. |
| CSV and Excel | Rows went through `ado_user_story_csv.py`, then the CSV validator, then `map-user-stories-to-sow-features.py` against `SOW.json`. 25 matched, 0 unmatched. INVEST is a separate CSV. |
| Azure DevOps | Not pushed, because the operator said not to. The audit records that. |
| Reflect | The short survey quote and the "I need" wording were fixed only after the validators failed. |

### Not followed

| Guardrail | Gap |
|-----------|-----|
| Orchestration | The command routes through orchestrator-agent, then business-analyst-agent, then the specialists, then work-item-mapping-agent as separate agents. One session did every role. There is no `artifacts/audit/2026-10-17-orchestrator-agent-generate-user-stories-from-transcript.md`. |
| Extraction template | `.cursor/templates/transcript-story-extraction-template.md` requires cited-fact tables, a conflict table, a provenance table with `behavior_id`, and a full candidate backlog. `2026-10-17-v2-transcript-story-extraction.md` is a short title list. It has none of those sections. |
| Harness | Rule 10 says this command must call harness-updater. `docs/harness/progress.md` was not updated. The audit says so. |
| One pass per SOW | Topics are labeled `WS-CE-01` through `WS-CE-06`, but they were authored together, not as six separate passes. |

The knowledge base exists and has objectives, modules, and the out-of-scope note. It is thinner than `.cursor/templates/workshop-prerequisite-knowledge-base-template.md`, which also asks for terminology.

The stories are source-backed and the checkers passed. The session did not keep a fresh context per topic, did not fill the extraction template, and did not run the named agents or the harness update.

---

## 5. Which areas in the transcript or other inputs were not covered, and why?

Some areas were left out on purpose. Others were said in the meeting or the minutes and still have no story.

### 5.1 Left out because the transcript never states them

The rule is that a pre-read step becomes a story only when the transcript states that need. These three are in the pre-read and in the coverage ledger as `not_in_transcript`:

| Area | Where it is | Why there is no story |
|------|-------------|------------------------|
| Standardize common business metrics across sources | Pre-read, analytics steps | The meeting talks about bringing data together. It does not state a metric-standardization step. |
| Written campaign readiness checklist before activation | Pre-read slides on asset governance | The agenda names readiness. The discussion that was captured is approval (spreadsheet promotions, finance), not a checklist to satisfy before launch. |
| Annual or quarterly marketing goals as a planning record | Pre-read lists current strategy and annual/quarterly plans as inputs | The transcript does not ask for a separate goals record. The facilitator also closed strategy early and said that topic had already been covered in the earlier discussion. |

A fourth ledger line, "multi-language variations of the same content asset," is weaker. The transcript extract does not state it, and the pre-read extract does not either. The word "translated" in the pre-read means turning a strategy into a campaign, not a language variant. That candidate should not be treated as a missed source requirement.

The pre-read also says standard Customer Insights and no customization. That is a constraint (`OOS-001`), so it was correctly not written as a story.

### 5.2 Said in the transcript, and still not a story

These are authoring gaps. The quotes are in `artifacts/intake/.pipeline/2026-10-17-v2-transcript.txt`, and none of the 25 titles covers them.

- **Trade-show lead capture and routing.** Leads come from the organizer's capture system, are not all commercial, and the room asks whether they go back to distributors or to internal sales. Trade shows appear only as one source inside the CRM-accounts story's minutes excerpt.
- **Competitive-comparison pack.** Marketing builds the comparison table, cites user and maintenance guides, and sends it through legal and regulatory for DMR sign-off. The MediaValet story covers quality, legal, regulatory, and clinical sign-off for published images and brochures. It does not cover this internal comparison document.
- **Separate islands of research.** Factory product research and field marketing (Asia, Europe, America, trade shows, distributors) each hold information that is hard to write down and share. The research stories only cover stopping purchased market studies and planning surveys after a gap of years.
- **How a campaign is built and run.** The facilitator said they were not going to discuss how a campaign is created or executed, only what applies in Dynamics. Journey execution is one short story. Campaign construction is not.
- **Strategy and activation as its own topic.** The closing says that part was treated as already covered and the session was wrapped with about an hour left. That is why `WS-CE-06` has two stories.

GDPR is mentioned and then limited: nothing beyond industry-standard practice. Consent, the preference-center opt-out, and email acceptance are already one story. A separate GDPR build was not stated.

### 5.3 In the minutes, and not a story, because the minutes cannot create one

`MOM_Marketing 1 - 30092026 (1).pdf` records decisions the transcript stories do not carry:

- Cleanse, deduplicate, and rationalize customer and account data **before migration**. Unifying duplicates inside Customer Insights is a story. The migration-cleansing project is not.
- Capture market classification at quote or order entry, not months after shipment.
- Keep content approval and campaign approval separate, and do not repeat a full regulatory review when already-approved content is reused.
- Measure landing-page activity, click-through, conversion, and effect on sales. The Power BI story is only "read analytics trends."
- Role-based access with broad visibility for a small global marketing team.
- Email first; SMS, social, and other channels later.
- Account-level profile with drill-down to contacts.
- Assess whether Dynamics 365 should complement or replace MediaValet. The minutes say that decision is still open.
- Limited visibility of distributor end-customer sales, recorded as a risk with a mitigation, not as a user story.

The missed-stakeholder point is an Issue, which matches the minutes. It is not missing from the workbook.

### 5.4 Pre-read modules with no story pointed at them

`MOD-006` (consolidate research into trends and priorities), `MOD-011` (brand content in an external DAM), `MOD-014` (brand engagement metrics on a dashboard), and `MOD-019` (define KPIs and monitor them for later optimization) are in the knowledge base and are not referenced by any story. Analyst reports, industry research, SharePoint as a repository, and source ownership are in the pre-read the same way. They stayed out because the transcript did not state them as something to implement, or because the meeting moved past them.

---

## 6. Did context get diluted inside the session?

Yes. Context thinned out inside that session.

The transcript extract is 167,338 characters. All 25 stories were written in one pass, inside one Python file, `artifacts/intake/.pipeline/2026-10-17-v2-build-rows.py`, in a chat that had already covered the pipeline design, the manual-versus-agent gap, and the source files. The command asks for one extraction pass per SOW topic so each topic is read on its own. That separation did not happen. There is no separate cited-fact file from a transcript analyzer or a minutes analyzer. The only surviving quotes are the excerpts stored on the 25 rows.

That shows up in the story counts: 9, 3, 5, 4, 2, 2 across `WS-CE-01` through `WS-CE-06`. Later topics are thinner. Acceptance criteria were supposed to be one bullet per evidenced outcome, with no cap. Twenty-one of the twenty-five stories still have exactly three bullets. Four have four (MediaValet, emails and landing pages, consent, hospital/EMS). The "do not stop at three" instruction was only partly kept.

The validators stopped that thinning from becoming invention. A story with no real transcript span cannot pass. The pre-read steps that the transcript never states stayed unauthored. Dilution here means omitted detail, not made-up requirements.
