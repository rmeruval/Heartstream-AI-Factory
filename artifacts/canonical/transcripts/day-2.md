---
id: SRC-TR-DAY-2
kind: transcript
origin: Workshop transcript/Day 2 Transcript.docx
sha256: 061cee4ac4626c1745db6c6f3089ff756f3fa089a4ad70a8f16ca1403a53788a
---

<!-- P0001 -->
Hi Team – E2E workshop Day 2 – Co-Pilot Meeting Notes

<!-- P0002 -->
Meeting notes

## Agenda

<!-- P0004 -->
The day-two agenda was revised based on progress from the previous day. The team planned to begin with the BTC app purchase flow and software upgrade, take a break at 10:00, cover service and service-support flows from 10:15 until lunch, then review the variant B2B service-support flow for AUD and AOS. The afternoon was scheduled to include a newer product-to-production flow created the previous week, involving R&D and engineering

## Workshop Planning

<!-- P0006 -->
The closeout was planned for the end of the day, with time to address open items from earlier flows, review outcomes from the three-day session, define next steps, and transition into the process-modeling workshops. The closeout was expected to take approximately 45 minutes to one hour

<!-- P0007 -->
The following day was planned to cover the subscription flows and their variants across three flows, with approximately 80% of the discussion focused on defined processes and 20% on future-state, growth, and expansion topics

<!-- P0008 -->
The team explained that the upcoming process-modeling workshop in two weeks would build context around the implementation journey, including the project phases, business and team expectations, reasons for sequencing activities, and an overview of how the Dynamics system worked. Dynamics represented approximately 78% of the solution, so participants were expected to become familiar with its modules, navigation, and forms before engaging with architects and consultants

<!-- P0009 -->
Process-modeling workshops were scheduled to begin on September 23 with PLM for R&D and continue virtually through December 16. BPOs were reviewing the full end-to-end workshop schedule to approve resources and identify the appropriate attendees. Sessions were intended to remain under four hours, with the initial PLM and R&D workshops planned for three hours from 6:00 to 9:00 a.m. Pacific

<!-- P0010 -->
Nitesh noted that the prepared presentation and visual flows reflected the understanding available at the time but no longer fully matched the depth and direction of the discussions. The team planned to use the materials as a starting point and adapt them as the business-process-modeling workshops provided more detailed information and clarified process start and finish boundaries

<!-- P0011 -->
The participants agreed to resume after lunch at approximately 1:20 p.m. for a focused walkthrough of the remaining end-to-end service flows, with about 45 minutes available

<!-- P0012 -->
Follow-up workshops were planned for the coming weeks, with a deeper dive for each process so participants could move from the high-level blueprint into detailed mechanics, including how information such as complaint notes would be handled

<!-- P0013 -->
Stuart noted that the current process depiction was highly system-focused and needed to be assessed against the activities and responsibilities people would follow at a high level. More detailed tier-four workshops were expected to address the discrete process steps later

<!-- P0014 -->
The following day’s session was planned to cover the three remaining subscription flows and their variants. Participants were asked to arrive between 7:45 and 8:00 a.m. so the first flow could begin at 8:00 a.m. and the work could wrap up around 11:00 a.m.

<!-- P0015 -->
The team decided to move the general debrief to the following day rather than conduct it during the current closeout

## Future-State Design

<!-- P0017 -->
The team discussed future-state, end-to-end process designs, including how the solution could scale and support business growth. Decisions about the future state were expected to be made with the business and management, while deeper enhancements and optimizations were positioned for after go-live, once the global template and MVPs reached production

<!-- P0018 -->
The team presented the service capabilities as an early, partly aspirational vision for the future arts team, intended to connect the team’s discussions about business and revenue models with a scalable end-to-end solution

<!-- P0019 -->
Sangita clarified that Copernicus was being developed for the upcoming new AED platform only and would not support existing AEDs or their accessories

## Solution Demonstrations

<!-- P0021 -->
A journey video had been prepared to demonstrate the intended future state, including how the solutions could support business growth, expansion, and customers. The team had also configured an end-to-end Dynamics recording using some of the organization’s product names and existing POC work, showing screen-by-screen and form-by-form navigation through selected supply-chain or value-chain processes

<!-- P0022 -->
The team presented an early vision of the solution’s business and customer impact and noted that a detailed end-to-end demonstration would be available offline, with an expected duration of approximately 1.5 hours

## Software Upgrade

<!-- P0024 -->
The software-upgrade discussion was clarified as covering paid device software changes, such as changing the language on a device or upgrading it to Guidelines 2030. The proposed capability would enable downloading updates to AED or ALS devices through an app or another delivery method

<!-- P0025 -->
The team clarified that DF1 could not connect to external systems by design, while Intrepid could potentially support field-upgradeable software through the open-platform approach. Additional functionality, such as AD mode, could be enabled with an activation key; even when an upgrade carried no charge, the activation interaction would help capture current customer information for related activities such as marketing

<!-- P0026 -->
Pramod outlined the proposed software-upgrade flow: identify upgrade opportunities and device eligibility, notify customers about compatible paid enhancements, support selection and checkout, process the order through work-order creation and sales-order generation, create the entitlement for the relevant hardware, distribute the software, activate it on the device, and notify the customer when the order was complete

<!-- P0027 -->
The proposed Copernicus journey would begin with a notification informing a customer that their device was ready for an upgrade and explaining that purchasing the software could unlock additional features on their existing hardware; compatibility between the device and the software would need to be confirmed before purchase

<!-- P0028 -->
The future-state software-upgrade process was expected to support multiple entry points. Copernicus could initiate upgrades for devices with IoT or intelligence capabilities, while other products could begin through an upgrade opportunity identified by the business or through traditional channels such as a sales representative, distributor, upgrade part number, and purchase order. The team clarified that the Copernicus entry point was not available today and that current install-base updates remained manual

<!-- P0029 -->
Current paid software upgrades were limited to ALS products, including NIBP upgrades, while other upgrades were generally provided at no charge. The upgrade process could require sending a physical label so the device reflected its new configuration, meaning the process involved more than activating software alone

<!-- P0030 -->
Pramod explained that Copernicus orders would enter Dynamics 365 through the order management system using the same Commerce Scale Unit APIs as the B2B, B2C, and e-commerce web-shop channels. After standard order validation, the system would create a software-upgrade entitlement instead of shipping physical hardware, confirm the purchase against the relevant device, and generate a back-office work order containing the customer and target-hardware details linked to the sales order for analysis and traceability

<!-- P0031 -->
The team discussed a historical voluntary firmware-upgrade model for devices affected by the 2005 American Heart Association resuscitation-guideline change. Because the firmware could not be downloaded remotely, customers paid approximately $500–$600 for a replacement device containing the updated protocol, returned their existing device, and received the upgrade even when the original device was no longer supported or under warranty

## HeartStream Transformation

<!-- P0033 -->
The HeartStream transformation was presented as an AI-led greenfield business transformation in partnership with USTUS. The initiative was intended to establish a modern, scalable enterprise foundation supporting HeartStream’s independent-company strategy, global operations across the United States, United Kingdom, India, China, the Netherlands, Australia, Singapore, and Japan, a more resilient supply chain, and connected-care solutions. The proposed digital core used Microsoft Dynamics 365 CRM and ERP applications—including sales, customer insights, customer service, finance, supply chain, and Power Apps—extended with USTUS AI-led agents and accelerators to improve end-to-end process visibility through analytics and AI

<!-- P0034 -->
USTUS described an AI-enabled transformation in which Microsoft Copilot Studio reduced development effort, Standard Dynamics 365 CRM and ERP supported sales, customer service, supply chain, and finance, and accelerators such as Resolve IQ and AI Pro Findim added advanced AI capabilities. The target state was a connected SaaS platform integrating CRM, ERP, and the Power Platform

## Customer Journey

<!-- P0036 -->
The proposed customer journey began through a PRM portal or web storefront and diverged by buyer profile: B2C inquiries flowed into account and opportunity management, while partner and B2B RFQs were handled through CPQ and quoting. Approved quotes triggered order intake, demand forecasting, supply planning, material requirements planning, procurement, outsourced manufacturing, logistics, invoicing, revenue recognition, and real-time sales reporting

## Partner Operations

<!-- P0038 -->
The partner-enabled AED process was designed to connect co-branded campaigns, high-intent leads, deal registration, synchronized stages and pricing, automatic quote-to-sales-order conversion, incentive calculation, and sales-order synchronization to F&O through dual-write. Fulfillment then progressed through MRP, manufacturing receipt, warehouse scanning of each AED with serial and batch linkage, and fully traceable pick, pack, and shipping

<!-- P0039 -->
A fully executed contract with PTC Arena had been completed, and Stephanie represented the new PLM partner on the call. PTC Arena would participate in the first PLM and R&D workshop beginning September 23 and provide support for PLM-related topics

<!-- P0040 -->
The participants confirmed that service-provider labor, travel, and other rates were negotiated as part of the partner agreement rather than a separate service contract. Providers could invoice HeartStream for work performed on its behalf, using the agreed rates and details such as time on site, travel time, and number of devices

<!-- P0041 -->
The team discussed whether distributors normally approved warranty eligibility and concluded that distributors would make the initial determination because they owned the installed inventory and accessed their own systems. Heartstream would need sufficient confidence in that determination because distributors could otherwise classify inappropriate requests as warranty claims; the distributor’s initial approval would not by itself authorize a replacement, which would depend on further complaint investigation and service-provider coordination

<!-- P0042 -->
Konner explained that partners currently returned or replaced parts without consistently providing the rationale upfront, which forced the team to contact regional partners and exchange additional information to determine why the part had been ordered. Praharsha agreed that capturing the reason at the beginning would improve the process

<!-- P0043 -->
The participants discussed using the value of the part and service involved as a possible threshold for additional requirements. Stuart emphasized that compliance needs should determine when more information was mandatory, while routine cases should remain simple and should not require excessive details such as tool counts or calibration data unless those details were relevant to the compliance obligation

<!-- P0044 -->
For direct sales in countries with local partners, including the United Kingdom and France, HeartStream needed a clear way to link the sale to the responsible partner and communicate who would provide support. The AD web shops were available only in the United Kingdom and France at this stage, although additional web shops could be added later

## Field Service

<!-- P0046 -->
Once an AED was mounted, it transitioned from a shipped unit in F&O to a live customer asset in Dynamics 365 Field Service. Technicians could scan the unique serial number to register the installed base, while service histories, real-time location data, guided resolution workflows, events, updates, and incident management supported proactive field service

<!-- P0047 -->
The proposed HeartStream service model created a digital twin for each device, recording its precise location, warranty status, and journey start date. Dynamics 365 used preset maintenance schedules to generate service events for routine pad replacements and battery swaps, then dispatched the appropriate technician with required parts synchronized from F&O inventory

<!-- P0048 -->
When a HeartStream device developed an issue during patient use, the system immediately triggered a critical service event and notified the QMS integrated with Dynamics 365. Technicians then performed a post-event inspection, recording ECG data downloads and physical checks in the asset’s permanent history to support regulatory compliance and provide B2B customers with a complete installed-base history

<!-- P0049 -->
The team said the global service process needed to support both direct and indirect operating models. The indirect model required collaboration with service providers for original-manufacturer warranty support and reverse logistics, while the direct model required ASP work orders and access to Heartstream systems so service activity and installed-base updates could be recorded in real time

<!-- P0050 -->
Mark clarified that HeartStream would not have sufficient CRM resources to create individual work orders. Instead, service partners were expected to raise work orders in their own systems and report completion against the provided device list, while the team continued discussing how partner-submitted service records and evidence should connect to HeartStream’s case or work-order records

<!-- P0051 -->
The participants began clarifying whether Dynamics 365 Field Service licensing and functionality were available for the proposed process. The discussion noted that the current scenario did not necessarily involve a Heartstream field technician, so the need for a field-service module depended on how partner-performed service work would be represented and managed

