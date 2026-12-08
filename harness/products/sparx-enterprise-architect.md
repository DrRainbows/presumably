# Sparx Enterprise Architect

Usually just "EA".

## Status

Recalled on 2026-11-26; known well. Not checked against the product. Every command and table name below is a lead.

## At a glance

- **Family:** 4, architecture and system models. Equally at home in family 1 as a map of a whole enterprise.
- **Memory for:** models in any notation (UML, SysML, BPMN, ArchiMate, UAF and more) held in one relational database.
- **Engine:** little on the content. Search by SQL, comparison with saved baselines, some simulation.
- **Speak to it:** SQL against the repository, a COM interface for scripts, and a web interface on its optional server.
- **Unlike its family:** the repository is an ordinary database with documented tables, so an agent can read the whole model with queries. It is cheap, which is why it is everywhere.

## Made because

Sparx Systems, in a small town in Victoria, Australia, has sold it since about 2000 at a few hundred dollars a seat, when rivals cost thousands. It added every notation customers asked for. Government agencies, banks, utilities and many engineering firms use it for enterprise and solution architecture, and some for systems engineering.

## What it holds

A repository is a file (`.qea`, which is SQLite, in version 16 and later; `.eap` or `.eapx`, which is Microsoft Access, before that) or a database on a server. Main tables:

| Table | Holds |
|---|---|
| `t_object` | every element: `Object_ID`, `ea_guid`, `Name`, `Object_Type`, `Stereotype`, `Package_ID`, `Note`, `Author`, `Status`, `Version`, `Phase`, `CreatedDate`, `ModifiedDate` |
| `t_package` | the tree of packages |
| `t_connector` | every relation: `Start_Object_ID`, `End_Object_ID`, `Connector_Type`, `Stereotype`, `Name` |
| `t_attribute`, `t_operation` | features of elements |
| `t_objectproperties` | tagged values, where the notation-specific content is |
| `t_diagram`, `t_diagramobjects`, `t_diagramlinks` | diagrams and what is on them |

`ea_guid` is the permanent id. `Object_ID` is a row number, valid only inside one repository.

**Ask the tool what it holds:** `select Object_Type, Stereotype, count(*) from t_object group by Object_Type, Stereotype`.

## The six things

It has fields the rest of the family lacks: each element carries `Author`, `Status` (proposed, approved, implemented, validated, mandatory), `Version` and `Phase`, and auditing can log every change with the user. Whether anyone fills them is another matter.

## Speak to it

- **A file repository:** open it read-only with any SQLite tool (`.qea`).
- **A server repository:** query the database with a read-only account.
- **Scripts:** the COM interface (`EA.App`, then `Repository`), with `Repository.SQLQuery(...)` returning XML, and `GetElementByGuid`.
- **Pro Cloud Server:** web access to repositories, a browser view (WebEA), and connectors to Jira, DOORS and others.
- **In and out:** XMI in Sparx's own dialect; CSV; documents from templates.

Things an agent gets wrong: writing to the tables directly, which corrupts the model; using `Object_ID` across repositories; reading `Note` as plain text when it holds formatting marks.

## Hollow use

As the family, and:

- Tens of thousands of elements, most on no diagram and linked to nothing.
- `Status` "Proposed" on everything, forever.
- The same real system entered several times by different people, each with its own id.

## Without it

All of it. It is close to the bare skeleton already: rows with ids, types, owners, states and links.

## Probes

None. Not installed here. First read on a real file repository: the count by `Object_Type` above.
