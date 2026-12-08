# The families of tools

First pass, 2026-11-23. For each family: what exists now, why it was made, what it holds in the terms of [theory.md](theory.md), where it overlaps, and which patterns it freezes into software (ids from [patterns.md](patterns.md)).

## How far to trust this file

- **Recalled, not looked up:** product names, owners, dates and origins. Vendors rename and merge often.
- **Fetched on 2026-11-23:** the "in its own words" lines, from each vendor's own page, by a helper in one pass. They are quoted as the helper returned them, and some are cut short ("…"). The assistant did not re-read the pages.
- **Not reached (7 of 29):** PTC Codebeamer, PTC Windchill, Oracle Primavera P6, ServiceNow and SAP S/4HANA refused the request. etq.com now redirects to octave.com. The Palantir Warp Speed page had no text.
- **These are sales pages.** A tool's reference documentation says more about what it really holds. That has been read for two tools only, ERPNext and the SysML v2 interface, in the third pass (numbers in the log, which is kept privately; the scripts are in [../scripts](../scripts/)).

## What every family has in common

The same skeleton, whatever the tool is for:

- items with an identifier
- a form with typed fields
- states, with an approval step
- an owner and an assignee
- links to other items
- revisions
- attachments and comments
- notifications
- reports and dashboards
- permissions
- import, export and an interface for programs

On top of the skeleton each family adds two things of its own: a content model (what its forms ask) and an engine (what it can compute that the others cannot).

| Family | Its engine |
|---|---|
| Mechanical and electronic design | geometry, layout |
| Analysis | solvers |
| System models | consistency of structure and behavior |
| Requirements | trace and change impact |
| Product data | where-used, which version applies to which unit |
| Resource planning | what to order when, costing, posting to ledgers |
| Shop floor | enforcing the route, the history of each unit |
| Scheduling | the critical path |
| Build pipelines | running builds and tests |
| Supply planning | balancing demand and supply |
| Operations | queries over time series, alerts |

## The same thing in many tools

This is where the overlap is. Each real thing below is kept in several tools at once, under a different name, state and version in each. Integration is the cost of reconciling those.

| The real thing | Where a copy lives |
|---|---|
| Part and bill of materials | design tool (assembly), product data (engineering bill), resource planning (manufacturing bill, item master), shop floor (as built), maintenance (as maintained), supplier portal |
| Requirement | requirements tool, system model, specification document, contract, test case, story in an issue tracker, compliance spreadsheet |
| Change | change order in product data, engineering change in resource planning, ticket, commit and pull request, change control in quality, contract modification |
| Task | schedule activity, issue, work order, shop-floor job, workflow step in every tool, personal to-do, calendar entry, flagged email |
| Defect | nonconformance report, shop-floor discrepancy, bug, failure report, corrective action request to a supplier, customer complaint, incident ticket, chat thread |
| Test result | test system report, verification status in the requirements tool, inspection record, shop-floor data collection, notebook, PDF in product data |
| Risk | risk register, failure-mode sheet, hazard log, schedule risk analysis, review slides |
| Decision | meeting minutes, email, board record, approval signature, ticket transition, slide |
| Person and role | personnel system, directory, employee record in resource planning, operator certification, user list and roles in every tool, timesheet |
| Supplier | vendor master, supplier management, approved supplier list, contracts, government registration |
| Document | product data, controlled documents in quality, shared drive, contract deliverable, email attachment |
| Hours | timesheet, schedule actuals, shop-floor labor booking, ticket work log, calendar |
| Status | computed separately by every tool, each from its own copy |

## What the vendors' own pages show

From the 22 pages reached. The counts are the assistant's reading of short quotes and feature lists.

1. **Each describes itself as the place where things join up.** Ten of the 22 use such a word in their one-line statement: one platform, one shared place, unified, integrated, connected, connects, connective tissue, digital thread, align.
2. **Each claims more than its family.** At least 13 of the 22 list capabilities that belong to a neighboring family. A requirements tool reaches to release. A procedures tool reaches to planning, building, testing and sustaining. A shop-floor tool lists quality, supplier quality and maintenance. A contractor's accounting system lists capture, proposals, manufacturing and supply chain.
3. **Fourteen of the 22 name AI or agents** in the headline or the first features listed. Each of those agents sits on one tool's records.

The assistant's reading: every vendor sees the loops pass through its own records and reaches for the rest, and none can get there from inside one content model.

