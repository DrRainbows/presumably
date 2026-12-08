# 18. Integration and data

## Status

Recalled on 2026-11-26 from the assistant's memory of the family. Checked the same day on this machine: the Google Cloud command line is installed with its BigQuery tool, and a few public vocabularies were read over the network (the product files say which). No database server, pipeline tool or message broker named here is installed.

## At a glance

- **Memory for:** copies, and the rules for making them. What in one tool corresponds to what in another. The flows that move data and the messages in transit. The copies gathered for analysis. The one agreed identity of a customer, supplier or part across systems. What data exists, what it means, who owns it and who may see it. Facts held as nodes and links. Shared vocabularies. What an assistant should recall. And the agreed ways for an assistant to reach a tool.
- **Its part of the loop:** none of its own. It carries statements between the tools where the loops live. The family is pattern F11 (a person carries it between the tools) done by machine.
- **Engine:** connectors; mapping and transformation; scheduling; queues with guarantees of delivery; query engines; matching and merging of duplicates; reasoning over vocabularies; and search by similarity.
- **Who uses them:** integration engineers, data engineers, analysts, the keepers of engineering tool chains, data stewards, ontologists, and people who build assistants.
- **Read this file when:** a sync between tools, a pipeline, a queue, a warehouse table, a master record, a catalogue entry, a knowledge graph, an ontology, a store of embeddings or a protocol for assistants is in play.

## Made because

Every tool keeps its own copy under its own names. The same part, requirement or customer exists in five. Each decade has brought a new way to join them: standard messages between companies in the 1970s; nightly loads into a warehouse in the 1990s; a central bus and a master record in the 2000s; hosted connectors, streams and cloud warehouses in the 2010s; links between engineering tools, stores for assistants and protocols for assistants in the 2020s. Each promised an end to copying and added a copy.

## What these tools hold

- **Links between engineering tools:** a record that an item in one tool relates to an item in another, with the kind of relation, who made it and when, and whether the two ends have drifted apart since.
- **Translations of design data:** the model in another format, and a report of whether the shape and the annotations survived.
- **Integrations:** flows made of a trigger, steps and field-to-field mappings; the stored credentials they run under; and a history of runs with errors and retries.
- **Message pipes:** topics or queues; messages with a key, a body and a time; each reader's position; and a place for messages that failed.
- **Software robots:** scripts that work a screen as a person would, a queue of items to work, and logs.
- **Pipelines:** what to copy from where; transformations, usually as queries; a schedule; the history of runs; tests on the data; and the line of descent of each table.
- **Data platforms:** tables and their columns, views, past states, grants, and a log of who queried what.
- **Master data:** the agreed record of one customer, supplier or item; the source records matched to it; for each field, which source won; and a queue of doubtful matches for a person.
- **Catalogues:** each dataset with a description, an owner, its line of descent, its sensitivity, and the rules for who may see it.
- **Graphs and ontologies:** facts as nodes and links, or as three-part statements; the classes and rules of a vocabulary; facts inferred from them; and shapes that data must satisfy.
- **An assistant's stores:** pieces of text with a numerical fingerprint and some labels; and in a few, facts with the time they were true.
- **Protocols:** descriptions of the tools an assistant may call, and the states of a task passed between assistants.

**Ask the tool what it holds.** Nearly every member describes itself: a database has tables about its tables, a pipeline tool has a file listing its whole graph, a graph has its schema.

## The six things

| Thing | In this family |
|---|---|
| Kind (ask, promise, report) | Mostly lost in transit. In a warehouse everything is a row, which is a report of what the source said when it was loaded. Standard messages between companies keep the kind in the message type. |
| Who, and with what authority | The integration's own account. After a sync, the target tool's history says a robot wrote it, and the person who did is gone unless the flow carries the name across. |
| When | At least three times: when it happened, when the source recorded it, when it was loaded. |
| Basis | The family's real gift: the line of descent. Which output came from which inputs by which code. |
| What it answers | The link records between tools are exactly this. |
| Who may read | The central hazard. Copying data out of a tool copies it out of that tool's permissions, and the store it lands in has its own, usually coarser. |

## Exits

- **Both ends of a sync changed:** one side wins by rule, or a person decides.
- **A message failed:** retried, set aside in a queue of failures, or dropped.
- **A test on the data failed:** the pipeline stops, or a warning is logged and ignored.
- **A doubtful match:** a person merges the records or keeps them apart.
- **A link marked suspect after a change:** reviewed and cleared, or left suspect.

## Speak to them

