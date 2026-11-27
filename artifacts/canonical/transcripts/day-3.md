---
id: SRC-TR-DAY-3
kind: transcript
origin: Workshop transcript/Day 3 Transcript.docx
sha256: bba040e4420b35f5ad0ea749d63e579828014aa2eb63914c78868c383fb4a0d2
---

<!-- P0001 -->
Day 3

<!-- P0002 -->
Hi – thank you for joining!!!

<!-- P0003 -->
Co-Pilot Meeting Notes:

<!-- P0004 -->
Meeting notes

## Subscription Flows

<!-- P0006 -->
The meeting focused on completing three remaining end-to-end flows covering subscriptions and subscription variants, following substantial progress over the previous two days

<!-- P0007 -->
Anil had one hour and 45 minutes allocated for all three flows and planned to walk through the first flow in detail, then cover only the differences in the other two because the flows shared the same core process

<!-- P0008 -->
The renewal process covered three customer pathways for remote connectivity service subscriptions: automatic renewal, customer-initiated manual renewal with payment verification, and renewal through a purchase order. Each pathway was intended to renew the subscription before expiration so customers could continue using the service without interruption

<!-- P0009 -->
Meeting Planning

<!-- P0010 -->
The team planned to conduct a playback before the meeting ended to review the day’s takeaways and remaining work

## Renewal Monitoring

<!-- P0012 -->
The proposed renewal journey used business-rule-based monitoring to identify expiring or near-expiring subscriptions, notify customers by email or a future app, and initiate the renewal method selected at purchase. Automatic renewals could proceed without customer intervention, while manual renewals could use a credit card or another payment method

<!-- P0013 -->
For automatic renewal, the system was described as identifying active terms and near-expiry subscriptions through configured business rules, checking the install base’s auto-renewal status, and notifying the customer by email or app notification of the renewal date, selected renewal options, and agreed terms. The customer could cancel; otherwise, the absence of cancellation was treated as consent and the subscription was renewed for its contracted monthly, quarterly, or annual period

<!-- P0014 -->
In response to Stuart’s clarification question, Anil confirmed that customers who had not selected automatic renewal at purchase would receive a notice approximately 15 days or one month before expiration and would then decide whether to continue and complete the renewal payment

## Subscription Process Scope

<!-- P0016 -->
The workshop scope covered expiration monitoring, notification timing, renewal options and terms, customer responses, payment confirmation, synchronization of renewal orders with the ERP and order management systems, extension of the warranty or entitlement, final customer confirmation, and service-history updates

<!-- P0017 -->
The discussion expanded subscription scope to include three product types: physical hardware, services such as extended service contracts, and software. Physical-device subscriptions could include automatic renewal of pads, batteries, parts, and service

<!-- P0018 -->
The team clarified that product management could define which hardware, service, and software products were eligible for subscriptions. Hardware subscription eligibility was not supported by the current model and would require a new approach

<!-- P0019 -->
The team confirmed that the renewal flow could also support hardware auto-reorders, such as pads or batteries, when a customer agreed to a fixed schedule. Nitesh explained that the scheduled order could be triggered for fulfillment without manual intervention, with a notification or nudge informing the customer that execution was upcoming

<!-- P0020 -->
Stuart specified that customers should be able to delay their next scheduled consumable shipment by three weeks, including when responding to a shipment notification. Anil noted that this capability would be addressed as the system design was developed further

## Software Licensing

<!-- P0022 -->
Stuart proposed using the subscription system to manage Corsium software licenses sold as one-year part numbers, including license expiration and renewal, so that license-management functionality would not need to be built into the product

<!-- P0023 -->
Stuart explained that one software product already had licensing capabilities, while ECI software was currently sold under a part number and activated in the cloud without ongoing usage tracking or payment collection. Expiration and renewal were being managed manually in a spreadsheet, with customers contacted when their software was due to expire

## Equipment Financing

<!-- P0025 -->
The team discussed rental, rent-to-own, and subscription-based financing for customers that wanted to obtain devices without paying the full cost upfront or wanted to use operating expenditure rather than capital expenditure. Philips could potentially provide equipment and services directly through a managed equipment model, but financing for indirect partners would likely need to come through a separate finance organization because Philips Finance was not expected to fund the arrangements directly

