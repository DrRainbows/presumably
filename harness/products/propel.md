# Propel

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Object names below are leads.

## At a glance

- **Family:** 6, product data, configuration and change, with quality (family 11) and product information for sales in the same product.
- **Memory for:** items, bills, changes and quality records, stored as objects on the Salesforce platform.
- **Engine:** Salesforce's own: workflow, approval processes, reports, permissions.
- **Speak to it:** the Salesforce web interface and its query language.
- **Unlike its family:** the product record sits in the same database as customers, orders and service cases. A complaint from the field can be linked to the part and the change that answers it without an interface between systems.

## Made because

Founded in 2015 by people from Agile Software. Their case: the product record should not stop at engineering's door, because sales, service and quality all need it, and those departments already live in Salesforce. Building there also meant not having to write a platform.

## What it holds

As the family: items and their revisions, bill of materials lines, changes with affected items and approvals, quality events. Each is a Salesforce custom object carrying the product's prefix in its name.

**Ask the tool what it holds:** Salesforce describes every object and field on request. List the objects, pick those with the product's prefix, and ask for the description of each.

## Speak to it

Through Salesforce: a query such as `SELECT Id, Name FROM <item object>` sent to the query address, and `describe` calls for the schema. See the Salesforce file for login and limits.

## Same thing elsewhere

As the family. The gain is one fewer copy: the sales catalogue and the service part list can point at the same item.

## Without it

As the family.

## Probes

None. Not installed here; it is a hosted service.
