# Odoo

Earlier OpenERP, and before that TinyERP.

## Status

Recalled on 2026-11-26; known well. Not checked against a system. Every call below is a lead; the interface changed in recent versions.

## At a glance

- **Family:** 8, making (resource planning), and 15, money.
- **Memory for:** a small or mid-sized company's sales, purchases, stock, production, accounts, customers and staff, as one set of connected applications.
- **Engine:** stock and accounting arithmetic, reordering rules, planning of production, and automations a customer adds.
- **Speak to it:** remote calls on its models, by XML-RPC or JSON.
- **Unlike its family:** open source at its core (the Community edition), with a paid Enterprise edition on top. Started in Belgium in 2005. It is built as many small applications on one framework, and thousands more are written by others.

## What it holds

Models, each a table: `sale.order`, `purchase.order`, `mrp.production` (a manufacturing order), `mrp.bom`, `stock.picking`, `stock.move`, `stock.quant` (how much of what is where), `account.move` (a journal entry or invoice), `res.partner` (any person or company).

Stock is kept by double entry. Every movement goes from one location to another, and suppliers, customers, production and loss are locations too. A receipt is a move from the supplier location to the warehouse; scrap is a move to a loss location. Nothing appears or vanishes, and the stock of the whole world sums to zero.

A discussion thread on each record shows messages and tracked field changes with who and when.

**Ask the tool what it holds:** the models `ir.model` and `ir.model.fields` list every model and field, including a customer's own.

## Speak to it

- Classic form: a call to `execute_kw` with the database, user id, key, model name, method and arguments. For example model `sale.order`, method `search_read`, a filter of `[["state", "=", "sale"]]` and a list of fields.
- Recent versions add a JSON interface at `/json/2/<model>/<method>` with a key in the header, and announce the end of the older forms. Check which the installation offers.
- Order states: `draft`, `sent`, `sale`, `cancel`.

Things an agent gets wrong: reading `stock.quant` without filtering to internal locations, which sums stock that is at suppliers and customers; forgetting that fields differ between versions and between installations.

## The six things

Who and when on every record (`create_uid`, `create_date`, `write_uid`, `write_date`). What a document answers is the `origin` field, which is a text name and not a link.

## Patterns frozen in

C8 (budgets for what is conserved), in the form of double entry for goods as well as money.

## Probes

None. Not installed here.