## App Purchase

<!-- P0053 -->
The B2C app-purchase journey was introduced as an experience in which HeartStream interacted directly with the end customer, regardless of whether the underlying hardware had originally been purchased through a B2C or B2B channel. The journey began when the customer opened the app, which would provide product recommendations

<!-- P0054 -->
The app-purchase flow was described as using the customer’s purchase history and product lifecycle to recommend supplemental or relevant products. For example, when a purchased device’s battery was nearing the end of its lifecycle, the app could notify the customer and prompt them to purchase a replacement. The discussion focused on purchasing products or services through the app, while software-upgrade fulfillment was identified as a separate topic requiring different handling

<!-- P0055 -->
Copernicus was identified as a mobile app under development and had not yet launched. The participants could not locate it in the App Store or Google Play Store, and its primary use, device integration, and availability on phones or tablets—including iOS and Android compatibility—remained to be clarified

<!-- P0056 -->
The proposed Copernicus app was intended to proactively notify customers when batteries or other supplemental products were needed for their hardware to function properly. Its scope included app notifications, product purchase, shopping cart, checkout, order management, and order processing, while the detailed steps from product purchase through order processing had already been covered in the prior session

<!-- P0057 -->
Pramod described the proposed customer journey: the app would monitor the purchased hardware, determine when a pad or battery needed replacement, and notify the customer in advance—for example, warning that a battery might run out within two weeks when the expected battery lead time was seven days. The notification would display the compatible part number and product image, after which the customer could select Buy Now, review the replacement or alternate products in the in-app cart, enter delivery details, and complete payment

## App Access and Timeline

<!-- P0059 -->
The Copernicus app was discussed as a future-state capability with an anticipated first launch roughly 18 to 24 months away, while prototyping and development were expected to occur over the next 9 to 12 months. No early-adopter program was planned; for security reasons, access would be limited to authorized users who had an AED in their possession, and the team noted the importance of maintaining an authorized person associated with the device if the original user left the organization

## App Integration

<!-- P0061 -->
The participants clarified that in-app purchasing did not need to be commercially available at the product launch because customers would not need replacement pads or batteries for several years, but the underlying integration needed to be addressed during development. Sangita explained that the mobile app, cloud infrastructure, current system, and proposed new system should support the integration from the outset

<!-- P0062 -->
The participants identified integration touchpoints as a critical planning consideration so the app could evolve without delaying the product launch or requiring the in-app purchase capability to be completed immediately

<!-- P0063 -->
Pramod explained that after a customer completed payment in the app or e-commerce channel, the order management system would automatically create the order and return an acknowledgement with the order details to the application. Orders from the app would use the Commerce Scale Unit and follow the same path as B2B and B2C web-store orders. Retail operations would then synchronize and validate orders through automated batch processes, create the sales order in the supply chain, and use the same fulfillment process described previously

<!-- P0064 -->
Stuart said the in-app purchase experience should function as another front end to the existing web shop, using the same customer experience and storing the same information in the back end. The platform could support this approach, but the required business functions and use cases still needed to be defined

<!-- P0065 -->
Sangita noted that the app was still under development and that the program’s confidentiality and roadmap restrictions made it important to identify mandatory requirements and future interfaces upfront. Stuart said the integration requirements could be addressed in collaboration with Sangita, potentially as part of day two

## Payment Integration

<!-- P0067 -->
The preferred payment approach was to use the ADN payment connector for in-app purchases because the e-commerce platform would also use ADN, creating a consistent payment system across the app and e-commerce experience. Other supported payment methods could also be accepted

## Supply Chain

<!-- P0069 -->
The participants clarified that the same supply-chain processes would support direct and indirect sales, with CRM, ERP, DHL, and outsourced manufacturing systems connected through a common back end. Copernicus would provide an entry point for orders, while the direct-sales and web-store channels would continue to use a consistent back-end experience

<!-- P0070 -->
The participants confirmed that service providers purchased parts through the organization rather than directly from the part manufacturers, with supply continuing through third-party contract manufacturers. They also discussed whether parts needed for complex upgrades would be purchased and positioned through DHL or another third-party provider to establish appropriate stocking levels; the fulfillment model remained to be clarified

<!-- P0071 -->
The current spare-parts process used a service forecast to define required inventory. SPS received spare-part requests from ServiceMax, fulfilled them from its stock, and replenished inventory by placing orders with the organization; partners supporting ALS customers followed the same process by submitting spare-part forms to the spare-parts team. In the future DHL model, DHL was expected to place bulk spare-part orders directly with the organization to replenish its stock

<!-- P0072 -->
The proposed spare-part flow could automatically create a shopping-cart request from a service case, populate the required part, and send the cart to the reseller for review and ordering without requiring another team to process the request. The flow would need to account for contract entitlements so the part could be identified as chargeable or covered

<!-- P0073 -->
The team said the future spare-parts process needed separate handling for service tickets and stock replenishment. A service case could generate a spare-part order request for an incident, while routine inventory replenishment should not create a customer-service ticket

<!-- P0074 -->
Stuart explained that fulfillment was determined by the order-number type rather than by a separate complaint process. A commercial order number such as 989 or 867122 was treated as a new order and routed to the factory, which provided the return authorization and shipping instructions; a 453 spare-part number was routed to DHL or SPS for fulfillment

<!-- P0075 -->
After the spare-parts sales order was created, ERP sent an inventory or fulfillment request through the 4PL process. Inventory availability was checked, the required parts were allocated and reserved, and the order was released for pick, pack, and shipment. Tracking and shipment status synchronized back to ERP and near real time to CRM

<!-- P0076 -->
For contract manufacturers, Dynamics 365 was not expected to manage production orders or work-in-process activities. Its scope was limited to commercial information such as the approved BOM SKU, product master, product variant, and associated attributes used for purchase orders, sales orders, inventory orders, logistics, and shipment through DHL; direct EBOM or MBOM collaboration could instead use PTC Arena, SharePoint, or other partner capabilities

<!-- P0077 -->
The future process was expected to allow a regulatory or engineering change to apply the new version to orders from a defined point onward, while preserving the ability to manage exceptions. Because orders might not follow FIFO, the participants questioned whether supply-chain users could manually intervene to allocate an urgent order to the appropriate version and reassign existing demand when inventory or business priorities required it

<!-- P0078 -->
The system was described as supporting dual manufacturing for the same SKU across two contract manufacturers in different countries. Planning parameters could allocate demand between vendors—for example, 75% to one contract manufacturer and 25% to another—and MRP would automatically distribute planned orders and create the corresponding purchase orders

<!-- P0079 -->
The product master was expected to support multiple preferred vendors and their allocation rules. Contract manufacturers could provide finished goods against purchase or production orders through separate warehouse locations, allowing Dynamics 365 to track inventory availability and distinguish the sources while maintaining the same product identity

<!-- P0080 -->
The participants favored having DHL perform contract bundling when it already stocked the component parts. Using another provider would require maintaining the same inventory in an additional location, whereas DHL could pick and pack the requested combination without increasing HeartStream’s inventory exposure and could support additional cross-bundle revenue streams

<!-- P0081 -->
The participants discussed consolidating multiple accessory shipments into a single box to avoid orders arriving from different locations and on different days. DHL could perform pick-and-pack fulfillment for order-specific combinations when it already held the component inventory, while a pre-boxed bundle could be shipped as a single SKU at an additional cost. A PHL fulfilled-by-manufacturer model was also described as a potential option for picking, packing, and shipping

## Customer Service

<!-- P0083 -->
In response to a question about recording customer interactions with an AI chatbot in the app, the participants distinguished between sales and customer-service chatbots because they would use different knowledge bases. They indicated that recording those interactions could be supported, while order retrieval was available out of the box; the broader chatbot capability and its current availability were not yet confirmed

<!-- P0084 -->
Stuart explained that standard CRM chatbot options were available for sales and customer service, but scenario-specific capabilities would require configuring, developing, and training the chatbot with the relevant knowledge bases. The platform supported AI, ML, and LLM capabilities, but the business needed to define the required function for each use case

<!-- P0085 -->
The participants discussed integrating Alan’s product-recommendation chatbot with the broader chatbot approach. For customer service, chatbot interactions involving quality issues, adverse events, or similar concerns were expected to escalate to a person for triage, with a preference for escalating more cases rather than risking missed reports

<!-- P0086 -->
The proposed upgrade-service journey was designed to connect customer service with the system, ERP, and procurement teams so customer tickets could communicate status and expectations back to customers through email, phone, or a self-service portal. Standard timelines could be configured to reduce manual intervention, while product type, lead time, and cross-functional dependencies would determine the final workflow

<!-- P0087 -->
Customer support or the service provider could serve as the entry point for a replacement order, refurbishment order, or service request. The service-agent process would control the subsequent responsibilities and handoffs across the customer, Heartstream, and service provider

<!-- P0088 -->
The proposed day-one Dynamics process needed to let a customer-service representative identify a device from an email or phone interaction, retrieve its installed-base record, and verify the applicable warranty and service entitlements. For direct sales, the system would create an ASP work order; for indirect sales, it would support service-provider authorization, warranty coordination, and reverse-logistics activities involving providers such as DHL

<!-- P0089 -->
The team clarified that indirect partners effectively operated as the customer service function for their customers. Partners received customer calls, entered the partner ERP system, and were expected to log complaints in Heartstream’s complaint portal so the cases entered the Heartstream system

<!-- P0090 -->
The participants defined the future-state service-entry model in which partners would use the HeartStream web portal as the single place to create service cases and complaints. Cases would synchronize into Dynamics 365 CRM to provide global visibility of incident types, response expectations, authorized actions, and next steps, which would then be communicated back to the partner through the service portal

<!-- P0091 -->
The proposed day-two process would allow service partners to create cases through the service portal, synchronize them into Dynamics 365 and the case-management solution, and route complaint-related cases into Viva for the complaints process. The model was intended to replace the current ServiceMax-style flow with a connected loop in which partners could see required actions and HeartStream could track the case through resolution

<!-- P0092 -->
The proposed complaint flow would allow customers and partners to raise cases through Zimny rather than sending email directly. The complaint record would be created automatically, the related case would enter Dynamics 365 for pickup by a product support engineer, and the complaint would also be routed to the complaints system for centralized visibility and tracking

<!-- P0093 -->
Stuart described a centralized Dynamics processing function for feedback from service cases, email, website forms, and other channels. AI-supported triage would classify each submission—for example, as a spare-part request, third-line support request, compliment, or sales opportunity—and route it to the appropriate process, including creation of a Dynamics service case and notification of the quality platform where required

<!-- P0094 -->
The B2C support flow was expected to follow the same overall process as other service cases, with the web store sending incidents directly to the CRM and the existing compliance team reviewing them. Because Zimny would not be involved, incident-progress communications would be sent back to the web store

<!-- P0095 -->
Service providers supporting direct or web-store customers would need credentials in Zimny to create and correspond on service incidents. The subsequent process was expected to remain consistent with indirect support, with partners handling Tier 1 and Tier 2 queries in their own systems, forwarding relevant feedback to Heartstream, and escalating cases to the complaints function or Tier 3 engineering when additional support was required

<!-- P0096 -->
The proposed entry point for customer and partner support was a chatbot or feedback portal that could answer order-management and tracking questions, capture feedback, and create the appropriate case or complaint record for triage

<!-- P0097 -->
Stuart proposed eliminating functional inboxes as external and internal service-entry points, with all requests routed through a centralized case-management system. Customers or partners who emailed a functional address would receive a response directing them to the appropriate case-submission link, while internal requests would also be handled through tracking tickets with explicit assignment and notifications

