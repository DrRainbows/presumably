# SAP PLM

The product data functions inside SAP's resource planning system (ERP, S/4HANA), with cloud additions.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Transaction and interface names below are leads.

## At a glance

- **Family:** 6, product data, configuration and change. It lives inside a family 8 and family 15 system.
- **Memory for:** the material, its bills of materials, the documents attached to it, and change numbers that date every alteration.
- **Engine:** validity by date built into every record; variant configuration.
- **Speak to it:** the SAP screens by transaction code, and the system's OData services and older function calls.
- **Unlike its family:** it is the same system that plans, buys and makes. Nothing has to be transferred on release. Its weak side is CAD files, so most companies pair it with a CAD vendor's system.

## Made because

Manufacturing and purchasing need the bill of materials, so the resource planning system had one from the start, with its own change control. SAP grew that into product data management. Process industries, and discrete manufacturers who want one system of record, use it as the master and treat the engineers' system as a feeder.

## What it holds

- **Material master:** the part as the whole company sees it, with views for design, purchasing, planning, accounting and more.
- **Bill of materials** with a usage (design, production, and others), so several bills of one material coexist.
- **Document info record:** a document number, type, part and version, with a status and the files in a content store.
- **Change number (change master):** a record with a valid-from date and the objects it covers. Every change to a bill or a material made under it takes effect on that date. The newer change record adds a workflow.
- **Classification** and **variant configuration:** characteristics, values and the rules between them.

## The six things

"When" is the strong one: every structure is read as of a date, and the change number says from when. Who approved is in the status network or the workflow of the change record.

## Speak to it

- Screens: `MM03` (material), `CS03` (bill of materials), `CV03N` (document), `CC03` (change number). The codes ending in 3 only display.
- Services for products, bills of materials, documents and change masters exist in S/4HANA; their exact names are not recalled reliably.

Things an agent gets wrong: reading a bill without giving the date and the usage.

## Same thing elsewhere

The engineers' product data system holds the design bill and the CAD; this holds the production bill. Keeping the two in step is a standing job in most companies, done by an interface or by people.

## Without it

As the family.

## Probes

None. Not installed here.
