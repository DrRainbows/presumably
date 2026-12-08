# OpenBOM

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 6, product data, configuration and change, reaching into purchasing (family 9).
- **Memory for:** catalogs of items and bills of materials, shown and edited as shared spreadsheets, with saved revisions and a history of changes.
- **Engine:** roll-ups down a multi-level bill (quantities, cost, mass) by formulas in columns.
- **Speak to it:** a browser, add-ins inside most CAD programs that pull the bill out with one click, and a JSON web interface.
- **Unlike its family:** it looks like the spreadsheet people already use, and several people can edit it at once. It adds what the spreadsheet lacks: one record per item shared by every bill, history, and totals that follow the structure.

## Made because

Its founder, long known for writing about this industry, started it near Boston in 2015 on a plain observation: in most small manufacturers the bill of materials is an Excel file, and product data systems had not changed that in thirty years. So make the spreadsheet itself multi-user and structured, and add purchasing on top, since the next thing a small shop does with a bill is order from it.

## What it holds

- **Catalog:** a table of items with properties. An item is defined once and used in any number of bills.
- **Bill of materials:** rows that point at catalog items, with quantity and bill-specific properties. Single-level bills join into a multi-level one.
- **Revisions:** saved, unchangeable snapshots of a bill or an item. **Change history** of every cell.
- **Change requests and orders,** added later.
- **Order bills, purchase orders, vendors and stock,** for buying what a bill calls for.
- **User-defined views** that show chosen columns to chosen people.

## The six things

As the family, in small: who changed which cell and when is kept. Approval exists where the change order feature is used.

## Patterns frozen in

G11 (the loop lands in the nearest form), accepted and repaired: the nearest form was the spreadsheet, so the product is a spreadsheet with the skeleton added.

## Hollow use

- Bills exported to Excel and edited there, then imported back or not.
- Revisions never saved, so there is only the live sheet.

## Without it

All of it.

## Probes

None. Not installed here; it is a hosted service.