<!-- P0098 -->
The participants identified standard operating procedures and knowledge-base content as necessary complements to system automation. The SOPs would define the steps and sequence for each incident type, while knowledge-base articles would guide support representatives through the required actions. Supply-chain and procurement activities could run in parallel, but their progress and ownership still needed to be reflected on the associated support case

<!-- P0099 -->
The team noted that triage questions should be asked while the customer was still engaged, such as whether a patient was involved, while avoiding an overly burdensome intake experience. Capturing key information at the initial interaction was important because the customer might not reestablish contact after submitting feedback

<!-- P0100 -->
The participants identified an unresolved case-closure gap for FCOs raised through the Zimny complaints portal. Although the complaint case remained open in the system, service providers currently maintained their own service records and provided evidence separately because HeartStream did not yet have a field-service work-order solution

<!-- P0101 -->
The proposed future-state approach was to create Dynamics CRM work orders for the affected serial numbers, expose those work orders to service partners through Zimny, and allow partners to complete them there. HeartStream would retain responsibility for reviewing the completion evidence and closing the associated case after confirming that the work had been performed

<!-- P0102 -->
Stuart clarified that the B2C web-store support flow did not involve a service partner or a separate phone-support path. A consumer would submit a defective-product case through the web store, the request would be sent directly to Dynamics 365, and a customer-service representative would investigate it before engaging a service partner if the same downstream process required one

<!-- P0103 -->
For B2C AED purchases, customers would initially raise cases through the web store, after which investigation and service intervention would be routed through a service partner. In the United States, SBE currently triaged cases and routed them to the Philips hotline; the 1-800-263-3342 number was expected to remain in use for the United States and Canada but would be handled by a vendor rather than Philips and would also support order-status and Tempus inquiries

<!-- P0104 -->
Because Philips-branded AED customers might call Philips when they did not know where to seek support, Philips had agreements to transfer those calls to the appropriate service partner. Stuart also said HeartStream was working toward owning the 3343 phone number and would eventually need to own the China number printed on every HeartStream device, with a phone provider supporting those numbers

<!-- P0105 -->
The proposed phone-routing model would use a single number with menu options that directed U.S. calls to Quest and Canadian calls to MTC. The participants noted that creating country-specific options for every European or global market would be impractical because the list could extend across hundreds of countries

<!-- P0106 -->
The preferred future chatbot approach was a Copilot voice chatbot rather than standard web chat. It could answer customer-support and sales questions, use a customer-360 view, and either provide the contracted service partner’s telephone number when it could not proceed or create a service ticket containing the customer’s details for follow-up

<!-- P0107 -->
The discussion clarified that “voice” referred to phone-based support rather than normal web chat. Phone support would require purchasing voice licenses, while the preferred approach for routine AED issues was web chat

<!-- P0108 -->
The participants proposed using the chat experience to handle basic troubleshooting for routine alerts such as low batteries, out-of-temperature conditions, and pads requiring replacement. This approach was intended to filter out the high volume of time-consuming service calls before a CRM case was created, while cases requiring service-team intervention would continue through the existing CRM process

## Install Base Management

<!-- P0110 -->
Stuart explained that upgrade traceability would be maintained through the Dynamics install-base record for each shipped device, including its unique serial number and first-ship location. The record would have relationships to purchase orders, sales orders, and customer-support tickets

<!-- P0111 -->
Stuart said customer-service representatives and technicians would be able to validate an installed device through either the customer’s reference order number or the device number, allowing them to view the related information in Dynamics during customer-service interactions

<!-- P0112 -->
The install-base model was described as a dynamic record connected to forward and reverse logistics, batch and serial-number traceability, FDA recall scenarios, and relationships across all device-related activities rather than as a standalone repository. For device lifecycle management, the system was expected to let customer-service teams query a serial number to determine what happened to the device, verify its warranty, and identify whether it was an older or portable version

<!-- P0113 -->
The team identified device-location updates as a required part of the upgrade and resale process because devices could move from their original shipping locations. Regulatory and service requirements meant the organization needed to know the current device location before authorizing direct or indirect service, including service performed by a partner

<!-- P0114 -->
Stuart explained that third-party service providers and partners needed an appropriate ability to update device ID records and locations when devices changed hands or locations. The requirement was tied to a prior consent decree and regulatory traceability obligations, with the applicable responsibility differing between indirect partner service, direct sales, and direct or ASP models

<!-- P0115 -->
The discussion clarified that the FDA requirement was for the manufacturer to maintain device-location tracking or have access to the information within 24 hours. In the current indirect-sales model, distribution and service partners maintained the installed-base information, while Heartstream retained the as-shipped location and relied on contractual partner obligations to provide the current location. Participants noted that partner agreements could require information within shorter periods, but the stated operational process could take 3–10 working days after an FDA report

<!-- P0116 -->
The team distinguished the future direct-sales requirement from the partner-sales model. For directly sold devices, particularly in North America, Heartstream would be responsible for maintaining the live installed-base location in its own systems and would need the correct location before servicing a serial number

<!-- P0117 -->
The current Dynamics install-base records contained only top-level devices, including their serial numbers; batteries, accessories, supplies, software versions, and other component-level attributes were not recorded. The participants identified complete installed-base records as a future-state goal because warranty validation currently depended on customer statements and because service providers needed access to device attributes such as software keys and location before a service ticket journey could begin

<!-- P0118 -->
The team clarified that warranty eligibility could be determined directly for devices because they were tracked in the installed base, but accessories could not currently be validated in the same way. Accessories such as batteries and pads had lock codes captured during shipment, but that information did not flow through the full downstream process, so warranty checks often depended on dates or customer-provided information

<!-- P0119 -->
The participants said Copernicus could provide better visibility into the actual start of use because customers would need to set up the device through the app. That setup date could support an eight-year ALS warranty measured from customer activation and reduce reliance on the current six-month buffer, which existed because the organization could not see how long distributors took to deliver devices to end customers

<!-- P0120 -->
The team clarified that an upgrade order created a new part number and replacement device, with the replacement inheriting the original device’s warranty status. If the original device had no remaining warranty, the replacement would also have no warranty, making a new-device purchase more appropriate in some cases. Upgrade orders were treated as non-discountable

<!-- P0121 -->
Anil summarized that return records were linked to the original sales order and part number, with end-to-end traceability of the replaced part and the replacement serial number across the CRM and ERP systems

## Upgrade Opportunities

<!-- P0123 -->
The software-upgrade scenario was reframed as a broader product-upgrade journey covering software, hardware, functionality, and monitor or ALS upgrades. The proposed paths included Copernicus software or hardware upgrades, data analysis for older devices, and enablement of the sales team’s end-to-end upgrade and cross-sell journey

<!-- P0124 -->
The discussion identified several upgrade entry points that needed to be represented, including Copernicus software and hardware, legacy-device data intelligence, functionality upgrades, and the IB software-upgrade request raised in chat

<!-- P0125 -->
The team clarified that the upgrade journey needed to cover software and hardware changes, functionality upgrades, and monitor or ALS upgrades. The process also needed to record the resulting device changes in the system, including cases where an upgrade was sold directly or delivered through a partner

## Upgrade Fulfillment

<!-- P0127 -->
The upgrade process could require physical delivery of labels or other materials in addition to sending a code electronically. Customers or service partners would relabel the product on site, while a hardware upgrade could involve adding a remote-connectivity module that either a service engineer or the customer could install

<!-- P0128 -->
Stuart asked the team to treat the existing software flow diagram as a reusable structure for the three or four upgrade scenarios discussed, adding subpaths and distinguishing options such as monitoring for upgrades from performing an update. The next discussion was intended to map how the system would support the complete operational journey end to end

<!-- P0129 -->
After the entitlement was created and associated with both the customer and device in the CRM system, the related order or work order would be activated for distribution. The back-office application would then push the upgrade to the Copernicus app, which would be linked to the hardware and deliver the software over the air through Bluetooth

<!-- P0130 -->
The team distinguished between Copernicus-enabled upgrades that customers could perform themselves and upgrades delegated to a service provider when customers could not complete the hardware work, such as connecting a component through a USB port. The existing customer-service and reverse-logistics flow was expected to cover these options, with additional steps added if gaps were identified

<!-- P0131 -->
The team planned to test and validate the requested upgrade capabilities against the standard product beginning September 23. Where standard functionality was unavailable, the participants would determine whether to use manual workarounds, automation, or a combination of both

<!-- P0132 -->
The participants said the core supply-chain system should work consistently for end products, paid parts, and consumables, but upgrades could require the order to split into separate fulfillment paths. One portion could be directed to Heartstream for parts management while another portion went to a third-party provider performing the upgrade

<!-- P0133 -->
The team distinguished three service journeys: a net-new device journey, an install-base journey, and a guidelines-update journey. Physical logistics would remain relevant for current devices, while future devices were expected to support over-the-air updates

## Service Provider Operations

<!-- P0135 -->
For non-connected-device upgrades performed by a service provider, the proposed process needed to identify the provider as the executor, trigger a work order, capture confirmation of when the upgrade was completed, and support customer logistics such as providing and retrieving a loaner while the clinical device was out of service. The discussion also noted that reverse logistics and cross-charging between HeartStream and service providers would need to cover these scenarios

<!-- P0136 -->
For monitor upgrades performed by a third-party service provider, the organization could provide an expected delivery date for replacement parts, such as a board shipping within two or three weeks, but the completion time for the provider’s work required coordination with Dave’s team and the service partners’ existing commitment SLAs

<!-- P0137 -->
The team distinguished an authorized service partner from an ASP. An ASP delivered service as an extension of Heartstream and accessed Heartstream systems such as ServiceMax, while an indirect service partner delivered service under their own company and remained responsible for their own service contract obligations. Heartstream remained responsible for manufacturer warranty obligations, which still flowed through the partner

<!-- P0138 -->
The service process was expected to define clear boundaries between manufacturer obligations and service-provider responsibilities. Partners would remain accountable for extended warranties they sold, while the supply chain would provide complementary support; visibility into devices originally sold through the indirect channel was needed to protect Heartstream’s service and revenue interests without creating obligations beyond the agreed support model

<!-- P0139 -->
The proposed indirect-service path was intended to create an A1 case, link all affected products by supplier, notify the supplier of the required service, and require completion evidence before the case was resolved. Supplier invoices would reference the authorized case so Finance could trace the service performed, approval, and related contract obligation

<!-- P0140 -->
The team stated that field work orders should provide service partners with all available information before execution so they would not need to reconstruct what had happened. The envisioned partner system would maintain the work-order details and return the completed corrective-action status to Heartstream

## Financial Operations

<!-- P0142 -->
The team discussed unresolved financial implications for replacement, refurbishment, and service-provider transactions, including write-offs and accounts-payable obligations between service providers and the customer. The operational process could depend on the outcome of a later discussion with XJ about how those financial obligations would trigger operational changes

<!-- P0143 -->
The discussion identified a need for a partner claims process so service providers could submit claims to HeartStream for work performed for HeartStream customers and support reconciliation between the contracted rates, purchase obligations, and supplier invoices

<!-- P0144 -->
The current reimbursement process required a partner to provide a completion statement, after which HeartStream raised a purchase order and followed the approval and payment workflow. The preferred future state was an automated claim process in which a partner submitted the claim through the service system and a service manager reviewed and approved it without manually creating a purchase order

<!-- P0145 -->
Claim-submission frequency was expected to depend on each partner contract, with some partners requesting monthly payment and others using a three-month or another agreed payment cycle

<!-- P0146 -->
The team clarified that FCO financial processing would remain separate from service-case processing. Service completion and case closure would be tracked through the service workflow, while partner reimbursement would continue through a purchase-order process; the exact linkage between a one-off service case and its financial transaction still required further definition

