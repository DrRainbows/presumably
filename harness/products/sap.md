# SAP

Here, SAP as a ledger. The product as a whole is described in [SAP S/4HANA](sap-s-4hana.md).

## Status

Recalled on 2026-11-26; known in outline. Not checked against a system.

## At a glance

- **Family:** 15, money (ledgers), and 8, making.
- **Memory for:** the accounts of most of the world's large companies.
- **Unlike its family:** its rule that every posting is a document. A document has a number, cannot be changed in its amounts and cannot be deleted. A mistake is corrected by a reversing document that names the first.

## What it holds

In the current product, one table of line items serves both the legal accounts and the internal cost accounts, so the two cannot disagree. Several sets of books can be kept in parallel for different reporting standards.

## Speak to it

Screens that only display: `FB03` (one document), `FBL3N` (the line items of an account), `FBL1N` and `FBL5N` (suppliers and customers).

## Patterns frozen in

G5 (nothing erased), as a rule of the product since its first versions.

## Probes

None. Not installed here.
