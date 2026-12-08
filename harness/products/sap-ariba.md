# SAP Ariba

With its network, now called SAP Business Network.

## Status

Recalled on 2026-11-26; known in outline. Not checked against an account.

## At a glance

- **Family:** 9, supply chain (buying).
- **Memory for:** a company's sourcing events, contracts, suppliers, requisitions, purchase orders and invoices, and on the network, the supplier's side of each order.
- **Engine:** approval routing, comparison of bids, auctions, and matching of invoices to orders and receipts.
- **Speak to it:** standard messages between the companies' systems (its own form is cXML), a supplier portal, and web interfaces.
- **Unlike its family:** the largest buying network. Founded in 1996, bought by SAP in 2012. Several million suppliers are on it, and they pay fees to trade there.

## What it holds

- **On the buying side:** requests for information and for proposals with the bids; contracts; supplier records and scorecards; catalogs; requisitions with their approvals.
- **On the network:** each purchase order, the supplier's confirmation, the shipping notice and the invoice, with a status that both companies see.
- **Catalogs reached by "PunchOut":** the buyer shops on the supplier's own site, and the basket returns as a requisition.

## The six things

Kinds are explicit, one message type each. The purchase order number threads every document. The supplier's confirmation is a separate document from the order, so the promise is kept apart from the ask.

## Same thing elsewhere

The order also exists in the buyer's resource planning system (often [SAP S/4HANA](sap-s-4hana.md)) and in the supplier's.

## Hollow use

As the family's buying signs. Particular here: suppliers who confirm every order unchanged through an automatic rule, so the promise carries no information.

## Patterns frozen in

B7 (a contract is a loop between strangers), A9 (a standard cut makes a market).

## Probes

None. It is a hosted service.