<!-- P0147 -->
The participants clarified that returned devices and parts became Heartstream assets from an asset-management perspective after an exchange, even when they had no functional or financial value. The FA Lab tracked all received items and their analysis outcomes in separate trackers, but items returning through the lab were not repaired or returned to service and ultimately were scrapped

<!-- P0148 -->
The participants said the return flow depended on clarifying financial responsibility, including whether a contract manufacturer or Heartstream would pay for replacement, scrap, and root-cause analysis. Praharsha noted that analysis data needed to flow back into complaint records to close the loop

<!-- P0149 -->
The team discussed unresolved financial responsibility for early-life failures. A Young Life designation could theoretically charge the contract manufacturer for replacement, scrap, and analysis costs, but the appropriate treatment remained unclear when the failure was a battery issue or when a returned device had no fault found

## Regulatory Compliance

<!-- P0151 -->
The team captured an unanswered regulatory question about installed-base maintenance for IB payments and noted that Tammy’s response had been copied into the questions for the offshore team to review. The issue remained a parking-lot item because the specific regulatory requirements had not yet been resolved

<!-- P0152 -->
Stuart explained that incomplete accessory traceability had expanded the scope of past field corrective actions. For an FCO involving pads, the team could identify only the shipment date range rather than the specific customers who received affected pads, requiring replacement for everyone who received them during a two-month period. The longer-term direction was to determine which products required traceability and ensure the system captured that information automatically

<!-- P0153 -->
The participants explained that a complaint was any feedback that could indicate a concern with the behavior of a Class 3 medical device, including feedback that might initially appear to be general praise or a non-complaint. A global complaints team would determine whether feedback qualified as a complaint, categorize it, aggregate and track trends quarterly, and identify whether product action was required for recurring issues such as battery problems

<!-- P0154 -->
The participants confirmed that TrackWise would be replaced by VFI in the future-state solution

<!-- P0155 -->
The participants discussed using incident types and feedback-content analysis to determine which cases should trigger Viva or QMS processing. Because feedback could be entered as general feedback despite describing a serious issue, automated logic would need to analyze the content, while the complaints team would retain responsibility for deciding whether a submission qualified as a complaint and escalating it when appropriate

<!-- P0156 -->
For field corrective orders and recalls, partners were expected to submit evidence of completed work, including the affected serial numbers, work performed, time taken, and claimed amount. HeartStream would review the claim against the expected work and contracted rates, then approve or reject it; the evidence would also support closing the corrective action and confirming that all affected devices had been addressed

<!-- P0157 -->
The current indirect FCO process created a work order for each customer device requiring corrective action in countries that had not transitioned to the indirect model, such as the United States. The responsible service provider completed the work, closed the service record with evidence, and submitted an invoice based on pre-negotiated rates through the offline purchasing process

<!-- P0158 -->
Hussein explained that FCO tracking needed to preserve empirical completion evidence, reduce human errors, and capture labor hours and costs. For an FCO involving approximately 90,000 devices, maintaining a separate completion form for every device was not manageable, so the team considered grouping devices under a partner-level case, such as one case for 100 devices, while retaining evidence for all completed work in the platform

<!-- P0159 -->
The participants agreed that partners could manage FCO service activity through a single case per partner or location, with multiple affected devices grouped under that case instead of creating one work order per device. Partners would provide completion evidence for all assigned devices, including the number of hours worked, while Heartstream would use the record to track completion and cost

<!-- P0160 -->
The regulatory system of record for grouped FCO work orders and completion evidence was expected to be within Dynamics 365 so Heartstream could retain traceability and produce the monthly completion reports required by the FDA. Partners would provide proof before Heartstream closed the corresponding FCO ticket, while individual service records could remain in the partner’s system and be supplied when requested by a regulator

<!-- P0161 -->
The team distinguished routine service from recall activity by using the affected-unit list to identify devices associated with an FCO or recall. The participants said the case should be identified as a recall upfront, with the specific list providing the basis for determining which devices required corrective action

<!-- P0162 -->
The complaint workflow was expected to record the CAPA trigger as a case-management step when the complaint required a quality-system change. The complaints team would initiate the CAPA request, and the downstream CAPA process would continue in the quality-management system while the originating case remained independently managed

<!-- P0163 -->
The participants clarified that devices or parts associated with a patient-safety event were retained by the FA Lab for five years before scrapping, while items not associated with such an event were retained for one year. The discussion identified a gap because the partner-repair process did not currently trigger a hold period before an affected device was returned, although the FA Lab always received the defective part and therefore did not necessarily need the partner process to be delayed

<!-- P0164 -->
The FA Lab maintained records of what it received, the analysis performed, and the outcome because those records supported compliance closure. The discussion distinguished this operational tracking from inventory management: although the items occupied physical space and had quantifiable quantities, they were treated as scrap and were not maintained in the RPI inventory system

<!-- P0165 -->
The participants discussed that returned parts were retained for legal and complaint-analysis purposes but were treated as scrapped inventory after evaluation, rather than as reusable stock. The discussion distinguished this handling from the SAP tracking used when parts were checked in at the return site

<!-- P0166 -->
Stuart cautioned against making the return and replacement process unnecessarily complex for relatively low-value items such as $100–$200 boards. He supported requiring additional information when it was needed for compliance, with the rationale flowing to Viva so complaint investigators could understand the failure context, while relying on partner trust and existing audits of calibration and service records for lower-risk transactions

<!-- P0167 -->
The team confirmed that bundling the separately labeled AED, cabinet, and other components into a larger shipping carton was not expected to create an additional regulatory issue because each component retained its own label and serial number. Dangerous-goods and other packaging specifications would continue to come from engineering, while the commercial packaging and selling approach would be handled separately

## Service Model

<!-- P0169 -->
The participants noted that Heartstream’s current model was indirect in most regions but could transition to direct sales and service in the future. A future direct model in North America would require the service model to shift from service distributors to ASPs, with the system able to support either model without requiring a separate regional design for Europe and North America

<!-- P0170 -->
The participants clarified that the North American go-live would not use a direct-sales model. In Canada, service would operate indirectly through partners, while the discussion distinguished direct sales from indirect service and noted that Heartstream had only 13 people supporting approximately 8 million devices, making partner capabilities essential for service delivery

<!-- P0171 -->
The participants distinguished warranty timing by product and sales context. For distributor-paid products, receipt acknowledgement from DHL could close the sales cycle and start the distributor warranty, but this could cause the warranty to expire while a distributor held inventory. For advanced life-support AEDs, the preferred approach was to start the warranty when the end customer received or commissioned the device rather than when it reached the distributor

<!-- P0172 -->
The participants confirmed that, under the assumed indirect support model, AED support would start from the shipping date, while ALS support would start from the installation date. This reflected current U.S. conditions, where ALS installation systems were not available; Canada had such systems but was not providing service contracts there

<!-- P0173 -->
The service-contract model was expected to include both inherited contracts that Heartstream retained directly from Philips and future contracts held by partners. In the future partner model, partners would maintain the contract relationship with the end customer, while Heartstream would continue to hold some direct service contracts

<!-- P0174 -->
Heartstream was expected to manage inherited Philips contracts that remained directly with Heartstream, including an eight-year Tempus Pro contract, while also maintaining contracts with partners for services such as spare parts so partners could offer back-to-back extended-warranty or parts coverage to end customers. These contract details were expected to be represented in the install base so the compliance team could distinguish legacy products and their applicable obligations

<!-- P0175 -->
The current North American service model was confirmed as indirect rather than direct. A customer who purchased through the Heartstream web store would be directed to the regional authorized service provider and its telephone number, rather than to a Heartstream service number; the provider would then log the incident in Zimny on the customer’s behalf

<!-- P0176 -->
The team clarified that sales was not currently involved in service-contract quoting or processing. Service handled these activities because Heartstream sold service agreements to resellers and service partners rather than directly to end customers; process areas that listed sales as the owner therefore needed to reflect service ownership, particularly for net-new day-two sales

<!-- P0177 -->
The discussion established that the global common process needed to follow the indirect operating model, while regional variations would be addressed separately. The remaining business decision was to define the consistent global core and identify which service-incident differences should remain region-specific

<!-- P0178 -->
Stuart said that beginning December 1, Phillips would no longer take North American calls, which would instead be handled by a third-party call-center vendor. The call-handling process was expected to remain unchanged, and the support team—whether internal or third party—would still need the ability to create the appropriate customer case and complaint record, including for DFOA issues

<!-- P0179 -->
The international AED support model remained unresolved. The Netherlands no longer had a Philips-equivalent support organization, the remaining European web shops were in France and the United Kingdom, and the United Kingdom transition was scheduled for September 30. In France, a partner providing sales and service was expected to support web-store customers even when it had not originally sold the device, with compensation for service interventions defined through the partner agreement

<!-- P0180 -->
The proposed support model covered service requests originating from web shops, partners, and customers who contacted Philips directly. Service providers would provide first-line support and access the Zenfi ticketing process, while unresolved cases would need to be handed off through the appropriate HeartStream or regional partner pathway

<!-- P0181 -->
The participants clarified that a printed phone contact was a regulatory requirement for devices, although a dedicated call center was not required. The existing 3342 number received approximately 415 calls per month and would remain active because it supported U.S. and Canadian customers, as well as Tempus inquiries. Calls could be routed through the phone system to Quest in the United States or MTC in Canada, while redirecting callers solely to a website was not considered viable

<!-- P0182 -->
The participants discussed the unresolved support transition for the United Kingdom and France. Philips was currently providing service under the existing arrangement but was expected to exit by the end of the year, after which Heartstream would need to determine how partners could identify the applicable sales order, product, warranty status, and service responsibility. The discussion also noted that many international customers contacted their local service partners directly rather than calling Heartstream

<!-- P0183 -->
The web store was limited to AED sales for the United Kingdom and France, with no direct-to-consumer AED sales in other countries; AEDs were sold elsewhere in Europe through distributors. Consumer-support tickets and end-consumer marketing promotions were likewise intended only for the applicable direct-sales countries

## Service Operations

<!-- P0185 -->
The team identified DFOA (dead on arrival), accessory warranties, device warranties, ALS spare-part contracts, service contracts, and replacement repairs as incident types that needed to be supported. Regardless of whether the issue involved a device, accessory, or ALS board, the current process followed the spare-parts path: in-warranty parts generated a $0 order routed to SPS fulfillment, while parts outside their warranty period were redirected for a customer quote

<!-- P0186 -->
The team clarified that support obligations for installable ALS products began on the commissioned installation date recorded in the system. For non-installable AEDs, the current trigger was the ship date, but the preferred approach was to apply the ship date plus a warranty-delay or lead-time buffer so the system could automatically determine when support cases became eligible, without requiring manual entry for millions of devices

<!-- P0187 -->
Stuart explained that the product’s shelf life allowed approximately one month for shipment to distributors while still meeting customer requirements. The standard warranty included an additional six-month buffer, with Japan identified as an exception because it had different requirements

<!-- P0188 -->
The team identified four standardized QP2 support incident types: AED device repair or warranty replacement, AED/ALS accessories such as pads and batteries, ALS system-board spare parts, and field change orders or recalls. Each incident type was expected to include a return path for reverse logistics, including accessory replacements

<!-- P0189 -->
Partners submitted spare-part requests through a monitored functional email address for processing in SAP. For ALS-device escalations, partners used the same email-based approach, providing the complaint-portal case number and log files to the global ALS support functional inbox; partners provided customer management, partner management, and tier-one and tier-two support, while product support engineers handled tier-three support globally rather than through regional inboxes

<!-- P0190 -->
The participants clarified that partners currently handled corrective maintenance, preventive maintenance, and incident activity in their own systems through their own service personnel. Tier 1 and Tier 2 support remained with the partners, while HeartStream’s engineering organization provided Tier 3 support when escalation was required. Partners generally logged incidents in their own systems rather than contacting Tier 3 directly

