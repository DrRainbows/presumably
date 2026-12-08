# NetSuite

From Oracle.

## Status

Recalled on 2026-11-26; known in outline. Not checked against an account. Every address below is a lead.

## At a glance

- **Family:** 8, making (resource planning), and 15, money.
- **Memory for:** a growing company's accounts, orders, stock, purchasing and customers, in one hosted system.
- **Engine:** accounting and order arithmetic; saved searches; scripts and workflows a customer adds.
- **Speak to it:** a REST interface for records, and a query language close to SQL.
- **Unlike its family:** the first resource planning system built as a hosted service, in 1998. It is what a company adopts when it outgrows a small accounting package, and many hardware start-ups run their first real bill of materials and stock in it.

## What it holds

Records of standard types (customer, vendor, item, sales order, purchase order, work order, item receipt, item fulfilment, invoice, journal entry) and custom ones. Every transaction links to the one it was created from. A system note on each record lists every field change with who and when.

**Ask the tool what it holds:** its records catalogue describes every type and field, including the account's own.

## Speak to it

`https://<account>.suitetalk.api.netsuite.com/services/rest/record/v1/<type>/<id>` reads a record. The query service accepts statements such as `SELECT id, tranid, status FROM transaction WHERE type = 'SalesOrd'`.

## The six things

Who and when for every field through system notes. "Created from" is the chain of what answers what.

## Hollow use

As the family's planning signs, in small: stock adjusted every month to make it agree.

## Probes

None. It is a hosted service.
