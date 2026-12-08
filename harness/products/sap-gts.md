# SAP GTS

SAP Global Trade Services.

## Status

Recalled on 2026-11-26; known thinly. Not checked against a system.

## At a glance

- **Family:** 9, supply chain (trade rules), and 19, rules and records between organizations.
- **Memory for:** each product's classification under export and tariff law, the company's licenses, every screening of a business partner, and customs declarations.
- **Engine:** it checks each order and delivery in [SAP S/4HANA](sap-s-4hana.md) against embargoes, restricted-party lists and license requirements, and blocks the document if a check fails.
- **Unlike its family:** the check is inside the flow of orders. A blocked order cannot be shipped until a compliance officer releases it, and the release is recorded with a name.

## Exits

A block is released (the match was a different party of the same name), or the order is cancelled, or a license is obtained and the order assigned to it. A license has a quantity and a value, and each shipment draws them down.

## Patterns frozen in

C7 (a gate before each step you cannot undo), A7 (a rule from outside), C8 (budgets for what is conserved) in the license balance.

## Probes

None. Not installed here.