<!-- P0191 -->
The complaints team was expected to review incoming feedback, determine the appropriate disposition, and trigger manual follow-up when preset resolutions could not handle the incident. For example, a complaint requiring spare parts would be routed to the responsible team rather than authorized directly by the complaints team; the complaints team could initiate actions for engineering review or spare-part shipment when necessary

<!-- P0192 -->
The participants focused the day-two design on confirming a globally consistent support process and identifying regional differences before build activities began. Outside the United States, support was currently provided through a third party rather than a Heartstream 1-800 number, while future-state concepts such as a chatbot and email-based escalation were identified as day-two-and-beyond capabilities rather than immediate requirements

<!-- P0193 -->
The participants discussed a centralized model in which corrective maintenance, preventive maintenance, and field-related submissions could enter one system for triage before integration with the relevant downstream system; regardless of whether the submission originated in Zimny or directly in the HeartStream feedback website, it ultimately needed to reach the complaint system

<!-- P0194 -->
The future-state model required Tier 3 or engineering escalations to begin as a submitted case incident in Dynamics 365 and be assigned to a product support engineer or business-unit team. Partner service teams were expected to contact the business unit only after they could no longer resolve the customer issue, while Tier 1 and Tier 2 activity remained with the partners

<!-- P0195 -->
Stuart emphasized that every service event, including spare-part orders, field replacements, and device replacements, should have an associated case. Although only approximately 10% of service events were expected to require technician assignment, the remaining cases would still need an operational process to monitor, fulfill, and close them; eligibility logic could determine whether a replacement was provided at no cost when the device was in service

<!-- P0196 -->
The team clarified that service incidents requiring spare parts should remain tied to a support ticket throughout the journey. The ticket should identify the assigned owner, required actions, fulfillment status, and completion state. In the current process, a partner submits a spare-part form, receives the replacement device’s tracking number, performs three callback attempts to confirm customer receipt, and then closes the local ticket

<!-- P0197 -->
Praharsha emphasized that service records would be required for nearly all complaints and needed to be readily available in the complaint file for auditor review. The records would provide evidence of the service performed, reflecting regulatory concerns that had resulted in 483 observations and warning letters for organizations unable to produce them

<!-- P0198 -->
The participants clarified that the case-management ticket would need to support service-record and incident-detail uploads, including PDF files when available. The discussion also linked complaint records to reverse logistics because the system needed to show whether an affected product was being returned or had already been returned

<!-- P0199 -->
The team clarified that a defect on arrival was one of the five return types but had not yet been fully incorporated into the process design. If the product had already been delivered to the customer and was defective, Praharsha said it needed to be registered as a complaint rather than handled only as an order-fulfillment issue

<!-- P0200 -->
The AD hotline team used a flow chart to determine whether a reported issue qualified as warranty support or a free-of-charge replacement based on factors such as how long the customer had possessed the device. The discussion identified AD Support as part of the Philips customer-service organization, with the reporting structure associated with John Bacon’s team

<!-- P0201 -->
The proposed indirect-service flow was illustrated with a defective product received by a reseller’s customer: the indirect reseller would enter the incident through Zimny, the incident would become a Dynamics 365 case, and the connected process would support the complaint and replacement-fulfillment activities

<!-- P0202 -->
In Europe, the distributor also served as the service provider: customers contacted the distributor about defective products, and the distributor’s call center was expected to determine whether the issue qualified as DFOA or warranty support using Heartstream’s criteria, then log the case in Heartstream’s service process

<!-- P0203 -->
The team agreed that the future process should establish a consistent approach across manufacturing facilities while preserving the obligations defined in each contract-manufacturer agreement. The warranty flow was considered workable, but the DFOA and early-failure flow still needed to be aligned with those obligations

<!-- P0204 -->
The post-lunch scope was limited to the three pending service scenarios, including case management and B2B service support for AD and ALS. The new engineering change-management process for bringing changes back to production was deferred until the service scenarios were completed

<!-- P0205 -->
The Heartstream Tier 3 support flow was presented as covering complex customer issues escalated beyond standard partner-provided Tier 1 and Tier 2 support, from case intake and triage through investigation, resolution, case closure, and knowledge capture

<!-- P0206 -->
Stuart confirmed that the depicted process assumed the customer request had already been captured in CRM. Nitesh clarified that the current understanding was that partners would contact Heartstream for extended support when Tier 1 and Tier 2 support could not resolve the issue, while the possibility of customers contacting Heartstream directly remained for later discussion

<!-- P0207 -->
Nitesh identified three potential entry points for a Tier 3 case: a request raised directly by a partner, a system alert generated by an IoT-enabled device, or an escalation from Tier 1 or Tier 2 when additional expertise was required. The intake stage was intended to verify the affected product and support coverage, formally log and acknowledge the issue, and produce a properly classified service case

<!-- P0208 -->
Konner explained that a case might initially be opened without a known need for Tier 3 support. After a site visit or further assessment, the team could determine several days later that specialized Tier 3 routing was required

<!-- P0209 -->
When field investigation was required, the proposed process created a work order containing the affected asset or device, identified issue, and required action, then handed it to an authorized service partner. The partner performed the approved activity—such as repairing the device, replacing a component, or applying an update—recorded evidence including service reports, test results, or completion records, and updated Heartstream with the outcome

<!-- P0210 -->
After field activity was completed, the execution results were expected to be returned to the service system. The team would then review the outcome, confirm that the required corrective action had been performed, and use that confirmation as part of the case-resolution process

<!-- P0211 -->
Nitesh explained that authorized service partners would be required to record every HeartStream device they attended through the designated process, allowing service activity to be tied to the device’s install-base record and customer. This would give service teams access to the device’s complete history and keep asset and service records current before case validation and closure

## Warranty Timing

<!-- P0213 -->
The team noted that the business could define exceptions by product type, scenario, or contract obligation. A populated commission date could override the default warranty or support start date and reset the support clock from that date

## DHL Integration

<!-- P0215 -->
The confirmed AED-versus-ALS start-date decision was expected to determine the incident types and communication dependencies required in the DHL integration discussion, including whether DHL needed to provide shipment or receipt information

<!-- P0216 -->
The proposed supplier-fulfillment flow linked the contract manufacturer, DHL, and the commercial systems: after the contract manufacturer produced against the production order, DHL would receive and store the inventory, and the integration would replenish DHL warehouse stock for subsequent fulfillment

<!-- P0217 -->
The proposed DHL integration flow was that the purchase order would be sent to the contract manufacturer with a copy to DHL. Manufacturers would manage their own production activities, while DHL would receive the finished goods, record receipt against the purchase order, and place the material in quarantine pending quality approval rather than making it immediately available for shipment

<!-- P0218 -->
DHL was expected to place received goods in quarantine when inspection was required, such as when packaging showed possible shipping damage. DHL’s receiving process would verify quantities and part numbers, segregate damaged material, and release acceptable inventory to fulfillment after the receiving checks were complete

<!-- P0219 -->
The proposed GSL fulfillment process comprised four stages: receiving and validating finished goods, preparing and allocating inventory, validating distribution requirements, and initiating delivery through the logistics network when sales orders were available. Current migration status was expected to be reflected back in Dynamics 365

<!-- P0220 -->
The participants clarified that contract manufacturers would ship finished goods directly to DHL under the ship-to address on the purchase order, while the goods would remain Heartstream-owned. The commercial receipt in Heartstream’s system would trigger quality review, product acceptance, and payment processing, even though the physical shipment bypassed a Heartstream warehouse

<!-- P0221 -->
The proposed inventory-status flow was to keep accepted but not-yet-received goods in a non-nettable in-transit bucket, make the quantity visible for planning, move it to DHL-related status when DHL issued a notification or advance shipping notice, and convert it to nettable freely available stock after physical receipt and quality release

<!-- P0222 -->
The participants discussed giving contract manufacturers restricted access to Dynamics 365 so they could enter or update only advance shipping notifications against approved purchase orders. The proposed sequence was for the contract manufacturer to complete the quarantine and quality-release process, submit an ASN once the product was released, and automatically notify DHL to collect the specified quantity. This would connect the released product to the purchase order, provide end-to-end traceability through receipt, and start the payment clock

<!-- P0223 -->
The proposed process required contract manufacturers to update their Dynamics 365 purchase-order visibility and confirm product quality through the QMS. That confirmation would serve as the primary trigger to release inventory for DHL pickup while keeping it non-nettable and owned by the manufacturer until DHL received it

<!-- P0224 -->
The team left the initial receiving and payment route unresolved. They needed to determine whether DHL’s control tower could use the purchase-order number from a scanned shipment to send receipt information upstream, support automated receipt processing, and trigger payment, or whether an ASN-based process was required. The material would initially need to remain in quarantine rather than becoming directly available in the fulfillment warehouse

## Reverse Logistics

<!-- P0226 -->
The reverse-logistics process was expected to support voluntary, non-warranty upgrades in addition to warranty and recall activity. The discussion highlighted that the process needed to handle shipment of the upgraded replacement device, return of the customer’s original device, and the associated paid transaction

<!-- P0227 -->
The team clarified that reverse-logistics decisions for complaint-related replacements would be driven by part number rather than determined case by case. A defined list of part numbers would always require return to the federal analysis lab when replaced, while other replacement parts would follow the configured no-return path

<!-- P0228 -->
Loaner-device exchanges were not expected to be tracked as HeartStream transactions when they involved reseller- or customer-managed internal collaboration. North American bench teams currently maintained inventories showing which devices were loaned to which customers and which devices were being repaired

<!-- P0229 -->
The FA Lab currently received complete units only for AEVs; for Intrepid and DFM products, it received parts such as defective boards rather than the entire device. The participants agreed that receiving the defective part was sufficient for the required analysis in those cases

<!-- P0230 -->
The participants agreed that the customer-facing intake and logistics could be shared, but the process still needed to distinguish early-life failures from standard warranty failures for investigation and fulfillment. The distinction would also determine whether the replacement came directly from the factory or from a partner’s stock and whether the replacement was a complete commercial product or a device-only warranty exchange

<!-- P0231 -->
The participants discussed whether returned Young Life or DFOA devices should go to the contract manufacturer or the failure-analysis lab. Mark explained that devices had historically been returned to the contract manufacturer because the manufacturer replaced them at no cost and absorbed the research expense, whereas sending them to the FA Lab would place replacement and analysis costs on Heartstream

<!-- P0232 -->
The team agreed that defect-on-arrival and warranty cases should use the same customer-facing intake process, but split later in the workflow because defect-on-arrival replacements were fulfilled through the contract manufacturer while warranty replacements were fulfilled through DHL

<!-- P0233 -->
The current return policy treated replacement shipments as complete, new out-of-the-box devices, including pads and batteries. The team noted that changing this approach to ship only a device would avoid unnecessary battery returns and the associated lithium-battery dangerous-goods labeling, but would require a business decision

<!-- P0234 -->
Return logistics were expected to remain visible in the ERP system. The RMA authorization, return status, tracking number, and serial-number information would be recorded and synchronized even when the physical return was handled by a 4PL or DHL

<!-- P0235 -->
Following delivery, the service provider installed the parts and verified that the device worked correctly. When a return was required, the provider collected the replaced parts and created an RMA order in ERP; the RMA could cover unused parts that had been procured but not used, as well as defective parts requiring return processing

<!-- P0236 -->
The return process was clarified to support a virtual warehouse for items sent directly to an analysis lab or another destination rather than a physical warehouse. Stuart explained that all returns could be assigned to a default virtual warehouse, such as the ALS offline location, so the return shipment and subsequent analysis remained traceable in the system

## Complaint Management

<!-- P0238 -->
The team said the public website feedback page should remain available as an additional entry point. Submitted feedback would be triaged as a compliment, a special opportunity, or a potential complaint; potential complaints would enter the complaints workflow for assessment