<!-- P0026 -->
Historical hardware financing had used Philips Medical Capital as a third-party bank. The bank paid the business on net-30 terms and handled delinquency and other financing administration, allowing the business to avoid managing customer financing risk directly

<!-- P0027 -->
The discussion distinguished recurring rental or leasing from usage-based arrangements. Rental and lease models could recognize revenue monthly over the contract period, while usage-based models would charge according to actual device use or measurable consumption, such as hours or meter readings. The team also noted that a third-party lease provider could manage commercial terms while the manufacturer retained the asset on its books and depreciated it

<!-- P0028 -->
The proposed leasing model was considered a near-term priority, with a target to enable it within the next 9–12 months. The model could require a one-year minimum commitment followed by month-to-month payments, with revenue recognized monthly. It was intended to support use cases ranging from individual consumers paying a monthly fee for an AED and replacement pads to larger distributors in Europe

<!-- P0029 -->
The team discussed offering flexible automatic payment terms for subscription-like arrangements, including monthly, quarterly, and annual payment options. They also considered whether a third-party provider should manage contracting, payment collection, credit checks, and related terms, as is common in the printer industry, rather than requiring the internal team to operate the full consumerized payment model

## Payment Architecture

<!-- P0031 -->
The team had not decided whether payment plans, pay-as-you-go arrangements, contracting, and payment collection should be handled within the system or by a third party such as Chesapeake. Even with a third-party provider, the internal platform would still require integration to support the related processes

<!-- P0032 -->
After automatic-renewal consent, the system created a renewal order and collected payment through the agreed method, such as a credit card or ACH. The payment confirmation at this stage confirmed collection for the renewal and was distinct from the customer’s later renewal-subscription notification

<!-- P0033 -->
The team aligned on an opt-out notification model for recurring hardware shipments. Kaitie explained that customers would receive an email stating the planned shipment date and could cancel, postpone, or change it; if they took no action, the shipment would proceed automatically. Anil confirmed that the envisioned process would notify the customer and require manual intervention only to cancel, after which the renewal would proceed using the agreed payment terms and method

<!-- P0034 -->
Stuart clarified that replacement pads and batteries shipped under an existing subscription solution could have a $0 fulfillment price because the customer had already paid when the hardware was originally shipped. Parts and labor outside the customer’s entitlement would remain billable

<!-- P0035 -->
The discussion distinguished a prepaid subscription from a recurring replacement order. In a prepaid subscription, the customer paid according to the contracted solution pricing and covered included replacements; in a recurring replacement order, the customer was charged only when the part shipped, at the price applicable on that shipping date, without an upfront price commitment

<!-- P0036 -->
Stuart said the desired system should support autonomous recurring replacement orders for consumables such as batteries, using install-base information about the applicable device and part while allowing customers to agree to automatic fulfillment. The team discussed supporting both prepaid subscription pricing and pay-at-shipment recurring orders, although the preferred model had not been decided

<!-- P0037 -->
The PO renewal process was intended to support larger dealers or organizations that preferred invoicing over upfront payment and could allow commercial terms and pricing to be negotiated before the sales order was confirmed. The applicable customer and contract types were still expected to be determined during solution modeling

## Regional Rollout

<!-- P0039 -->
The leasing portal was expected to use a phased regional rollout rather than launch in every market at once. Europe was identified as the strongest current leasing market, the US as a major opportunity because of its size, and Japan as another market where subscription sales through channels such as cable television had been discussed

<!-- P0040 -->
The rollout was planned in phases, with India and Australia as the initial countries, followed by the United States and then the remaining countries; the sequencing remained subject to further decisions

<!-- P0041 -->
India’s position in the rollout sequence remained unconfirmed. The deployment approach was aligned with DHL’s plan to begin supply-chain activities in Australia because it was considered the simplest and lowest-risk market, while India’s potential distribution-center arrangement and broader day-two market sequencing were still under discussion; supply could instead be provisioned through the Netherlands or Singapore if no India distribution center was established

<!-- P0042 -->
Deployments were divided into two types: deployments requiring alignment with a DHL distribution center and deployments to legal entities without a distribution center. The latter could proceed in parallel and were generally simpler because they involved an R&D site; India had therefore been able to start early, and the UK was identified as another R&D-only deployment. Countries requiring supply-chain transition would deploy the BLM system and Dynamics alongside that transition