| Product | In its own words | Named on the page from other families |
|---|---|---|
| IBM DOORS Next | "A scalable, web-based solution designed to optimize communication and collaboration among teams and stakeholders…" | AI automations; configuration and variant management |
| Jama Connect | "Increase product velocity from requirements management to release with AI-Driven Development across disciplines." | spec-driven development; compliance; integrations |
| Dassault CATIA Magic | "The No Magic solutions are integrated on the 3DEXPERIENCE platform to develop a best-in-class Model-based System Engineering…" | software architecture; collaboration |
| Siemens Teamcenter | "Plan, develop and deliver innovative products with Teamcenter software." | digital twin; AI; Copilot |
| Atlassian Jira | "Bring design, marketing, HR, operations, and engineering into one shared place to plan work, track progress…" | agents; program management |
| Deltek Costpoint | "Deltek Costpoint delivers intelligent enterprise resource planning (ERP) built for government contracting, aerospace…" | time and expense; capture and contracts; proposals; manufacturing; supply chain |
| Siemens Opcenter | "Opcenter is a unified manufacturing operations management (MOM) solutions portfolio, enabling digital software…" | quality management; planning and scheduling |
| iBase-t Solumina | "Solumina MES gives technicians, supervisors, and plant managers access to real-time digital data and integrated systems." | supplier quality; quality management; maintenance; AI |
| First Resonance ION | "Discrete manufacturers rely on ION, by First Resonance to move from prototype to production with speed and control." | traceability; quality; compliance; supply chain |
| Kinaxis Maestro | "Maestro is the AI-powered platform for supply chain planning and decisioning." | scheduling; inventory |
| NI TestStand | "TestStand is off-the-shelf test management software for validation and production test…" | report generation; an AI assistant |
| Nominal | "Hardware teams capture their data and context in Nominal, then build on top: live analysis, custom tools, and agents…" | procedures; monitors; agent connector |
| HackerOne | "Eliminates exploitable risk with continuous discovery, validation, prioritization, and remediation at AI scale." | continuous testing; remediation; code |
| GitHub Actions | "GitHub Actions is a continuous integration and continuous delivery (CI/CD) platform that allows you to automate your build…" | none |
| IBM Maximo | "IBM Maximo® Application Suite is a unified asset and facilities management solution that brings maintenance, inspections…" | field service; inventory; health, safety and environment |
| Epsilon3 | "Epsilon3 is the operations platform for complex hardware. Plan, build, test, operate and sustain on one connected platform." | planning; build; test; issues and nonconformance |
| Sift | "Bring your hardware data into one platform, from development through live operations." | test and validation; manufacturing; live operations |
| Istari Digital | "Istari Digital connects engineering data across fragmented digital environments in critical industries…" | certification and compliance |
| Intercax Syndeia | "Syndeia® is the digital thread platform for integrated digital engineering." | configuration management; reports |
| Violet Labs | "Violet is the home base for your engineering team and the connective tissue for your data." | requirements management; workflows; dashboards |
| Flow Engineering | "Requirements management and AI agents that continuously align CAD, simulation, code, and test." | mass, cost and power budgets; architecture; branching and merging; compliance |
| Trace.Space | "Trinity is the AI harness to accelerate hardware R&D." | test management; variant management; compliance |

---

## The families

### 1. Direction: strategy, portfolio, goals, market knowledge, financial planning
- **Exists:** goal trackers (WorkBoard, Lattice), portfolio and roadmap tools (Planview, Jira Align, Aha!, Productboard), financial planning (Anaplan, Workday Adaptive Planning, Pigment), business intelligence (Power BI, Tableau, Looker), market data (PitchBook, CB Insights, AlphaSense, Gartner; for defense and space Janes, BryceTech, Novaspace). In practice mostly spreadsheets and slides.
- **Made because:** leaders cannot see the whole organization or the market directly. Management by objectives dates from the 1950s and objectives and key results from Intel in the 1970s.
- **Holds:** the top-level asks, reports and guesses about outside parties (customers, rivals, regulators), and how money is split.
- **Overlaps:** planning (a roadmap item is an early schedule entry), finance (budget), requirements (a roadmap item is an unrefined requirement).
- **Patterns:** A1, A4, A5, C8, E8.