SQL above all, the most durable interface on the registry. REST interfaces. Query languages for graphs. The wire protocol of the most used message log, which other products now imitate. And for assistants, the Model Context Protocol.

Things an agent gets wrong:

- **Treating the copy as the source.** Ask how old it is and where the truth is kept.
- **Writing to a copy,** where the next sync erases it; or to a source through an integration, where it fans out to every connected system.
- **Triggering a flow or a robot.** It acts in other systems.
- **Reading from a queue.** In some brokers, reading a message takes it away from its real reader.
- **Running a query that costs money.** Hosted platforms bill by the data scanned or by the time a cluster runs.
- **Joining on names, not keys,** and counting rows that a join has multiplied.
- **Assuming a message arrives once and in order.**
- **Reading a nearest match as a fact.** A search by similarity always returns something, and never "not found".
- **Surfacing what the asker may not see.** A store built for an assistant ignores the source's permissions unless it was built to carry them.

## Same thing elsewhere

Everything here is the same thing elsewhere. That is what the family is.

## Patterns frozen in

F11 (a person carries it between the tools), done by machine. G8 (point, do not copy), as links by address, set against sync, which copies. G3 (a name that does not change), as master data and web addresses for things. G7 (computed, not stored), as tables defined by queries. G4 (who said it, when, on what basis), as the line of descent. C6 (which definition, which unit, as of when), as glossaries and vocabularies of units. A9 (a standard cut makes a market). B2 (agree at the cut), as the schema agreed between two teams. A8 (a wall around what may be known). D4 (stop the line), as a failed test that halts a pipeline. E4 (the fix moves downstream): data cleaned in the warehouse and never at its source. G10 (a form is a theory): an ontology is a theory written out. G14 (fix the envelope, leave the content), in the protocols for assistants.

The practice the family was made to carry: say once what a thing is and what it is called; point to it and do not copy it; when a copy must be made, record from where, when and by what rule; agree at each boundary what the data means; test it as it crosses; and carry the permissions with it.

## Hollow use

Signs visible in the data:

- **Syncs.** Everything copied both ways, so nobody knows which side is the source. Links made in bulk to raise a traceability figure, reviewed by nobody.
- **Warehouses and pipelines.** Thousands of tables nobody queries. Runs that succeed while the data is wrong, because nothing tests it. Two dashboards that disagree on one number.
- **Catalogues.** No owners. Descriptions written by a machine. A glossary nothing links to.
- **Master data.** A "golden" record nobody trusts, with every system keeping its own. A queue of doubtful matches in the thousands.
- **Graphs and ontologies.** A graph built for a demonstration and never queried. Thousands of classes and no data.
- **Robots.** Broken every week by a changed screen. Kept for years in place of an interface nobody built.
- **An assistant's store.** Everything put in, with no note of where it came from, and never refreshed.

## Used for what it was not made for

A warehouse as the system of record, with people editing figures there. A message log as a database. An integration tool as the place where business rules live, hidden in mappings. A robot to get around a backlog.

## Frameworks and standards

- **SQL.**
- **Exchange forms for engineering data,** described in the families they belong to: links between lifecycle tools by web address (OSLC), requirements (ReqIF), design geometry (STEP and JT), and simulation models.
- **The web's standards for data as statements:** a model of three-part statements, a language for vocabularies with logic, a query language, and a language of shapes that data must fit.
- **Open formats for tables and files** that let many engines read the same data. Who controls those formats has been fought over by the largest vendors since 2024.
- **Terms an agent will hear.** A "digital thread" is the set of links between a product's records across its life, kept so that they can be followed. An "authoritative source of truth" is, for each kind of data, the one place that is right when copies differ.
- **Ontologies and the protocols for assistants** have product files of their own.

## Skip

Diagrams of "the platform". An agent needs, for a figure, where it came from and how old it is; for an item, its counterparts in other tools; and for a flow, its last run and its errors.

## Without it

If statements were kept once, in a common envelope, with names that do not change and links that point, most of this family would have nothing to carry. That is the proposal of this project. What would stay: translation of geometry, where the mathematics truly differs; engines for heavy queries; transport with guarantees; search by similarity; shared vocabularies, which would matter more; and protocols by which assistants reach whatever tools remain.

## A member with no harness

Ask it, reading only:

1. What it connects, and which side is the source for each kind of data.
2. Its flows or links: for each, the last run, the result, and the errors waiting.
3. For one item: its counterparts elsewhere, and when each was last brought into step.
4. For one figure: its line of descent.
5. Who may read here, compared with at the source.
6. What happens when both sides have changed.