## Leasing Operations

<!-- P0044 -->
The discussion identified additional operational requirements for the leasing model, including in-life contract management, subscription management, payment management, and product servicing. The team also noted that product setup, payment setup, and financial setup would need alignment with the finance and inventory management teams

## Order Processing

<!-- P0046 -->
The renewal order was synchronized with the order management and ERP systems and linked to the prior sales order. The install base record was updated with the new expiration and warranty details so the completed renewal and device information remained consistent across systems

<!-- P0047 -->
Anil stated that a completed renewal would update the subscription records across systems, maintain the customer’s service access, send a renewal confirmation by email or potentially through a future app for the device associated with the serial number, and update the subscription history

<!-- P0048 -->
The manual renewal process was described as creating a subscription order after payment was received, synchronizing it with the order management system, ERP, and CRM, extending the customer’s entitlement, updating the subscription records, and sending confirmation through the agreed channel with the next due date

<!-- P0049 -->
After the sales order was approved, the standard renewal process created the renewal order, initiated entitlement renewal, and updated the subscription status and remote connectivity. Finance then generated an invoice against the sales order, the customer paid according to the agreed terms such as net 10 or net 30, and the payment was settled against the invoice before the subscription was recorded as active

## Entitlement Management

<!-- P0051 -->
Once order processing completed, the system created the entitlement, activated upgrade rights, confirmed the purchase, and updated the entitlement period and subscription status, including the next expiry or due date for a one-year renewal

## Subscription Renewal

<!-- P0053 -->
Anil explained that the non-automatic renewal flow differed from automatic renewal because the customer had to actively select the subscription and submit payment after receiving a renewal notice through email or the app. Customers could cancel, and they could also prepay several days early using a different payment method from the one originally agreed

<!-- P0054 -->
The discussion distinguished subscription renewals from service-contract renewals: both could support automatic renewal, but subscriptions generally required the customer to opt in or out, while an existing service contract could continue under its established terms without necessarily requiring a newly drafted contract

## Contract Management

<!-- P0056 -->
The team noted that Philips had historically used auto-renewal agreements for service contracts, but the renewal design still needed to account for possible price changes or renegotiation at the end of a multi-year term

<!-- P0057 -->
The team identified the BAA as a critical renewal requirement for software customers whose patient data is stored in the cloud. Because BAA terms can change frequently and by region, renewal may require sending the latest agreement, obtaining the customer's acceptance of the new terms, and collecting a formal signature such as through DocuSign rather than relying only on a checkbox. The discussion concluded that this makes the process a facilitated renewal with manual steps rather than a fully automated renewal

## Pricing Management

<!-- P0059 -->
The renewal flow might need to check the current pricing contract in the system, particularly for government customers, to determine whether the customer should receive the contracted price or whether a changed price required review before renewal

<!-- P0060 -->
Stuart explained that government customers may receive a revised contracted price in 2029, and the renewal system must store and look up the applicable future price. During renewal, it should compare the current price with the contracted price and inform the customer when the price has changed

## Purchase-Order Renewals

<!-- P0062 -->
Anilkumar introduced the purchase-order renewal flow, in which the customer submits a PO as the commercial mechanism, the PO is converted into a sales order in the ERP and CRM systems, and an invoice is raised and sent to the customer instead of collecting payment through checkout

<!-- P0063 -->
The purchase-order renewal flow allowed eligible customers—based on privileges established during contracting or renewal—to select PO billing instead of direct gateway or credit-card payment. The customer submitted a PO, which synchronized with the CRM, ERP, and order-management system and included subscription, install-base, and serial-number details; the PO was then converted into a sales order for review, validation, and approval

<!-- P0064 -->
Once payment was settled, the customer received confirmation that the subscription had been extended for the agreed period, such as one or two years, and the subscription history was updated accordingly

## Business Model Scope

<!-- P0066 -->
The participants confirmed that the workshop had covered all relevant current, future, and aspirational business revenue-model scenarios, with no additional models identified as missing

## Workshop Planning

<!-- P0068 -->
The team distinguished the current workshop’s macro-level process and scenario discussion from the next phase of workshops, which would focus on solutioning, tailoring, and detailed, microscopic process design