### 2. Getting the work: customers, proposals, pricing, contracts
- **Exists:** customer records (Salesforce, HubSpot, Microsoft Dynamics 365), government opportunity data (SAM.gov, Deltek GovWin), proposal tools (Responsive, Loopio), cost estimating and pricing (SEER, TruePlanning, ProPricer), contract management (Icertis, Ironclad, DocuSign).
- **Made because:** a sale is a long loop with a stranger, and salespeople leave and take the history of the account with them (Siebel 1993, Salesforce 1999).
- **Holds:** asks from outside (an opportunity, a request for proposal), promises to outside (a quote, a proposal, a contract), and the terms of acceptance.
- **Overlaps:** the contract's statement of work is the top of the requirements tree, its price the top of the cost tree, its delivery date the top of the schedule.
- **Patterns:** B7, A2, A3, C2.

### 3. Needs and requirements
- **Exists:** IBM DOORS and DOORS Next, Jama Connect, Siemens Polarion, PTC Codebeamer, Perforce Helix ALM, Visure, Modern Requirements, Innoslate, 3SL Cradle. Newer: Flow Engineering, Trace.Space, Valispace (now inside Altium). Light and open: ReqView, StrictDoc, Doorstop, Sphinx-Needs. Exchange format: ReqIF. Standards libraries: Accuris Engineering Workbench, ASSIST for United States military specifications. In practice very often Word and Excel.
- **Made because:** on large defense and space programs nobody could show that every clause of the contract had been designed to and tested. DOORS came from a British firm, QSS, in the early 1990s.
- **Holds:** asks, their breakdown and flow-down, links to checks, frozen versions.
- **Leaves out:** who is bound and by when (planning), and the evidence itself (test systems).
- **Overlaps:** test management (verification status), system models (requirement elements), product data (requirement objects), issue trackers (stories), contracts.
- **Patterns:** C1, C2, C3, C5, G2, G3.

### 4. Architecture and system models
- **Exists:** Dassault CATIA Magic (its page says Cameo Systems Modeler was renamed CATIA Magic Cyber Systems Engineer), IBM Rhapsody, Sparx Enterprise Architect, Eclipse Capella, Eclipse Papyrus, SysON, MathWorks System Composer, Vitech GENESYS, Innoslate. Languages: SysML v1 (2007) and SysML v2 (adopted 2025) with its programming interface. Enterprise architecture: UAF, ArchiMate, TOGAF.
- **Made because:** documents describing structure and behavior contradicted each other and nobody could check. INCOSE's 2007 vision called for the model to be the source.
- **Holds:** definitions of things and behavior, their parts and connections, what is allocated to what, and (in v2) require, satisfy and verify as model elements.
- **Leaves out:** the third pass found no field for author, time, status, approval, confidence or reason on any SysML v2 element.
- **Overlaps:** requirements tools, design tools (parts), analysis (parameters), product data (structure).
- **Patterns:** B1, B2, C2, C3, C4.

### 5. Detailed design and analysis
- **Exists:** mechanical design (CATIA, NX, Creo, SolidWorks, Inventor, Fusion, Onshape), electronic design (Altium, Cadence, Siemens Xpedition, KiCad), software editors and compilers. Analysis: Ansys (now part of Synopsys), Siemens Simcenter and Altair, Abaqus, Nastran, COMSOL, MATLAB and Simulink, STK, GMAT. Design exploration: ModelCenter, OpenMDAO.
- **Made because:** drawing by hand was slow and could not be checked for fit, and testing every option was unaffordable.
- **Holds:** the definition of the thing in full detail (geometry, schematic, code), and predicted reports (analysis results).
- **Its engine:** geometry, solvers, compilers. This is where the content of a design lives, and the theory does not replace it.
- **Overlaps:** product data (files and structure), system models (structure), test (predicted against measured).
- **Patterns:** C8, C9, G8.

### 6. Product data, configuration and change; version control
- **Exists:** Siemens Teamcenter, PTC Windchill and Arena, Dassault 3DEXPERIENCE (ENOVIA), Aras Innovator, SAP and Oracle product lifecycle modules, Autodesk Fusion Manage and Vault, Duro, OpenBOM, Propel. For software: Git (GitHub, GitLab, Bitbucket), Perforce, artifact and package stores, software bill of materials formats (SPDX, CycloneDX).
- **Made because:** the missile programs around 1960 could not tell which changes were in which missile, which produced configuration management. In the 1980s design tools produced files nobody could keep straight, which produced product data management. In 2005 the Linux kernel needed version control that worked without a center, which produced Git.
- **Holds:** which definition is in force, its history, who approved each change, and which units it applies to.
- **Overlaps:** resource planning (item master, bill of materials), shop floor (as built), quality (document control, change), requirements (frozen versions).
- **Patterns:** C5, C6, G3, G5, G8.

