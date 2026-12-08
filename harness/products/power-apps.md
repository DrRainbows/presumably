# Power Apps

From Microsoft. Its data store is called Dataverse.

## Status

Recalled on 2026-11-26; known in outline. Not checked against an environment. Every address below is a lead.

## At a glance

- **Family:** 7, planning and tracking work (the skeleton sold bare).
- **Memory for:** whatever an organization's own staff build: applications made of tables, forms and rules, by the thousand in a large company.
- **Engine:** forms and rules. On model-driven applications, a bar of stages across the top of a record with the fields each stage requires.
- **Speak to it:** an OData interface over Dataverse, which also returns the definition of every table; and a command-line tool for administrators.
- **Unlike its family:** the skeleton comes as standard columns. Every table in its data store has an owner, a state with a status reason, and who created and last modified each row and when.

## Made because

Microsoft released it in 2015 so that people who are not developers could build the small applications their departments need, on data the company already holds. It comes with many Microsoft licences, so it is wherever Microsoft 365 is.

## What it holds

- **Tables** with columns and relationships. Custom ones carry a publisher's prefix in their names.
- **Standard columns** on every table: owner, `statecode` and `statuscode`, created by and on, modified by and on.
- **Security roles** that decide which rows a person sees by ownership and business unit.
- **Two kinds of application:** canvas applications, laid out freely over almost any data source, very often a SharePoint list or a spreadsheet; and model-driven applications, generated from the table definitions.
- **Solutions:** packages that move an application from development to production.

**Ask the tool what it holds:** `GET https://<org>.crm.dynamics.com/api/data/v9.2/EntityDefinitions` lists the tables, and each table's attributes say what it holds.

## The six things

Who and when come free on every row. A status reason is a typed qualifier on a state, in every table, for the builder to use or ignore.

## Hollow use

- Hundreds of applications whose makers have left, found only by an inventory.
- An application over a spreadsheet that people still edit directly.

## Without it

All of it.

## Probes

None. Not exercised here.