<!-- P0069 -->
Uttam said the solution-modeling workshops beginning 23 September would cover ERP-related areas such as fixed assets, cash and banking, taxation by region or country, and sourcing processes including purchase requisitions, purchase quotations, requests for quotation, and approval workflows. Participants were asked to bring scenarios from their respective departments

<!-- P0070 -->
Process modeling was scheduled to begin on the 23rd, with Susan’s day-by-day schedule listing the business processes to be covered. Participants were expected to review the schedule and confirm that the appropriate people or team representatives were included, while open decision areas would continue to be tracked beyond the 23rd

## Supply Chain Scope

<!-- P0072 -->
The participants confirmed that manufacturing, production, and supply-chain logistics had not been explored in detail because the current business model relied on external manufacturing and logistics providers; these areas could become relevant if the company later brought those operations in-house

## Sourcing and Bid Management

<!-- P0074 -->
The discussion identified bid management and supplier development as process areas that had not been covered in sufficient detail. The scope included supplier bids handled through sourcing as well as bids for large government contracts handled through sales

## CRM Processes

<!-- P0076 -->
The team noted that business requests were currently handled using Salesforce.com, although the discussion ended before the specific requests or future-state requirements were detailed

<!-- P0077 -->
Salesforce supported deal-support requests for customers to borrow demo units for evaluation by capturing the requested dates, product, and loan duration, after which the demo team packed and shipped the unit. It also supported contract requests routed to a contracts-team queue, where staff could manage workload, mark completed contracts, and trigger a requester notification, along with day-to-day requests for discounts, promotions, new master-data records, and grouped request tracking

## Engineering Data Management

<!-- P0079 -->
The engineering change and approval process was expected to use PTC Arena, replacing the current EDMR approach, with integration to Dynamics 365 Finance and Operations. Engineering, research and development, product data management, and product lifecycle management data were expected to remain in PTC Arena, while products affecting sales, commercial use, inventory storage, or purchasing would be handled in Dynamics 365 Finance and Operations through product information management

<!-- P0080 -->
Stuart explained that approved products released from engineering through PTC Arena would be integrated into Dynamics 365 Finance and Operations, where product and version controls would be managed. Dynamics would support stockable products, non-stockable products, services, and subscription items, including commercial rules such as whether a product could be sold in a particular country

<!-- P0081 -->
The planned replacement of EDMR was divided by capability: the product lifecycle management portion would move to PTC Arena, document management would move to Viva Document Control, quality-related processes would move to the Viva platform, and any supply-chain or commercial functions would move to Dynamics 365 Finance and Operations

<!-- P0082 -->
At deployment start, the relevant systems, including satellite systems such as Zimny, needed to be live on Arena. From that point, engineering changes for products still handled by Philips would be frozen so the transition could proceed without conflicting updates

## Compliance and Sustainability

<!-- P0084 -->
The discussion identified EHS compliance and environmental sustainability reporting as areas that had not yet been defined for the new company. Although the company would not have manufacturing operations, the participants still needed to determine whether occupational health and safety requirements applied; sustainability processes could require tracking and reporting environmental metrics to investors and the public

## Transformation Planning

<!-- P0086 -->
The transformation program's day-two priority was to replace Philips IT applications wherever they were used, while external business applications such as Salesforce or SAP would also require replacement. Processes currently supported by Excel, SharePoint, or other ad hoc tools could remain initially, but would need longer-term solutions; regulatory processing in Excel was cited as a lower-priority example after the initial transition

<!-- P0087 -->
Stuart explained that the program was prioritizing the approximately 80%–85% of operations handled through Dynamics and related USTUS platforms to preserve operational business continuity and support Eric’s three North Star goals. The remaining approximately 15%–20% depended on decisions involving other enterprise applications and ISV platforms such as PTC Arena, BTC, Viva, and Zimny, so changes in those areas needed to be communicated early to avoid rework

## Governance and Alignment

<!-- P0089 -->
The project had governance and cross-project alignment in place to coordinate decisions across platforms and workstreams. Stuart said that participants should raise any misalignment immediately, even though the program had been organized so alignment was handled through the established governance structure