### 7. Planning and tracking work
- **Exists:** schedulers (Oracle Primavera P6, Microsoft Project, Deltek Open Plan), earned value (Deltek Cobra, Empower), issue trackers and boards (Jira, Azure Boards, GitHub Issues, Linear, Trello), work management (Asana, Monday, Smartsheet, ClickUp, Notion, Airtable), service and workflow (ServiceNow, Jira Service Management, BMC Helix), process automation (Appian, Pega, Power Automate).
- **Made because:** in 1957 and 1958 chemical plant projects and the Polaris program had thousands of dependent tasks and no way to see what drove the end date (critical path, PERT). In 1967 the Department of Defense could not tell whether money spent matched work done (earned value). Software teams needed to track bugs (Bugzilla 1998, Jira 2002). Computer departments needed to route requests (ITIL 1989).
- **Holds:** promises (who, what, by when), their order, the queue, percent complete.
- **Overlaps:** every other tool has its own task list and workflow; work orders; change tasks in product data; personal to-do lists.
- **Patterns:** F3, B5, B3, D2, C11, E7.

### 8. Making: resources, materials, shop floor, build pipelines
- **Exists:** resource planning (SAP S/4HANA, Oracle Fusion and NetSuite, Microsoft Dynamics 365, Infor, Epicor, IFS, Deltek Costpoint for United States government contractors, Odoo, ERPNext). Shop-floor execution (Siemens Opcenter, iBase-t Solumina, DELMIA Apriso, Rockwell Plex, Critical Manufacturing, Tulip, First Resonance ION). For software, build and release pipelines (GitHub Actions, GitLab CI, Jenkins, Buildkite, Argo) and infrastructure as code (Terraform, Ansible). SpaceX and Tesla are reported to run systems they wrote themselves.
- **Made because:** in the 1960s factories could not work out by hand what to order when from a bill of materials (material requirements planning). Accountants needed one set of books across purchasing, stock and sales (the name ERP dates from 1990). Shop floors needed to enforce the route and record each unit (execution systems, 1990s). Software teams found that integrating rarely meant integrating painfully (continuous integration, late 1990s).
- **Holds:** ledgers of material, money and capacity; orders, which are asks and promises between departments and companies; the definition of each operation and the record of each run.
- **Checked earlier:** ERPNext's 84 official record types sort into require, commit, report and the other acts with two left over, and 23 of 58 statement types store how much of the statement has been answered ([../scripts/third_pass_erp_acts.py](../scripts/third_pass_erp_acts.py)).
- **Overlaps:** product data (bill of materials, change), quality (inspection, nonconformance), planning (work orders against the schedule), finance.
- **Patterns:** C8, C2, C6, D1, D2, D3, D9.

### 9. Supply chain
- **Exists:** planning (Kinaxis Maestro, o9, SAP IBP, Blue Yonder), sourcing and supplier management (SAP Ariba, Coupa, Jaggaer), shipment visibility (project44, FourKites), aerospace supplier collaboration (Exostar), part data and obsolescence (SiliconExpert, Z2Data), electronics buying (Cofactr), trade screening (Descartes).
- **Made because:** swings in demand grow as they pass up a chain (Forrester 1961), and a missing part three tiers down stops the line.
- **Holds:** asks and promises across companies, lead times, stock, reports on suppliers.
- **Overlaps:** purchasing in resource planning, supplier quality, contracts.
- **Patterns:** B7, B8, A9, C8.

### 10. Checking: test, inspection, verification, security testing
- **Exists:** test management (Jama, Xray, TestRail, Zephyr, Polarion), test execution (NI TestStand and LabVIEW, dSPACE, Vector, pytest and similar), hardware test data (Nominal, Sift), measurement (coordinate measuring machines with PC-DMIS or PolyWorks; the QIF format), code analysis (SonarQube, CodeQL, LDRA, VectorCAST), dependency scanning (Snyk, Dependabot), bug bounties (HackerOne, Bugcrowd).
- **Made because:** an ask means nothing until someone shows it is met, and the maker is not believed on their own word.
- **Holds:** the definition of each check, each run, the result, and what it answers.
- **Overlaps:** requirements tools (verification status), quality (inspection records), shop floor (data collection), build pipelines (test runs).
- **Patterns:** C3, C4, D8, D9, E12.

