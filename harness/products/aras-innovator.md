# Aras Innovator

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 6, product data, configuration and change.
- **Memory for:** parts, documents, bills of materials and changes, in a system whose own data model is data that the customer edits.
- **Engine:** lifecycle maps, workflow, versioning and permissions, all driven by definitions stored in the database.
- **Speak to it:** an OData web interface, and an XML language of its own (AML) in which every request is an item with an action.
- **Unlike its family:** everything is an Item of some ItemType, including the definitions of the types. There is no licence fee; customers pay a subscription for support and upgrades, and the vendor carries each customer's changes through upgrades.

## Made because

Aras, founded in Massachusetts in 2000, changed in 2007 to giving the software away and charging for the subscription. Its argument was that the large systems were costly to tailor and costlier to upgrade once tailored, so companies froze on old versions. A system whose model is edited in the browser, with upgrades included, was the answer. Large manufacturers use it beside or on top of their older systems.

## What it holds

- **Item:** every record. It has an `id` unique to this version, a `config_id` shared by all versions of the same thing, a `generation`, a `major_rev`, an `is_current` flag, a `state`, and a `keyed_name` for display.
- **ItemType and Property:** the definitions, themselves items. Customers add their own types and properties.
- **Relationships** are items too, with a `source_id` and a `related_id`. A bill of materials line is an item of type `Part BOM`.
- **Lifecycle maps** (states and moves) and **workflow maps** (activities, assignments, votes).
- **Changes:** problem report, change request, change notice, and simpler one-step orders.
- **Permissions** by identity, attached to items.

**Ask the tool what it holds:** read the items of type `ItemType` and their `Property` relationships. That is the schema as it stands today.

## The six things

As the family. Votes on workflow activities are kept with the voter and the time.

## Speak to it

- OData: `https://<host>/<site>/Server/odata/Part?$filter=item_number eq '<number>'`, with a token from the installation's token service.
- AML: `<AML><Item type="Part" action="get" select="item_number,name,state"><item_number>...</item_number></Item></AML>`, posted to the server.

Things an agent gets wrong: taking `id` for the lasting identity (it is `config_id`); forgetting `is_current` and getting old generations; assuming a type or property exists because another installation had it.

## Patterns frozen in

G10 (a form is a theory), turned inside out: the form is editable, so each installation records its company's own theory of its product.

## Hollow use

As the family, and: types and properties added for one project and never used again, which the schema will show as empty.

## Without it

As the family. It comes close to the bare skeleton with a content model that the customer writes.

## Probes

None. Not installed here.