<!-- P0090 -->
The operating model was expected to use the US team as the primary business-side contact for the program, with offshore IT support for Dynamics 365, Power Platform, and SharePoint. A small number of independent software vendors would also serve as primary contacts for their respective platforms, with most technology-stack discussions coordinated through the program team

## KPI Framework

<!-- P0092 -->
The team identified a need to establish measurable KPIs for each department, domain, or function in addition to the company-level North Star goals. Stuart explained that these KPIs would help the team design end-to-end processes intentionally, clarify how each process supported business outcomes, and ensure that the requirements being configured reflected departmental objectives

<!-- P0093 -->
Stuart said reporting requirements needed to be defined alongside business processes, including KPIs, personas, dashboards, automation, and AI use cases, because the reporting process had to be designed before reports could be made available from the data

## Process Design

<!-- P0095 -->
The next design discussions were expected to move from end-to-end process flows into detailed business processes and then into user journeys for the personas performing daily departmental work. Stuart noted that platform security and enablement would be configured around user-centric roles to support those journeys

<!-- P0096 -->
Stuart noted that approximately 63% of participants were bottom-up thinkers who preferred moving from detailed information to mid-level and then high-level views. The first two and a half days had intentionally used a top-down approach to establish a high-level transformation perspective, while upcoming solution and application workshops would address detailed processes, constraints, and technology choices

<!-- P0097 -->
The project methodology was described as a Microsoft-endorsed hybrid model combining waterfall and agile concepts. The team was in the foundation-building phase, with the approach intended to accommodate Dynamics CRM and ERP, Power Platform automation and AI, and other integrated platforms; the solution would use predefined platform functionality while also accounting for required customizations and coding

<!-- P0098 -->
The team identified a need for participants to understand the Dynamics 365, Dynamics CRM, Power Platform, UI, modules, functionality, and product taxonomy before the modeling workshops. The discussion also noted that a shared glossary might be needed to map product terminology to the organization’s business language

## Requirements Traceability

<!-- P0100 -->
Stuart explained that requirements needed to be traced from business outcomes, organizational KPIs, and end-user journeys down to a level that could be tested by the relevant users. Requirements would be prioritized using must-have, should-have, and could-have categories to distinguish objectives from wish-list or future enhancements

<!-- P0101 -->
The project team selected Azure DevOps as the transparency and traceability tool. Business-process requirements, user stories, decisions, assignments, and project tracking would be recorded there, allowing USG, the cards team, and other business participants to view progress, identify who made decisions, and trace the rationale behind future issues during hypercare and ongoing support

## Global Process Standardization

<!-- P0103 -->
The team was asked to prioritize globally repeatable standard processes before regional or local variations because the delivery window was short. Regional specifics for China, India, Singapore, Australia, and other markets would be collected but addressed during the respective rollout phases

<!-- P0104 -->
The team’s target was to enable the global process template by June 1, with localizations added on top during the relevant rollout phases. Process-modeling workshops would demonstrate the out-of-the-box process, identify HeartStreams concerns, and document any required deviations

<!-- P0105 -->
The global template was expected to cover approximately 90% of operations, including functions such as R&D, sales, procurement, and supply chain. The solution would first be tested in smaller markets to validate operational completeness and build confidence before broader deployment

## Solution Governance

<!-- P0107 -->
Stuart stated that system changes would be made only when required for compliance, regulatory obligations, business-revenue impact, or customer experience. Otherwise, the solution would remain as close to the standard product as possible; disagreements would be escalated to the ARB board for management decision

<!-- P0108 -->
Stuart emphasized keeping the solution simple, scalable, and as close to out-of-the-box functionality as possible because Microsoft controls the SaaS code and future features could otherwise make customized training and operational maintenance obsolete

## Automation and Reporting

<!-- P0110 -->
The team was told that process-improvement opportunities involving automation, integrations, or capabilities within the system could be evaluated for implementation. UST also planned to bring its accelerators, including potential automation for incoming-email filtering, while operational and leadership reporting requirements had not yet been explored in detail

## System Transformation

<!-- P0112 -->
Lisa asked whether the current Philips systems could be mapped to their replacement platforms so participants could understand what was changing and whether the overall number of systems would be reduced. Stuart confirmed that the mapping slide was available and explained that the program was now moving from process and people alignment into technology alignment

