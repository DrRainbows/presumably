# SAP Variant Configuration

Part of [SAP S/4HANA](sap-s-4hana.md).

## Status

Recalled on 2026-11-26; known thinly. Not checked against a system.

## At a glance

- **Family:** 2, getting the work (configure, price, quote), and 8, making.
- **Memory for:** a configurable product as characteristics, their allowed values and the dependencies among them; with one bill of materials and one routing that contain every possible component and step.
- **Engine:** from a customer's choices it selects, out of those two, the components and steps for that one order.
- **Unlike its family:** the configuration is carried straight into production. The bill of materials for an order is computed from the choices and never typed.

## Patterns frozen in

C17 (template and choices), G7 (computed, not stored).

## Probes

None. Not installed here.
