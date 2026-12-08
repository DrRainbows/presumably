# SAP S/4HANA

SAP's resource planning system. Its predecessor, SAP ECC, is still widely run and works the same way in most of what follows.

## Status

Recalled on 2026-11-26; known in outline. Not checked against a system. Table, transaction and service names below are leads, and every installation adds its own.

## At a glance

- **Family:** 8, making (resource planning), and 15, money.
- **Memory for:** a large company's orders, stock, production, purchasing, sales and accounts, in one database.
- **Engine:** material requirements planning, availability checking for promises, costing, and posting rules that keep quantities and money in balance.
- **Speak to it:** OData services, older function calls, and for people, screens named by transaction code.
- **Unlike its family:** the system of record at most of the world's large manufacturers. Its vocabulary (plant, material, movement type, document flow) is the vocabulary of industrial planning.

## Made because

Five former IBM engineers in Germany founded SAP in 1972 to sell standard business software that ran in real time. Its 1992 version put a whole company on one database, and companies bought it to end the reconciliation between departments' separate systems.

## What it holds

- **Organization:** client, company code, plant, storage location, sales and purchasing organizations. Nearly every record belongs to some of these.
- **Material master:** one record per material with views by department.
- **Bills of materials and routings.**
- **Sales orders, deliveries and billing documents; purchase requisitions and orders; production orders** with operations and components.
- **Schedule lines** on a sales order: the requested date and quantity, and the confirmed date and quantity, side by side. On a purchase order, the supplier's confirmations are kept apart from the buyer's delivery date.
- **Material documents:** every goods movement, with a movement type. Examples: 101 receipt against an order, 261 issue to production, 311 transfer, 551 scrap, 701 and 702 differences found by counting.
- **Order status:** created, released, partially confirmed, confirmed, delivered, technically complete, closed.
- **Planning's exception messages** on the stock and requirements list: bring forward, postpone, cancel, date in the past, stock below safety level.
- **Change documents:** who changed which field of which record from what to what, and when.
- **Document flow:** the chain from an order through delivery to invoice.
- **In finance:** one journal of line items for everything.

**Ask the tool what it holds:** the data dictionary describes every table and field; each OData service publishes its own description.

## The six things

| Thing | In SAP |
|---|---|
| Kind | By document type and movement type, and coded finely. |
| Who, and with what authority | The user on every document and change. Release strategies set who may approve a purchase of what value. Roles restrict what each user may post. |
| When | Posting date, document date and entry date, kept apart. |
| Basis | The reference document. Invoice verification compares order, receipt and invoice. |
| What it answers | The document flow, and pegging from supply to the demand it serves. |
| Who may read | Authorizations by organization and activity. |

## Exits

Movement types 701 and 702 correct the book to the count. An order is closed short or set technically complete. An invoice outside the configured tolerance is blocked for payment until someone releases it; inside the tolerance it passes, which is a difference accepted by rule.

## Speak to it

- Services exist for products, sales orders, purchase orders, production orders and material documents. Their exact names depend on the release.
- Screens that only display: `MM03` (material), `ME23N` (purchase order), `VA03` (sales order), `CO03` (production order), `MD04` (stock and requirements, with exception messages), `MB51` (material documents), `MMBE` (stock overview).

Things an agent gets wrong: reading a date without knowing which of several it is; reading stock without its plant, storage location and status (unrestricted, in quality inspection, blocked); assuming a standard field is used as designed. Installations repurpose fields and add their own, prefixed Z or Y.

## Same thing elsewhere

The engineers' product data system holds the design bill of materials and SAP the production one. The warehouse, the shop floor system and the suppliers' own systems each hold a copy of some of the same orders and stock.

## Patterns frozen in

C8 (budgets for what is conserved), F3 (a promise has a name and a date: the confirmed line), F8 (line of sight to the want: pegging), G5 (nothing erased: documents are reversed, not deleted).

## Hollow use

As the family's planning signs. Particular to SAP: thousands of exception messages nobody works; confirmed dates copied from requested dates; orders left open for years because closing them is a separate step.

## Without it

The ledger stays. A plain record that kept every movement from somewhere to somewhere, and balanced, would be a ledger.

## Probes

None. Not installed here.