## Application Landscape

<!-- P0114 -->
The future application landscape was presented as a high-level view of legacy and future platforms supporting business transformation. The landscape included Viva for quality, PTC Arena for R&D and product management, Dynamics for sales, e-commerce, service, and core business functionality, Zinfi for service-partner and broader business-partner management, and SBS for EDI messaging with contract manufacturers and DHL

<!-- P0115 -->
The planned technology foundation included Dynamics 365 and Microsoft infrastructure such as Azure, Power BI, Microsoft 365, Entra ID, Power Platform, and DocuSign. Finance-related capabilities were expected to use Vertex for tax and SKG for banking, while HR was expected to use Deel as the replacement for Workday and Concur; specialized R&D tools would remain in place where required for product development

<!-- P0116 -->
The team identified Viva and PLM as key interfaces requiring further definition, while the detailed Dynamics quality plan and in-scope process identification were being developed

<!-- P0117 -->
Some functionality might require demonstrations from independent software vendors, including PTC Arena, because it did not reside in the core Dynamics solution. The team was already working with the ISVs to arrange those demonstrations

## GXP Process Scope

<!-- P0119 -->
Stuart reviewed the GXP-relevant functionality expected in the Dynamics solution, including batch release and approval, bill-of-material and material-master controls, inventory quarantine and availability status, batch and lot genealogy, approved-vendor controls, customer-service feedback and complaint processing, and potential controls triggered by customer-service chatbot interactions

## Quality Planning

<!-- P0121 -->
The team discussed creating a quality plan covering the IT and service-level agreements with Philips. The plan was expected to provide a complete list of current GXP-relevant processes, which would then be reviewed and mapped to determine the Dynamics project scope

## Implementation Methodology

<!-- P0123 -->
The project methodology was described as an iterative, agile-based software development lifecycle despite its waterfall-like structure. After completing mobilization, the team had moved into foundation build, with solution architecture planning covering the end-to-end cross-functional impacts identified during the previous 2–2.5 days

## Solution Modeling

<!-- P0125 -->
The upcoming solution-modeling phase was expected to detail business processes, user stories, and requirements at the process, form, workflow, and security levels. The team planned to use those details to configure a standard out-of-the-box solution with sample business data so participants could see and validate how the system behaved without waiting 9–12 months for a complete solution

## Custom Development

<!-- P0127 -->
Process development was reserved for business-specific capabilities that the standard platform could not support, such as custom apps, forms, workflows, or approval cycles. These changes would follow a software development lifecycle covering requirements analysis, technical design, development, and testing across multiple sprint cycles

## Testing and Validation

<!-- P0129 -->
Solution testing was expected to include process testing, system integration testing, user acceptance testing, and performance testing. The business would be heavily involved in process testing and system integration and user acceptance testing, while performance testing would primarily be handled by IT; automation tools or a process catalog would be provided to facilitate the testing activities

<!-- P0130 -->
Although India and Australia were expected to go live first, testing across the foundation build through solution deployment would primarily use US data because the United States represented the larger business. After the initial deployment was stabilized, the United States would go live, followed by the remaining countries

<!-- P0131 -->
Business owners in each respective area were expected to choose who would perform sanity testing. UST would support the selected testers, but central centers of excellence or unnamed engineering teams would not make the final determination; the business would remain in control

## Hypercare Support

<!-- P0133 -->
Hypercare was described as location-specific rather than a five-year support period. For each go-live location, a dedicated team comprising implementation professionals and the AMS support team would provide onshore and offshore support

<!-- P0134 -->
The hypercare support model was intended to let any end user report an issue directly through a low-threshold, traceable ticketing or support channel rather than routing every request through a single super user. Onshore and offshore team members would remain available during hypercare, while professional services resources would transition issues to the core L1, L2, and L3 production-support organization after stabilization

<!-- P0135 -->
Hypercare was described as covering the first three months and the last three months of the project from the UFC perspective, with the same requirements team remaining available for discussions about prior decisions and implementation details

<!-- P0136 -->
The team identified an unresolved onboarding issue for globally distributed support groups. For example, a product-support team based in Shenzhen served customers worldwide, so it was not yet clear whether the team would use the ticketing system from India’s day one; some internal processes required further analysis before a solution could be defined

