---
id: PF-CI-014
kind: process_flow
title: External Analytics Data Ingestion and Unification
application: Customer Insights
origin: UpdatedProcesFlowDiagrams/Customer Insights/Process Flow Images_CI/70-External_Analytics_Data_Ingestion_Unification_updated.drawio.png
sha256: 39606df60685f1b223bff4542d512de82be8db0607dd04c4748d50ea2627e800
---

## Lanes

- Data Sources
- Customer Insights - Data
- Customer Journeys
- Analytics and Reporting
- Data Operations

## Activities

- `1` Customer Data; CRM customer master and demographics; contact, account and relationship data
- `2` Engagement Data; eCommerce and F&O orders / shipments; campaign, web and email interactions
- `3` Market and Feedback Data; external market-share and trend data; customer feedback and distributor info
- `4` Real-Time Behavioral Ingestion; only if real-time use case approved; validate and de-duplicate events
- `5` Define Sources and Requirements; approve sources, datasets and history; set refresh frequency and match keys; business and tech sign-off
- `6` Ingest and Map Data; connect source feeds to CI data model; map fields, data types and formats
- `7` Schedule Batch ingestion; set agreed batch frequency; import approved datasets only; incremental load, no duplicates
- `8` Validate Data Quality; check completeness, accuracy, duplicates; failed records go to Data Operations
- `9` Match, Deduplicate and Unify; match records to the same customer; build account to contact hierarchy
- `10` Unified Profile and Measures; calculate approved customer measures; create and refresh segments
- `11` Publish Segment; make approved audience available to the Journeys engine
- `12` Consent and Preference Check; opt-in / opt-out status checked; GDPR and privacy rules applied
- `13` Journey Entry and Campaigns; deliver tailored journeys; email first; other channels later
- `14` Track Engagement; clicks, responses and conversions; results feed back into the data
- `15` Analytics and KPI Reporting; engagement, campaign and conversion KPIs
- `16` Marketing Decisions; segment and campaign planning; optimize future journeys
- `17` Monitor Pipeline; record counts, status and refresh; cover every pipeline stage
- `18` Detect and Investigate Issues; alerts on failed or invalid records
- `19` Correct and Reprocess; fix source, reprocess and revalidate

Activities are the step labels read on this image. A branch that is not in this list is not a process-test step.
Process case folders are not written from this file until a sprint plan names the date.