### 11. Quality
- **Exists:** ETQ Reliance, MasterControl, Veeva Vault Quality, Honeywell TrackWise, Intelex, Greenlight Guru, Arena, 1factory, Net-Inspect. Methods: nonconformance reports, material review boards, corrective and preventive action, 8D, audits, control charts. Standards: ISO 9001 (1987), AS9100 (1999).
- **Made because:** buyers, the military first, needed assurance that a supplier's process was under control and not only its product. Control charts date from the 1920s.
- **Holds:** mismatches, the exit taken, the cause, the change to the process, and audits of whether procedures are followed.
- **Overlaps:** shop floor (discrepancies), issue trackers (bugs), product data (change, deviations), supplier management, document control, training records.
- **Patterns:** E1, E2, E3, E4, D4, D5, D6, D7, A7, E12.

### 12. Risk, safety, reliability
- **Exists:** risk registers (Riskonnect Active Risk Manager, Deltek Acumen Risk, Primavera Risk Analysis, spreadsheets), reliability and failure analysis (ReliaSoft, Relyence, Isograph, Ansys medini analyze), failure-mode tools (APIS IQ), hazard tracking systems, failure reporting systems. For cybersecurity, eMASS in the United States Department of Defense and compliance tools (Archer, Vanta, Drata).
- **Made because:** failures in weapons and aircraft that could not be tolerated had to be foreseen on paper: failure mode analysis (1949), fault trees (about 1961, for Minuteman).
- **Holds:** reports about the future with a likelihood and a cost, promises that take effect if the thing happens, and accepted risks with who accepted them.
- **Overlaps:** requirements (safety requirements), quality (failures that did happen), planning (schedule risk), review slides.
- **Patterns:** C12, C10, E9, G9.

### 13. Operating and sustaining
- **Exists:** procedures and mission operations (Epsilon3, OpenC3 COSMOS, Yamcs), software operations (Datadog, Grafana, Splunk, Sentry; PagerDuty, incident.io), maintenance and assets (IBM Maximo, SAP, IFS, Ramco, AMOS; UpKeep, Fiix), field service (ServiceMax, Salesforce Field Service), technical manuals (S1000D), customer support (Zendesk, ServiceNow), product analytics (Amplitude).
- **Made because:** equipment outlives the people who built it and meets conditions nobody tested. Maximo dates from 1985, and site reliability engineering from Google in the early 2000s.
- **Holds:** reports from units in use, procedures and their runs, work orders on units, and each unit's configuration as maintained.
- **Overlaps:** shop floor (procedures), quality (failures), product data (as maintained), issue trackers (incidents).
- **Patterns:** C14, C6, C15, D1, D4.

### 14. People and access
- **Exists:** personnel systems (Workday, SAP SuccessFactors, UKG, ADP), hiring (Greenhouse, iCIMS), learning and certification (Cornerstone), identity and access (Microsoft Entra, Okta), personnel security in United States defense work (DISS), timekeeping (Deltek Time and Expense, Toggl, Harvest).
- **Made because:** payroll and employment law first, then the question of who may do, decide and see what.
- **Holds:** who the actors are, their roles, what each is qualified and permitted to do, and their hours.
- **Overlaps:** every tool keeps its own user list, roles and permissions. Shop-floor systems keep operator certifications. Timesheets feed billing.
- **Patterns:** B5, F7, F9, A8, E11.

### 15. Money
- **Exists:** the general ledger inside every resource planning system, QuickBooks for small firms, project cost and billing (Costpoint, Unanet), payroll, audit.
- **Made because:** the oldest written records we have are accounts of goods and debts. Double entry, described in print in 1494, makes every movement balance.
- **Holds:** the ledger of what is conserved, in one unit.
- **Overlaps:** resource planning, timekeeping, contracts, earned value.
- **Patterns:** C8, G5, B3.

### 16. Speech: documents, slides, spreadsheets, mail, chat, meetings
- **Exists:** Microsoft 365 (Word, Excel, PowerPoint, Outlook, Teams, SharePoint), Google Workspace, Slack, Zoom, Confluence, Notion, shared drives, controlled-document systems (OpenText, M-Files), drawing tools (Visio, Lucidchart, Miro), search and assistants (Glean, Microsoft Copilot).
- **Made because:** people speak in sentences, and it costs nothing.
- **Holds:** everything, without structure. Most asks, promises, reports and decisions are made here first, and only some are copied into the tools above.
- **Overlaps:** with all of them. This is where the loops actually run when the formal tool costs too much to use.
- **Patterns:** G10, G4, F2, F4.

