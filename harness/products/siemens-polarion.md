# Siemens Polarion

Sold as Polarion ALM, Polarion Requirements and Polarion QA.

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every address below is a lead: try it read-only first.

## At a glance

- **Family:** 3, needs and requirements. Also holds tests, defects, risks and plans.
- **Memory for:** work items of any configured type, written and read through documents, with every change kept as a revision.
- **Engine:** workflow with conditions on each move; suspect flags; comparison of any two revisions.
- **Speak to it:** a web interface returning JSON in recent versions, an older SOAP interface, and a query language taken from the Lucene search library.
- **Unlike its family:** the store is a Subversion repository. Each work item is a small XML file, so nothing is ever lost and every state of the whole project can be recovered by revision number.

## Made because

Polarion Software, founded in 2004 with roots in Germany and Prague, built a tracker for software teams on top of the version control they already trusted. It grew into requirements and test management for German car suppliers and medical device makers, who needed the chain and liked a document that was also a set of records. Siemens bought it in 2015 to sit beside Teamcenter.

## What it holds

- **Project > work items.** Types are configured (requirement, test case, defect, task, risk and more). Id such as `PRJ-123`. Fields, custom fields, a status with a workflow.
- **LiveDoc:** a document whose paragraphs are work items mixed with free text. Editing the document edits the items. Documents live in spaces.
- **Links between work items** with a role (parent, refines, verifies, implements, relates to), a suspect flag, and optionally a fixed revision of the target.
- **Revisions:** every save is a Subversion revision. A baseline is a named revision.
- **Test runs** with a record per test case; plans (releases and iterations); approvals and signatures on items and documents.
- **Variants:** a document can be branched and reused, with items shared or copied.
- **Collections:** a set of documents at fixed revisions.

**Ask the tool what it holds:** the project's configuration lists types, fields, link roles and workflows. Through the interface, read one work item with all fields and its links, and the project's enumerations.

## The six things

As the family, with one gain: because the store is version control, "when" and "who" are complete for every field of every item, back to the start.

## Exits

Per installation, through the workflow: each move between statuses can demand fields, a signature or a role. Resolution is a separate field from status on defect-like types. A failed test record can create a linked defect.

## Speak to it

- **JSON interface** (versions from about 2022, and it must be switched on): `GET /polarion/rest/v1/projects/<project>/workitems?query=<Lucene>&fields[workitems]=@all`, with a personal access token sent as `Authorization: Bearer`.
- **Query language:** Lucene, not SQL. `type:requirement AND status:approved AND NOT HAS_VALUE:resolution`.
- **SOAP interface** on older servers: session, tracker, project and test management services under `/polarion/ws/services/`.
- **Round trips** through Word and Excel are a built-in feature, and ReqIF for exchange.
- The Subversion repository can be read directly. Never write to it directly.

Things an agent gets wrong:

- Getting almost nothing back, because the JSON interface returns few fields unless `fields[...]` asks for them.
- Writing SQL where Lucene is expected.
- Reading the head revision when the question is about a baseline.

## Hollow use

As the family, and:

- The Word round trip is the real workflow, and the tool is where the result gets stored.
- Workflow moves with required signatures, signed by one account for everyone.
- Suspect flags switched off on link roles where they were inconvenient.

## Skip

Wiki pages, report widgets and their scripting, time tracking, and the build features.

## Without it

As the family. The revision store shows that a full history of everything costs little when each record is small text.

## Probes

None. Not installed here. First reads on a real one: `GET /polarion/rest/v1/projects`, then one work item with `fields[workitems]=@all`.