<!-- P0239 -->
The team clarified that Tier 3 escalations currently reached product support engineers such as Justin and colleagues by email, but the future process was intended to route them through the formal HeartStream portal so the related complaint and case records were captured before engineering review

<!-- P0240 -->
The complaints process was expected to assign complaint-related cases to the complaints team while product support engineers handled Tier 3 technical escalations, with the formal system replacing the current email-based handoff and preserving information about the support provided

<!-- P0241 -->
Praharsha clarified that corrective maintenance needed to be routed into the complaints process, while Mark distinguished it from preventive maintenance, which was not intended to follow that same classification

<!-- P0242 -->
Stuart described Dynamics 365 as the central case-management system for direct web-store and indirect Zimny channels. Configured criteria could identify potential complaints and automatically send them to Viva, while Dynamics 365 maintained the case history, routing, automated or manual resolutions, Tier 3 updates, and progress communications back to the originating channel

<!-- P0243 -->
The proposed Dynamics 365 customer-service module was described as the central repository for ArtStream-related submissions from email, Teams, portals, and other channels. Automated triage would classify each submission and route it to the appropriate process, while complaint-related cases would split into the Viva complaints workflow and service cases would be assigned for resolution with status communicated back to the submitter

<!-- P0244 -->
The proposed integration model placed Dynamics at the center of service-case processing, with complaint-related information synchronized to Viva. Engineers’ analyses and other case updates were expected to flow into the complaint record so complaint teams could maintain visibility, while service teams could operate at the appropriate response tier, including Tier 3 engineering when required

<!-- P0245 -->
The team clarified that external feedback from the web store and complaint system would first enter Dynamics 365, with complaint disposition determining whether information needed to be sent to Viva. The proposed integration between Dynamics 365 and Viva was expected to use an API rather than a direct request into Viva

<!-- P0246 -->
Complaint triage was currently manual for new cases, although the team noted that existing triggers automatically moved certain ServiceMax items into TrackWise. The proposed D365-to-Viva model could automate straightforward decisions, such as routing a case involving a patient or unreplaced spare parts, while retaining manual disposition for cases requiring judgment

<!-- P0247 -->
Viva was described as the quality-management system that would replace TrackWise for complaints. The team still needed to determine where quality, compliance, and GXP activities would enter the service-incident flow and which incident types or content analysis would trigger escalation into Viva

<!-- P0248 -->
The participants clarified that Dynamics 365 would triage incoming submissions and transfer confirmed complaints into Viva, where the complaints process would proceed asynchronously. Dynamics 365 case closure would not depend on the complaint or CAPA process being completed, although the systems should maintain bidirectional references and pass relevant case information to Viva

<!-- P0249 -->
The participants clarified that D365 would serve primarily as the intake and triage point for submissions received through channels such as internal email. Confirmed complaints would be moved into Viva, while the D365 process could continue independently after the transfer

<!-- P0250 -->
Praharsha clarified that service evidence would be requested from service partners for complaints involving corrective maintenance or a product deficiency, rather than for every repair. The new web portal required partners to enter the service-case reference ID and upload the service record when available, with another request sent before complaint closure to document how the product was fixed. Mark noted that this was consistent with the current indirect-partner process, although retrieving thousands of records remained inefficient and the new onboarding documentation was intended to improve response timeliness

<!-- P0251 -->
The team clarified that a complaint case remained open when a defective part was being returned. After the part arrived at the lab, a transaction was opened in TrackWise, and the complaint stayed open until the FA Lab completed its analysis. Konner estimated the latest overall part-return rate at approximately 20%, although the figure was only a rough estimate

<!-- P0252 -->
When a product was delivered to a customer and found to be defective, the customer or partner was expected to raise a complaint through the same complaint-management path. AD Support or the order-management team would handle the RMA, while the specific replacement route depended on whether the issue involved a complete AED, a broken accessory, or another product component

<!-- P0253 -->
The participants clarified that complaints would be recorded in Viva, while customer cases would be recorded in Dynamics 365. For a complaint-related replacement, the complaint team would need to raise an order request in Dynamics 365 so fulfillment could proceed; the method for creating and linking this one-time, non-sales order remained an unresolved process gap

<!-- P0254 -->
The team clarified that partners would typically log an initial incident through Zenfi, after which case registration and assignment triage would begin. During triage, the customer-service team would validate affected assets, assess severity and business impact, and check similar cases and knowledge articles before determining the appropriate support path. If the feedback represented a complaint or other relevant issue, the connected process was expected to create and route a complaint in Viva automatically rather than requiring the case to be re-entered manually

<!-- P0255 -->
The team clarified that technical investigation belonged in Dynamics rather than Viva. Dynamics would manage the technical case and investigation, while Viva would manage complaint analysis; relevant updates from the Dynamics case could be synchronized into the related Viva complaint record

<!-- P0256 -->
A complaint would be triggered through manual triage early in the process, during the triage stage. Someone was expected to review the case within approximately three hours and determine whether it qualified as a complaint or represented another type of issue, such as a user-error case suitable for quick resolution. After technical investigation, if the root cause had not been determined, the investigator would continue investigating

<!-- P0257 -->
Tier 3 escalations were currently captured primarily through email unless they were recorded in the TrackWise complaint record. The proposed process was intended to capture, record, and reflect on managed Tier 3 escalations within the formal case workflow

<!-- P0258 -->
The team clarified that a replacement request or allegation of product deficiency should first be captured as a case through Zinfi and Dynamics 365, even when someone requested an AED replacement directly without going through Tier 3 support. Dynamics 365 would remain the system of engagement for intake and case management; the complaints team would evaluate the case and determine whether the information should be sent to Viva, rather than routing every case to Viva automatically

<!-- P0259 -->
The participants agreed that all warranty-replacement requests should proceed through the Viva pathway, while Dynamics 365 would continue to hold the originating case. Business rules could automatically route warranty requests and cases containing indicators such as patient injury to Viva, reducing manual triage while preserving the existing process

<!-- P0260 -->
Closing a Dynamics 365 case would not depend on completion of the corresponding Viva process. Dynamics 365 only needed to retain the Viva case reference number and link between the records; the detailed routing criteria and distinctions between automated and manually reviewed cases were to be defined in focused workshops

<!-- P0261 -->
The team clarified that the Dynamics service case could be closed after the customer interaction was completed, while the related Viva complaint needed to remain open until the returned part reached the FA Lab and the analysis was completed. FA Lab cases were expected to be managed through the complaint system, avoiding a backlog of customer-service tickets while preserving the complaint record for analysis and closure

<!-- P0262 -->
The participants discussed the need for sufficient failure context when a returned board reached an analyst. Stuart questioned whether the system should require a written failure description before allowing a replacement-part order, while the response noted that certified service technicians typically ordered parts after reviewing logs or receiving guidance from Jane and Gary. The failure description or complaint was expected to remain tracked in the Viva ticket, and every repair was expected to have an associated complaint that was ultimately managed and closed

## Service Contracts

<!-- P0264 -->
Stuart clarified that service contracts could be purchased and renewed separately at any time because Heartstream was not currently selling point-of-sale service contracts. A service partner could sell an ALS device, provide its own service contract, and later request a separate spare-parts service contract from Heartstream for the supported device

<!-- P0265 -->
Stuart clarified that Heartstream did not sell service contracts directly to end customers or hospitals. The available portfolio consisted of 19 partner service contracts, primarily variations of bench repair and preventive maintenance for different models; partners sold the customer-facing service contracts and Heartstream sold agreements to help those partners fulfill their obligations

<!-- P0266 -->
Dynamics 365 was confirmed as the system of record for service contracts, service opportunities, scope, and quotations. The planned Zenfi partner portal would retrieve this information from Dynamics 365 rather than becoming the source for creating or maintaining the underlying service records

<!-- P0267 -->
Once a partner approved the quotation, the resulting contract would define the applicable SLA and would be linked to the partner and the partner location. The process would not link the contract directly to the partner’s end customers or locations because Heartstream did not deal directly with those customers in this service-contract journey

<!-- P0268 -->
Stuart clarified that HeartStream could not sell a bench-repair contract because it did not operate a bench repair facility. Its post-warranty offering to partners would therefore be a spare-parts contract, effectively providing warranty-like parts coverage rather than repair services

<!-- P0269 -->
A partner purchasing a service-parts contract would receive covered parts for the contracted device serial numbers through an order-and-shipment process. The participants clarified that parts covered by the contract would be provided free of charge, while the discussion continued to distinguish covered parts from other service fees and chargeable work

<!-- P0270 -->
The participants clarified that a service partner fulfilling its own customer-facing service contract would purchase only a spare-parts contract from HeartStream; HeartStream would not pay the partner to repair the customer’s device. Professional-services rates would apply when HeartStream authorized the partner to perform work on HeartStream’s behalf, such as field corrective orders or recalls, with rates pre-negotiated for each partner

<!-- P0271 -->
The proposed entitlement workflow was expanded beyond warranty-only handling to include active post-warranty service contracts purchased through channel partners. Devices covered by an active entitlement could proceed through the service process, while devices covered by neither warranty nor contract would require a time-and-materials quote

## Service Process

<!-- P0273 -->
Nitesh described the envisioned service process as two connected journeys: establishing and managing service coverage, and delivering support when assistance was needed. The first journey defined service offerings, prepared quotations, agreed commercial terms, created the service contract, and captured entitlements such as SLA, support level, response commitments, and maintenance coverage against the installed products

<!-- P0274 -->
The service-delivery journey was expected to begin when a customer or partner raised a service request, after which a case would be created and routed to the appropriate support team. Depending on the situation, the resolution could involve troubleshooting, a software fix, replacement parts, or dispatch of a field service engineer; cases would be monitored against their SLA, escalated when necessary, and closed after resolution

<!-- P0275 -->
The service opportunity process was described as covering a new service contract or the onboarding and continuation of a service relationship with an existing partner. The opportunity, defined scope and coverage, quotation, negotiations, revisions, and commercial terms were recorded and completed before the partner approved the quotation and the contract was created

<!-- P0276 -->
The team resumed the service-support discussion to cover flows that had been discussed but not fully walked through. Stuart noted that the prepared strawman had not yet been reviewed, and Sarah was maintaining an expanding list of comments and questions for the remaining discussion

<!-- P0277 -->
The previously reviewed contractual-agreement and support-ticket process remained under refinement and required further alignment before the flow could be formalized; the team therefore moved to the next business process, the Heartstream Tier 3 support flow

## Knowledge and Training

<!-- P0279 -->
The team said service bulletins, service manuals, field notifications, training materials, and related knowledge-transfer documentation would be stored in the future in-center equivalent, identified as Zimny. Service-partner training records and certificates were currently held in FEE, and the future solution was expected to include training records as part of the same lifecycle

<!-- P0280 -->
The final Tier 3 stage was expected to validate that the resolution had been recorded successfully, confirm the customer perspective had been considered, verify that investigation documentation and corrective actions were complete, and formally close the service case. Findings that could help resolve similar issues in the future could be converted into knowledge articles for service teams supporting comparable problems worldwide

<!-- P0281 -->
The team noted that support representatives would need training based on knowledge-base articles and related content. Alan’s work on the relevant material was described as complete, and the participants said the service flows would need to reflect the changes discussed in the session

## Warranty and Recalls

<!-- P0283 -->
Recall activity was expected to follow the same legal and financial process as field corrective orders, including service-partner completion, evidence, and invoice reference to the authorized case. Warranty work generally followed the same model, although regional agreements differed; the organization was moving toward parts-only warranty coverage in which HeartStream supplied parts and partners provided or billed for labor, with at least one country retaining a different payment arrangement

<!-- P0284 -->
The discussion distinguished DFOA from standard warranty handling primarily by the replacement product: a warranty case would trigger a 4535 exchange device containing only the device, while a DFOA case would trigger a commercial replacement containing the complete product configuration, including batteries and pads