### 17. Personal: notebook, to-do list, calendar
- **Exists:** paper, OneNote, Obsidian, Notion, to-do applications (Todoist, Things, Outlook tasks), calendars, personal time trackers.
- **Made because:** one person's attention and memory are limited too.
- **Holds:** one person's promises, notes and attention. It is the only record whose reader is its writer.
- **Overlaps:** every task assigned in any tool above also lives here, or is forgotten.
- **Patterns:** F1, F2, F3, F6, E11.

### 18. Integration: the digital thread
- **Exists:** link managers (Intercax Syndeia; the OSLC standard), integration hubs (Planview Hub, OpsHub, MuleSoft, Workato, Zapier), data platforms (Palantir Foundry and Warp Speed, Snowflake, Databricks), model sharing (Istari Digital, OpenMBEE), engineering layers across tools (Violet Labs), exchange standards (STEP, ReqIF, the SysML v2 interface, the Asset Administration Shell), and since 2025 connectors that let AI agents call a tool (Model Context Protocol servers).
- **Made because:** the same thing is recorded in four to eight tools, each with its own name, state and version.
- **Holds:** links between other tools' records, or copies of them.
- **Patterns:** G8, G3, B2.

### 19. Rules and records between organizations
- **Exists:** regulators and certifiers and their systems. Registries (SAM.gov for who may contract with the United States government; package registries for software). Shared failure records (aviation safety reporting, GIDEP for parts, CVE for software vulnerabilities, NASA's public lessons learned). Performance records (CPARS for United States contractors). Standards bodies (ISO, SAE, IEEE, INCOSE, OMG). Open-source foundations.
- **Made because:** failures harm outsiders, and the same failure recurs across organizations that never talk.
- **Holds:** asks with outside owners, shared reports, and who is in good standing.
- **Patterns:** A7, A8, A9, A11.

### 20. Finding out: research and experiments
- **Exists:** laboratory notebooks on paper and electronic, computational notebooks (Jupyter), experiment tracking for machine learning (MLflow, Weights & Biases, DVC), model and data hubs (Hugging Face), reference managers (Zotero), preprint servers and journals.
- **Made because:** an experiment that cannot be repeated teaches nothing, and results get lost.
- **Holds:** questions, the definition of each experiment, each run, and what was found.
- **Overlaps:** test systems, version control, documents.
- **Patterns:** C9, D1, G4, G9. See also "Does not fit yet" in [patterns.md](patterns.md): work with no ask.

---

## A second generation

Since about 2018 a second generation of tools has appeared for companies building hardware fast: First Resonance ION (factory), Epsilon3 (procedures and operations), Sift and Nominal (test and telemetry data), Flow Engineering and Trace.Space (requirements), Violet Labs and Istari Digital (links across tools), Duro (product data), Cofactr (buying parts). Several were founded by engineers who had left SpaceX (recalled: First Resonance, Epsilon3, Sift). Their pitch is that the older tools were built for slow programs and closed data.

Their own pages show them growing toward each other the same way the older vendors did. Epsilon3 now says "plan, build, test, operate and sustain". Flow lists budgets, architecture and compliance. Nominal lists procedures.

## A longer list (added 2026-11-25)

The owner asked for the list of what exists to be exhaustive, and said the tools themselves are the stories. A longer list, about 1,600 names in 21 families, is in [../harness/REGISTRY.md](../harness/REGISTRY.md), with a first list of engines, the exchange standards, the forms that outlast tools, the same loop in ten other trades, and eight things no tool keeps. All of it is recalled. It adds three things to this file:

- **The skeleton is sold bare.** Low-code platforms sell items, states, forms and permissions with no content model, and other vendors build product data tools and quality systems on top of them.
- **Carrying between tools has been sold four times:** fixed message formats, middleware, software robots, and now assistants (pattern F11).
- **A twenty-first family exists, against opponents:** intrusion, insider threat, fraud, investigation. The owner put it out of scope.

Three tools now have a harness, which is a description in one fixed form written for an agent that has to operate the tool ([../harness/products](../harness/products/)). Two were checked against installed copies.

## Not yet looked at

- The seven pages that could not be read.
- The reference documentation of one tool per family, the way ERPNext and the SysML v2 interface were read. That is the real test of what each one holds.
- The families named as possibly missing on 2026-11-23 (facilities, health and safety, legal, marketing, training) now have names in the registry and no reading behind them.