## Project Governance

<!-- P0138 -->
Azure DevOps was being configured to provide project metrics and historical traceability, and the team planned to demonstrate examples and provide navigation training so participants could use the system to monitor project status and investigate the decisions behind implemented processes

<!-- P0139 -->
During the project, Azure DevOps would be used for ticketing and change requests, including during UAT. A simpler replacement for ServiceNow was expected after the project, although its name had not yet been identified

## Change Management

<!-- P0141 -->
The organizational change-management approach was planned around the Prosci methodology and its ADKAR model. Ted was identified as the lead for the organizational change-management charter, which would address adoption beyond the technology implementation

<!-- P0142 -->
The change model described adoption as an individual progression through awareness, desire, knowledge, ability, mastery, and reinforcement. Awareness-building would begin immediately at a higher program level, while later work would create the context for individual interest and desire; training would then cover both conceptual knowledge and practical skills. The project had three overlapping change challenges: establishing the divested organization, changing applications and systems, and helping individuals understand how new processes and applications would affect their roles

<!-- P0143 -->
Training was planned as close to go-live as possible because application knowledge was expected to have a two-week half-life. Participants were expected to reach conscious competence before go-live, reinforce ability during hypercare, and build mastery through use after launch; people typically needed three to seven repetitions to become comfortable and more than 20 repetitions to master an application

<!-- P0144 -->
The statement of work was expected to divide responsibilities between Heartstream and USTUS with substantial overlap. Heartstream had business and process knowledge needed for an effective change plan, while USTUS would contribute capabilities and delivery experience that Heartstream had not previously owned

<!-- P0145 -->
Heartstream’s adoption and change-management approach was described as consistent with the Prosci-based model already inherited from Philips, with additional elements such as the COM-B and influencer models. The team was also assembling regional data because sales teams and distributor partners would have different adoption needs across regions

## Partner Enablement

<!-- P0147 -->
The change approach was expected to differentiate users by impact level. High-impact users would need substantially more information and support, while low-impact users could disengage if given unnecessary detail; ISV engagement had started, with the best path still being evaluated for each of eight ISVs, whereas partner conversations had not yet started and were recognized as an add-on

## Training Strategy

<!-- P0149 -->
USTUS was expected to conduct train-the-trainer sessions, while Heartstream would need to own the training plan and provide the necessary resources. Viva was identified as the likely learning management capability, although the final tool decision had not been made

<!-- P0150 -->
The team discussed using recorded development and solution-modeling demos as training materials. The demos could be divided into manageable learning segments to show the process journey, while user involvement would progress from observation, to assisted driving, and eventually to independent operation

## Training and Validation

<!-- P0152 -->
The discussion distinguished formal training records from actual learning. Formal click-and-confirm training could document completion but might not show how a process or tool worked in practice, so the change approach needed to include both learning records and practical learning. Trainers were also expected to serve as testers, and post-go-live onboarding for new employees was identified as a separate requirement

## Integration Architecture

<!-- P0154 -->
The team identified integrations as a critical complexity because data exchange with the ITT team would require coordinated authentication, authorization, and IT-resource provisioning across multiple parties

## Data Migration

<!-- P0156 -->
The legacy Philips historical data being brought into a data lake was identified as a make-or-break dependency for the project. The data would require business-led refinement, alignment, validation, and internal approval before it could be used in future-state applications, because only the business could determine whether the data was accurate and meaningful in its operational context

## Resource Planning

<!-- P0158 -->
The team highlighted a significant business-capacity risk for data validation. The organization was operating with limited resources, including one US contract manager supporting hundreds of contracts with more than 8,000 members, and assigning people such as Vince to two or three weeks of validation would reduce their ability to perform customer-support work. The resource shortage was identified as an issue for the leadership summary and required early planning for the expected validation effort

## Workshop Delivery

<!-- P0160 -->
The next solution workshops were expected to be conducted virtually because participants were distributed across different parts of the world. The team discussed using virtual whiteboarding and other collaboration technologies to preserve meaningful business-to-business conversations, with feedback loops planned to identify where the virtual format was less effective than onsite workshops

<!-- P0161 -->
Follow-up tasks

<!-- P0162 -->


<!-- P0163 -->
Thank you again, Susan