<!-- P0285 -->
Stuart proposed allowing service personnel and partners to flag an early-life or “Young Life” failure using a defined threshold, such as fewer than 90 days. The case would remain within the standard warranty process, while the Young Life designation would provide the business with separate visibility; both Young Life and standard warranty cases would remain complaint-relevant

<!-- P0286 -->
The proposed AED warranty flow included an eligibility and entitlement assessment that could potentially be automated. Anil indicated that automation was feasible, while Stuart noted that the outcome would depend on defining the applicable business rules, including how the system assessed the reported problem and determined coverage

<!-- P0287 -->
The team discussed automating the initial entitlement check in the partner portal or Zinfi by using the device serial number to retrieve warranty information. If the device was in warranty, the partner could create a case and proceed; if it was out of warranty, the process could stop at the first step unless a valid service contract or other entitlement applied. When the information was unavailable in Zinfi or the partner portal, customer service would validate the warranty and entitlement before allowing the request to continue

<!-- P0288 -->
The team clarified that warranty-replacement decisions would initially rely on the distributor or service partner’s diagnosis, creating a risk that units with issues such as an overlooked low-battery condition could be replaced unnecessarily. Repeated high replacement or failure rates from a particular partner or country would need to be monitored and could prompt intervention, such as additional training or process review

<!-- P0289 -->
The proposed process would allow a warranty replacement to continue independently of the complaints team’s decision about whether the request constituted a formal complaint. The replacement activity could proceed while the complaints team determined whether to create or formally manage the complaint in Viva

## Order and RMA Processing

<!-- P0291 -->
The team confirmed that a sales order would be closed and invoiced even when the delivered product was defective. The subsequent issue would be handled through a service case and RMA or return order linked to the original sales order, rather than leaving the sales order open

<!-- P0292 -->
The participants explained that a shared order-processing system could distinguish spare-parts orders from consumables and accessories through an order-type field in CRM. The selected order type would trigger the appropriate routing and downstream process for the relevant team or scenario

## Failure Analysis

<!-- P0294 -->
For standard warranty spare parts, SPS determined the destination based on the part number and either sent the item to the FA Lab or scrapped it when it was end-of-life or end-of-service. Stuart recalled that AED returns might go to the FA Lab, including in markets such as Japan where investigations were needed to determine what triggered the failure, but the applicable destination for other products and DFOA cases remained unclear

<!-- P0295 -->
The team identified that DFOA and early-failure return handling differed by manufacturing site. Bothell-manufactured parts generally returned to the FA Lab, while Shenzhen used a separate local software and support process, and Farnborough followed another process because the facilities operated under different QMS structures

<!-- P0296 -->
The FA Lab currently scrapped all received AED units, accessories, and DFM 100 parts in SAP after analysis, while the discussion distinguished this scrap handling from repair, reuse, or inventory replenishment

<!-- P0297 -->
The team noted that some returned failures could not be reproduced. These cases were recorded as no-fault-found, and the returned devices or parts were ultimately scrapped; the low rate of such AED cases still needed to be considered when defining the manufacturer-charging process

<!-- P0298 -->
After the distributor returned a defective device, the warehouse inspected and received it before routing it for failure analysis. The FA or R&D team analyzed the returned equipment, retained it for the applicable period, and then disposed of or scrapped it; the warranty-replacement flow was expected to include this analysis before final closure

<!-- P0299 -->
The participants confirmed that returned PCB boards could be replaced and sent to engineering or the FA Lab for failure investigation. These board returns were tagged as Z.Z. replacement items, with the analysis outcome recorded as part of the return process

<!-- P0300 -->
Praharsha confirmed that failure-analysis results were recorded in Viva, while the physical item received through the RMA process was sent to the R&D or analysis warehouse. The Dynamics service loop could close after the replacement was completed, but the related Viva case or incident remained open until the failure analysis was finished and its results were recorded

## Tier 3 Support

<!-- P0302 -->
After triage, cases were expected to be routed to the appropriate support team based on the assessment outcome. Cases that did not require specialized attention could be resolved through standard support, while cases requiring deeper technical investigation would be assigned to a named Tier 3 resource, such as an engineering team member or product specialist, who would own the investigation, coordinate stakeholders, and drive resolution

<!-- P0303 -->
At Tier 3, the assigned investigator analyzed logs, device behavior, software data, error patterns, partner-provided install-base information, and other relevant evidence. The investigator could collaborate with engineering, quality, and other service teams while maintaining updates on the same case record so all participants could follow the investigation. The goal was to determine the underlying root cause and document the findings needed to select an appropriate resolution

<!-- P0304 -->
After the root cause was confirmed, the team defined corrective actions, documented the recommended solution, and selected an execution path such as a product fix, software update, field action, or customer guidance. The outcome was an approved resolution approach ready for implementation

<!-- P0305 -->
The team clarified that cases with no identified root cause could be documented using the existing “no problem found” resolution code. Stuart noted that the process still needed to demonstrate that due diligence had been completed before closing the case

## B2B Service Support

<!-- P0307 -->
Anil walked through the proposed AED warranty-replacement journey. A distributor or service partner would identify a defective AED device or accessory, submit the serial number, failure details, and supporting documentation through the service portal or Zinfi, and undergo an initial validation. The resulting warranty-replacement service request would be reviewed against the customer account, installed-device information synchronized from the ERP and CRM systems, and warranty coverage before authorization. Once approved, the replacement part would be delivered or repaired, the defective unit would be returned for further investigation, and the warranty loop would be closed

<!-- P0308 -->
The participants clarified that automation would reduce unnecessary case creation but would not eliminate the need to investigate failures, record quality-system information, and manage exceptions. A partner could still request a case for an out-of-coverage device, but the process would need to distinguish whether the outcome was a covered replacement or a chargeable repair

<!-- P0309 -->
Anil described the ALS B2B spare-parts lifecycle from service-provider diagnosis through fulfillment and returns. An authorized service provider received the customer request, diagnosed the device issue, identified required parts, determined warranty or chargeback eligibility, and submitted a spare-parts order. Service Operations then validated the warranty, entitlement, or service contract, reviewed order eligibility, and created a sales order in Dynamics CRM that synchronized automatically to ERP

## Warranty Replacement

<!-- P0311 -->
The warranty-replacement flow was described as an integrated forward and reverse-logistics process: after warranty authorization, Customer Service created a replacement or return order, the request synchronized to the ERP system, inventory was reserved or procured when unavailable, and the warehouse fulfilled the replacement with tracking and delivery confirmation sent back to CRM

## Service Transition

<!-- P0313 -->
Philips was expected to continue providing service for the two direct-to-consumer countries only until December 1, creating a support gap that needed to be addressed in the TSLA exit strategy. The existing country call-center numbers were expected to transition to the future support arrangement rather than be removed

## Engineering Change Management

<!-- P0315 -->
The proposed product-change process would begin when an engineering change was received for an existing product based on an approved change request. The PLM system would associate the change with its requirements, design documents, manufacturing documents, effects, and approvals

<!-- P0316 -->
The participants said the integration design needed to clarify the process and system constraints for engineering changes, including changes to vendors used for a product. Vendor substitutions were treated as engineering changes that needed to be reflected in the product-change process

<!-- P0317 -->
The engineering-change process was described as beginning in PLM, where changes would be evaluated, initialized, approved, and assessed for vendor selection and cut-in timing between the previous and current product versions. After approval, the process would move into manufacturing-package release and contract-manufacturer readiness, including confirmation that the BOM, required parts, testing plan, and manufacturing package were available

<!-- P0318 -->
The discussion identified an unresolved process question about how contract manufacturers would collaborate across EBOM-to-MBOM activities and whether every interaction needed to pass through Dynamics 365. The team needed to understand how engineering change management would maintain commercial product master data when information originated in engineering applications

<!-- P0319 -->
The team confirmed that purchase orders sent to contract manufacturers were expected to carry the current engineering revision automatically when the buyer selected the part, including for first-time purchases and subsequent engineering changes. The detailed handling of revision changes on already-issued purchase orders was not resolved in the discussion

<!-- P0320 -->
The engineering-change discussion clarified that the commercial system should carry approved engineering information needed for transactions, such as the approved BOM or revision referenced on the purchase order, rather than distributing PDF files or offline engineering drawings to contract manufacturers. PTC Arena was expected to manage the engineering content and approved changes, while Dynamics 365 handled the commercially relevant product and purchasing information

<!-- P0321 -->
The participants discussed the cut-in process when an engineering change was approved but a contract manufacturer still held inventory of the previous version. The system would need to support a phased transition rather than immediately discontinuing the current version, with visibility into open purchase orders, fulfilled quantities, received stock, and the contract manufacturer’s available inventory

<!-- P0322 -->
For an engineering change affecting orders already in production, the team explained that the contract manufacturer might have 50 units delivered in the old version and another 20 already in manufacturing that could not be stopped, leaving 30 units to be updated and placed on a new purchase order for the latest version. The remaining units therefore required manual quantity and purchase-order updates

<!-- P0323 -->
The team clarified that only one product version was active at a time, but a previous version could be reactivated when necessary. Because production orders already in motion could not be cut over immediately, the transition required a planned cutoff—for example, completing the old version through September 15 and activating the new version afterward. The cutoff could move if regulatory approval was required before the new version could be used

<!-- P0324 -->
The participants noted that engineering-change dates could shift because external regulatory approvals and internal delays were not fully controllable. Product variations could also depend on labeling, which was typically completed last and primarily affected the labeling step rather than contract-manufacturing ordering

<!-- P0325 -->
The team discussed an alternative cutover method in which a completely new part would be created and associated with a new BOM, allowing the new version to become the default for ordering, sales, purchasing, and inventory management without placing every product using the existing component on hold

<!-- P0326 -->
The engineering-change discussion indicated that bundling would not materially affect engineering change management. Version control and product information would govern which items were released for sales, storage, and purchasing, and new orders would automatically use the released product information. The participants noted that working orders and processes would still require offline alignment

<!-- P0327 -->
The proposed engineering-change process required manual intervention for pending orders after a version decision: users would amend the original order, reassign the remaining quantity to the latest product version, issue a new purchase order, and notify the contract manufacturer. DHL would receive notification when the revised material was received and be ready to fulfill sales orders against the new version

<!-- P0328 -->
The proposed version-control process would allow a tentative end-of-life date to be assigned to an active product version, preventing new purchases from being created against that version after the date. A successor version could be synchronized and prepared before activation while the previous version remained active

<!-- P0329 -->
Stuart explained that the revised BOM version would be synchronized from PLM into Dynamics 365 and treated as read-only there, even though users could technically modify it. Once the version was finalized and released in PLM, Dynamics 365 would apply an effective start date and retire the previous version

<!-- P0330 -->
The EC process was considered complete, with only one remaining question noted before closeout

## PLM Scope and Systems

<!-- P0332 -->
The discussion indicated that product lifecycle management was currently distributed across several systems: Arena was used for at least part of the lifecycle, while homegrown Philips systems managed most lifecycle activities and SAP managed another element. The team also raised whether the scope should include products or projects that would eventually enter production, but no final scope decision was stated

<!-- P0333 -->
Stuart explained that D365 would handle the SAP and commercial ERP functions, while PTC Arena would manage its own engineering-change workflow from initiation through approval. Arena was expected to maintain product-specific and storage attributes, engineering and manufacturing BOMs, compliance information, and related design documentation

<!-- P0334 -->
The proposed integration assumed that approved product and part information would flow from Arena into ERP, with ERP becoming the system of record for the commercial product catalog, including viable products, SKUs, and spare parts. The participants also discussed the reverse direction: changes made in ERP or by product-information teams might need to be sent back to Arena, but the required sequencing and process boundaries had not yet been defined

