# User story generation — key findings

Why the manual Customer Insights backlog and the agent workshop backlogs differ. Findings come from the manual-versus-AI comparison, checked against the manual workbook and the later agent workbooks. All three files cover the same six workshop topics. They record different kinds of requirements.

## 1. Information available to the AI

- Workshop transcript: spoken decisions, examples, and constraints from the Marketing session.
- Minutes: agreed points, and a risk list the agent turned into issues. The manual workbook has no issue rows.
- Pre-read and statement of work: six topics — analytics ingestion, research, content activation, brand campaigns, asset governance, and strategy.
- Named sources discussed in the room: commerce activity, event lead files, and customer feedback. Not a full source catalog.
- Customer-identity rules: many customer numbers per organization; no auto-merge or deletion on day one; an account opens to its contacts; the business owns data cleansing.
- Market-classification rules: a starting set of channels; finer verticals later; capture at order entry; later correction when distributor tracings arrive.
- Content practice: an approved repository is in use today; the future repository was left open and recorded as a risk.
- Consent and measurement: permission and opt-out, including privacy obligations; campaign response followed toward a sale, with a delay when the sale is through a channel partner.
- Approval split: content approval is separate from campaign approval; a commercial promotion needs an extra finance check.
- Research inputs the room described, and a working assumption that marketing users can see customer, install-base, and sales information.

## 2. Information not available to the AI

- Customer Insights configuration design: how data is mapped, loaded, monitored, and refreshed. Those rules are in the manual stories and were not closed in the transcript or minutes.
- Source inventory: owners, history, volume, refresh frequency, matching keys, and batch versus real time.
- Internal-system integration scope and controls, including reconciled record counts and visibility when a refresh fails.
- Content-build design: forms and required fields, personalization, audience-specific variations, product-launch communications, and service communications.
- Language design: how a language is chosen and previewed, and what happens when a translation is missing. The session only noted that translations can be stored.
- Reporting design: dashboards, filters, refresh schedules, and access limited by security. The session described measures, not a dashboard.
- Journey design: entry, exit, exclusions, waits, branches, and a preview-and-test step before send.
- Campaign-readiness checklist (audience, journey, schedule, and content) and monitoring of draft, active, and completed deployment. The session described who approves, not a status checklist.
- Email identity: an approved sender name on an authenticated domain. A different control from brand-license review.
- A security model that restricts who can see reports. The session assumed broad visibility for people labeled marketing.

## 3. Reasons for differences in output

- The files answer different questions. Manual file: a build backlog (configure, map, schedule, publish). Agent file: a decision backlog (the outcome the workshop stated).
- The agent omits design rules the transcript, minutes, and pre-read do not state. Manual stories include ingestion, forms, personalization, dashboards, and sender setup the meeting did not specify.
- The agent includes a decision the meeting stated even when the manual backlog has no story for it. Research planning is in both topic lists; only the agent file has stories under it.
- The same business idea is specified at different depth. A shared outcome — one customer view, consent, or campaign measurement — does not mean the same acceptance criteria.
- Open choices stay open in the agent file. The manual file treats the current content repository as in scope. The agent file records that the future tool is not chosen.
- Readiness is modeled differently. The manual file checks that a campaign is ready to launch. The agent file records an approval chain: content already approved, a marketing leader approves the send, and finance joins only for a promotion.
- Segmentation differs in shape and placement. The manual file designs reusable audiences for journeys. The agent file records the channel taxonomy and when that label is captured, under analytics rather than as a strategy-design task.
- Story grain differs. One manual ingestion need is spread across several agent outcomes. Several manual audience needs collapse into one classification outcome. One workshop example can be written more than once.
- A shared theme can still be a different control. Brand-license review is separate from sender-domain authentication. A landing-page measure is separate from a secured dashboard.
- The agent keeps unresolved items as issues. The manual file has no equivalent risk rows, so those gaps do not appear there.

## 4. Additional inputs required

- A signed source catalog: systems in scope, owners, refresh expectations, matching keys, and whether each feed is batch or real time.
- A unification decision: what may merge, what must stay separate, who cleanses data, and which internal systems must reconcile.
- A content-repository decision: whether the current repository remains, is complemented, or is replaced, and how an approved version is recognized.
- One approval model: content approval, campaign-send approval, finance approval, and any readiness checklist.
- A consent design: purposes, preference center, checks before each send, and what is kept for audit. Name the current tool if it must be integrated.
- A measurement design: results in scope, whether dashboards are required, who may open them, and how channel-partner delay is handled.
- Journey and content scope for this release: forms, personalization, language fallback, launch communications, and service communications, with the rules for each.
- Email-identity rules: approved sender, authenticated domain, and who may change them, kept separate from brand-license review.
- A visibility rule: which roles may see customer, install-base, and sales data, and which data is restricted.
- An explicit research scope: market-share reports, surveys, field notes, and internal competitive notes marked in or out, so the topic is not empty on one side and filled on the other.

## 5. Executive summary

The agent produced a workshop-decision backlog for the same six Marketing topics: outcomes the transcript and minutes support, plus open risks. It did not produce a Customer Insights configuration design.

Manual stories add build rules that were not in the AI inputs: data mapping and load design, forms and personalization, dashboards and access control, journey mechanics, language handling, and sender authentication. Those rules were available to the people who wrote the manual backlog. They were not closed decisions in the transcript, minutes, or pre-read.

Additional manual stories specify how the product should be configured, beyond what the workshop decided. Agent stories cover workshop decisions the manual backlog does not contain, especially research and several approval and data-capture rules.

Alignment improves when a future workshop supplies the section 4 decisions and design artifacts and states which items are in scope. Until then, use both files: the agent file for what was decided or left open, and the manual file for configuration work that still needs confirmation.