<!-- P0335 -->
The proposed integration would synchronize approved product and BOM changes from PLM into Dynamics 365. D365 would create the revised BOM and product version, including updated change and supplier information, while remaining the system of record for sales orders, purchase orders, production orders, and other commercial processing. The synchronized version would be created but would not be activated until the appropriate process was completed

<!-- P0336 -->
Stuart clarified that the engineering workshop would focus only on integration handshakes between PTC Arena, Dynamics 365, and commercial systems—not the full engineering-management process. The discussion would cover where checks occur, what data moves between systems, how approved engineering changes such as ECOs are consumed commercially, and whether changes require Dynamics 365 involvement

<!-- P0337 -->
The manufacturing-package process was described as requiring engineering approval of the work instructions, specifications, manufacturing package, and approved BOM before the contract manufacturer proceeded. PTC Arena was expected to provide the document package for contract-manufacturer review and capture the manufacturer’s approval that the engineering change could be implemented

<!-- P0338 -->
D365 Product Information Management was described as supporting centrally governed holds at the product, part, or BOM level. A hold could stop sales, purchasing, storage, receiving, or a combination of those activities; when a shared BOM component was placed on hold, all products using that component could be affected

<!-- P0339 -->
The working process assumption was that the engineering BOM handover to the contract manufacturer would occur outside Dynamics 365. Dynamics 365 would therefore reflect the agreed commercial process, while the interfaces between PTC Arena, D365, and contract-manufacturer outputs would need to be examined to keep the overall design simple, reliable, and scalable

<!-- P0340 -->
The recommended architecture kept contract-manufacturer integrations in PTC Arena, while Dynamics 365 consumed the engineering BOM, converted it into an industrial BOM, and handled commercial ERP activities such as sales, purchasing, inventory, logistics, and related transactions. This approach was intended to keep the platform standard, simple, and easier to change in the future

<!-- P0341 -->
The participants clarified that engineering would manage product parts, revisions, and approved versions, while Dynamics 365 Product Information Management would maintain the commercial product information required for sales, storage, and procurement, including compliance, legal, vendor, and specification data. Multiple versions could be maintained, but only one version would be active at a time

## Master Planning and Procurement

<!-- P0343 -->
The planning process was described as capable of grouping multiple planned orders and line items into a single purchase order. Before a material planner released the purchase order to a contract manufacturer, the system would apply configured allocation percentages, preferred-vendor rules, trade agreements, lead times, and manufacturing-capability data such as ATP and CTP. The same vendor could be represented across multiple manufacturing facilities, including facilities in Malaysia, Mexico, or the United States, so sourcing could reflect import regulations and trade agreements

<!-- P0344 -->
The participants said bundling would have limited impact on aggregate AED forecasting because demand was forecast for the AED as a whole, although accessory volumes could be adjusted over time. Pre-packaged bundles would create greater planning complexity because every component would need to be available before shipment, with material planning also accounting for the target region and its medical-device requirements

<!-- P0345 -->
The team discussed using demand plans and existing purchase orders as inputs to master planning after a new product version became available. Master planning would generate production orders for suppliers through integration, with the contract manufacturer receiving the order details and producing inventory for replenishment through DHL fulfillment centers

## Vendor Allocation

<!-- P0347 -->
The approved vendor list could associate one product with multiple contract manufacturers and maintain the applicable trade agreements and lead times. Master planning could recommend the vendor expected to deliver most quickly, while users could also manually select a vendor on a planned purchase order or planned production order

## R&D Purchasing

<!-- P0349 -->
Dynamics 365 was described as supporting non-inventory purchasing when the item existed in the product master. Prototype and other R&D purchases could follow the standard purchase-requisition and purchase-order process rather than the production-planning flow

## Product Configuration

<!-- P0351 -->
Product configuration ownership was distinguished across functions. Marketing or product managers were expected to define the sellable part number, customer-selectable options, descriptions, and incompatible combinations, while engineering provided the technical input identifying components that were mandatory for a product, such as required tools or battery packs

<!-- P0352 -->
Engineering was expected to release each individual component and then create and release the final bundle as part of the product-design release. Marketing defined the bundle based on market research, while engineering validated compatibility and incorporated the approved configuration into the released product

<!-- P0353 -->
The discussion clarified that a bundle or kit referred to a predefined, released product with a catalog or part number—for example, an AED with its required pads and batteries—not an ad hoc combination assembled by sales. The final bundle was expected to flow from PTC Arena into Dynamics 365, and sales users were expected to be restricted from rebundling components in Dynamics 365

<!-- P0354 -->
The participants distinguished the predefined engineering bundle from Amazon-style value bundles that combine an AED with optional items such as a wall mount or cabinet. Those customer-selectable combinations were described as a CPQ or configuration concept that could potentially use configuration IDs or part numbers, but no decision was made to implement that capability

<!-- P0355 -->
The team clarified that an engineering preset bundle would have a released BOM associated with its product key, allowing sales, purchasing, and master planning to process it automatically. Sales users would not be allowed to unbundle or rebuild that predefined bundle, unlike the retailer-specific combinations being discussed

<!-- P0356 -->
The discussion identified a business need for retailer-specific value bundles, particularly for Amazon, where customers may expect multiple items to be sold under one part number. Amazon orders were currently being bundled by external partners as a workaround, but the team noted that Heartstream would eventually need its own capability because those partners might not remain available

<!-- P0357 -->
The proposed industry-standard model separated engineering and commercial responsibilities: engineering would focus on the main products, components, specifications, and manufacturing inputs, while Dynamics 365 would maintain product masters and use bundling or kitting to create unique sales SKUs. The remaining question was which supply-chain or commercial function would own the bundling activity

<!-- P0358 -->
The participants distinguished two fulfillment models for bundles: a pre-packaged, off-the-shelf bundle that a retailer such as Amazon could receive and ship as one straight SKU, and an order-specific bundle in which DHL or another fulfillment partner would pick individual parts from warehouse stock, place them in a new carton, and ship the tailored combination

<!-- P0359 -->
The discussion established that retailer-facing bundles required a sellable SKU or product-kit number, even when the bundle was not an engineering SKU. Online retailers such as Amazon and Walmart were expected to need one orderable number rather than five separate component numbers, while Cardio partners could continue purchasing the individual engineering parts and managing their own combinations

<!-- P0360 -->
Marketing and product management, rather than sales, were identified as the functions responsible for defining commercial bundles. Engineering would remain separate from the bundling decision, allowing the system to enforce released bundle structures while preserving flexibility for future business models

<!-- P0361 -->
The team clarified that product assortments could be associated with individual online stores, such as U.S., European, or German stores. Only the product version or variant assigned to a store would be visible across connected CRM and e-commerce channels, allowing market-specific control of which version could be sold

## Inventory Management

<!-- P0363 -->
The team discussed maintaining transparent inventory visibility across old and new product versions. Released sales orders would use the current version controls, while older inventory would be depleted separately from newly released inventory so the system could identify the correct product version throughout fulfillment

<!-- P0364 -->
The participants explained that a product version could remain available in selected countries or legal entities during a phased transition. Rather than obsoleting the previous version globally, users could place it on hold for specific markets and release the new version only where required, allowing existing inventory of the previous version to continue being used elsewhere

<!-- P0365 -->
The release process was expected to include an inventory, regulatory, and production-impact assessment in Dynamics 365. The assessment would support approval of inventory disposition, including decisions about whether existing inventory should be consumed or disposed of; under the FIFO approach, inventory from the previous version would be consumed before newly produced inventory

<!-- P0366 -->
DHL was expected to send inventory-status notifications at each stage, including receipt, quarantine, quality approval, and movement to freely available stock. Once quality released the material, DHL would update the ERP-visible inventory so demand planning could identify the quantity available at each DHL distribution center

<!-- P0367 -->
The participants clarified that inventory held in a non-nettable location would not be included in MRP calculations, while inventory in quarantine would be considered available supply against demand. Once released from quarantine, reserved quantities would be excluded from planning and only the remaining free inventory would be available as ATP

<!-- P0368 -->
The discussion compared the proposed DHL quarantine process with SAP inventory statuses. Quarantine was understood as a receiving or inspection state rather than freely available stock, similar to inventory awaiting inspection, while blocked inventory generally represented material held because of a quality issue

<!-- P0369 -->
Finished goods were expected to be received into a DHL quarantine warehouse and represented in the systems through EDI messages. DHL would first record receipt and inventory, then send a subsequent EDI update when quality approval moved the material into the fulfillment warehouse and made it available for distribution

<!-- P0370 -->
The participants noted that when DHL scanned material during movement, the system needed to distinguish a location change from inventory availability. They discussed using an in-transit inventory bucket so goods moving from the contract manufacturer to DHL would remain visible without being treated as available stock prematurely

<!-- P0371 -->
The participants identified a visibility gap between QMS product acceptance and Dynamics 365. Although QMS could indicate that 1,000 units were ready, the ERP system would not yet show the quantity as available or in quarantine, creating a risk that forecasting and supplier planning could trigger unnecessary replenishment

<!-- P0372 -->
The team highlighted a planning risk if released inventory was not visible in the ERP system. For example, if 1,000 units were released but remained invisible, weekend ERP planning could generate another 1,000 units of demand and cause unnecessary replenishment; the inventory therefore needed to be visible as non-nettable or in-transit until DHL received and accepted it

## Refurbishment

<!-- P0374 -->
The participants confirmed that Heartstream did not currently sell refurbished products through DHL or maintain a refurbishment model, although refurbishment could be reconsidered in the future

## Quality Management

<!-- P0376 -->
The quality-approval process was currently partly offline: the QMS team communicated quantities and approvals outside the system, which limited visibility into how many units were awaiting inspection and when released inventory became available. The participants identified this lack of real-time quarantine and quality-status visibility as a process gap

<!-- P0377 -->
Tami explained that the current product-release process was cumbersome and inefficient. She identified Viva’s batch-release workflow as the preferred option to explore, while noting that Dynamics 365 would introduce additional validation requirements and that contract-manufacturer systems might differ

<!-- P0378 -->
The participants identified unresolved integration and ownership questions, including how Viva would associate quarantine stock with the correct purchase order, how product-acceptance status would reach Dynamics 365, and whether the contract manufacturer or DHL would generate the advance shipping notice. One possible approach was for DHL to send an ASN against the purchase order, after which the information could support invoicing

<!-- P0379 -->
The proposed process distinguished between receiving and ASN as alternative inventory events. If the process used receiving, HeartStream could receive the full purchase order, wait for quarantine release, and then automate invoicing once inventory became available; if it used ASN, the contract manufacturer’s post-release notification would make the material available for DHL fulfillment. The participants noted that the selected approach needed to preserve visibility of the purchase-order connection, particularly in Europe where orders could otherwise become orphan records

<!-- P0380 -->
The participants identified a remaining communication requirement between the contract manufacturer and the quality team. The contract manufacturer would need to signal that material was available, while the quality team would validate the paperwork and complete the release process before the ASN or receiving event made the inventory available for downstream DHL control and fulfillment

<!-- P0381 -->
The participants agreed that an ASN should not be triggered until the QMS process was complete. After quality approval, the contract manufacturer would send the ASN to Heartstream and DHL, enabling shipment processing and payment while the material remained unavailable for demand planning until the appropriate inventory status was established

<!-- P0382 -->
The participants discussed a potential DHL-side rework process for hold, relabeling, or similar activities. DHL could move affected inventory into its own quarantine, notify the ERP system so the virtual inventory moved from free hold to quarantine, and return it to free hold after completion through an internal transfer order. A standard operating procedure would be needed for recurring work such as relabeling, while unique activities would require a one-time deviation process

<!-- P0383 -->
Follow-up tasks

<!-- P0384 -->


<!-- P0385 -->
Thank you,
