# 9. Supply chain

## Status

Recalled on 2026-11-26 from the assistant's memory of the family. No member is installed on this machine or was checked. Most are hosted services, and several are government systems that need an account.

## At a glance

- **Memory for:** what will be needed and when; what was asked of which supplier on what terms, what the supplier promised, what was shipped, received and paid; what can be bought from whom at what price; who the suppliers are and what could go wrong with them; where goods are; and whether a shipment or a party is allowed by law.
- **Its part of the loop:** the loop between companies. A purchase order is an ask, the supplier's acknowledgement is a promise, the shipping notice and the receipt are reports, and payment is acceptance.
- **Engine:** forecasting and planning arithmetic; comparison of bids; matching of invoices to orders; direction of work in a warehouse; choice of carrier and route; prediction of arrival; and screening of names against government lists.
- **Who uses them:** planners, buyers, supplier quality engineers, warehouse and transport staff, trade compliance officers, and accounts payable.
- **Read this file when:** a forecast, a purchase order, a quote, a supplier's standing, a part's availability or end of life, a shipment, or an export classification is in play.

## Made because

A company makes less and less of its product itself. Most of the cost and most of the delay sit at suppliers, across a boundary where no shared tool exists and each side keeps its own record. The messages between them were standardized in the 1970s. Forecasting tools came because small swings in demand grow larger at each step back up the chain. Buying tools came in the late 1990s to control what a company spends. Tools that map suppliers' suppliers came after 2011, when an earthquake and a flood stopped factories whose owners had not known they depended on those places. Rules against counterfeit electronic parts in defense work date from the same years. Export laws are older than all of it.

## What these tools hold

- **Planning:** demand history and the forecast for each item, place and period, in several versions (the statistical one, the salespeople's changes, the agreed one); the supply plan; stock targets; scenarios; and the exceptions the plan raises.
- **Buying:** the supplier list; requests for quotation with the bids; contracts; catalogs; requisitions and their approvals; purchase orders, acknowledgements and shipping notices; receipts; invoices and payments; scorecards.
- **Catalogs:** a part number, a description, exact specifications, price by quantity, stock and lead time. Makers on demand add an instant price and a list of what cannot be made as drawn.
- **Defense buying and paying:** solicitations and awards; receiving reports and invoices with the government's acceptance; and scores the government keeps about each supplier.
- **Supplier risk and part data:** for an electronic part, its stage of life (active, not for new designs, last chance to buy, obsolete), its compliance with substance rules, and its alternates. For a supplier, its owners, finances, sites and its own suppliers, and events at those sites. And reports of failed or counterfeit parts, shared between companies.
- **Warehouses and transport:** stock by bin, lot and serial number; tasks to receive, put away, pick and ship; shipments, carriers and rates; tracking events; proof of delivery.
- **Trade rules:** the classification of each item under export and tariff law; licenses and their limits; and a record of each screening of a party.

**Ask the tool what it holds.** Its document types and their statuses. For one order, every document that followed it.

## The six things

| Thing | In this family |
|---|---|
| Kind (ask, promise, report) | Clearer than in most families, because the documents cross a company boundary and their types were standardized for that. The one that is often unclear is the forecast sent to a supplier: whether it binds is a matter of contract, and each side tends to read it its own way. |
| Who, and with what authority | A buyer with a spending limit. For a government, only a named contracting officer can bind it. For an export license, a named official of the company signs. |
| When | A need date, a promise date, a ship date and a receipt date. The terms of delivery say at which moment the risk passes. |
| Basis | The contract, the quote or the requisition. |
| What it answers | The purchase order number, which every later document carries, on both sides. |
| Who may read | Each company sees its own side, and on a network what the other shares. Technical data under export control may not be shown to people of other nationalities. |

## Exits

- **The supplier cannot meet the order as written:** the order is changed, or shipped in part, or expedited; or the lateness is accepted.
- **What arrived does not match:** returned, or accepted with a deviation the supplier asked for (family 11).
- **The invoice does not match:** disputed, credited, or paid short.
- **A part reaches end of life:** a last purchase, an approved alternate, or a redesign.
- **A license is granted with conditions:** the ask is answered with limits attached.
- **Staying open:** back orders, and order lines years past due that nobody closes.

## Speak to them

- **Planning tools:** an interface per installation. Planners also work in exported spreadsheets, and the live plan may be there.
- **Buying networks:** standard messages between the companies' systems, a supplier portal, and web interfaces.
- **Catalogs:** web pages. A few distributors of electronic parts offer interfaces for search.
- **Government systems:** portals that need an account, often a certificate.

Things an agent gets wrong:

- Taking a forecast for an order.
- Reading the need date where the promise date was meant, or the reverse.
- Treating "in stock" or a lead time on a catalog page as a promise. It is a report as of the moment it was read.
- Assuming one part number. The buyer, the maker and each distributor have their own.
- Guessing an export classification. It is a legal determination made by a person with that authority.
- **Sending technical data that is under export control to any outside service, an assistant included.** That can itself be an export. Ask what the data is before reading it anywhere but where it lives.

## Same thing elsewhere

An order exists twice: the buyer's purchase order and the supplier's sales order, under two numbers, kept in step by messages or by people typing. A supplier has a record in the planning system, the buying tool, the quality system and the risk tool. A shipment has the shipper's reference, the carrier's tracking number and a customs entry.

## Patterns frozen in

B7 (a contract is a loop between strangers). B8 (see past your supplier). C2 (a promise makes asks one level down). F3 (a promise has a name and a date). A3 (a price is a report nobody had to file), in the catalogs. A9 (a standard cut makes a market). A11 (tell the others what broke), in the shared reports of bad parts. A7 (a rule from outside) and A8 (a wall around what may be known), in the trade rules. C12 (risk is a report about the future).

The practice the family was made to carry: say early and honestly what will be needed; get a promise with a date from a named supplier; know who your supplier depends on; check what arrives; pay for what was received; tell others what failed; and obey the rules on what may cross a border.

## Hollow use

Signs visible in the data:

- **Planning.** A forecast that everyone overrides. An agreed plan that equals the budget. Stock targets unchanged for years.
- **Buying.** Orders raised after the goods arrived. Promise dates that equal need dates on every line. Acknowledgements never recorded. Scorecards that are all green. Three bids collected for a choice already made.
- **Risk.** Questionnaires answered by suppliers and read by nobody. Alerts by the hundred with no action. A map of sub-tier suppliers made once.
- **Warehouse.** Counts skipped. Stock sitting in a location named "lost".
- **Trade.** Every item given the same lowest classification without analysis. Parties screened once, on the day they were added.

## Used for what it was not made for

Supplier portals as document stores. The notes field of a purchase order as the place where fifty engineering and quality requirements are passed down. Risk scores as a lever in price talks.

## Frameworks and standards

- **The SCOR model:** a reference list of supply chain processes (plan, source, make, deliver, return) and their measures.
- **Sales and operations planning:** a monthly cycle in which sales, operations and finance agree one plan. It is a loop at the level of the company with a fixed clock.
- **EDI:** the standard messages between companies' systems. In North America (X12) they are numbered: 850 is a purchase order, 855 its acknowledgement, 860 a change, 856 a shipping notice, 810 an invoice, 830 a forecast. Elsewhere (EDIFACT) they are named. The kinds of statement between strangers were fixed this way more than forty years ago.
- **cXML:** the same messages in a newer form, with a way for a buyer to shop on the supplier's own site and bring the basket back.
- **GS1 codes:** the numbers under bar codes, for products, places and shipping containers.
- **Incoterms:** eleven three-letter terms that say who pays for carriage and where the risk passes.
- **AS5553** (keeping counterfeit electronic parts out) and **AS9120** (the quality system of a distributor).
- **Export rules of the United States:** one set for military items and one for goods with both civil and military use, each with its own list and its own agency.

## Skip

Dashboards sold as "control towers". An agent needs the open orders with their dates and promises, the receipts, the supplier list with each one's standing, a part's stage of life, and a shipment's events.

## Without it

The loop between companies needs a message both accept and a record on each side. The standard messages show that the kinds of statement can be fixed between strangers. A plain shared record could hold the order, the promise, the shipping notice and the receipt, each signed by its author; that is what a buying network sells. What stays whatever holds it: the forecasting engines, the sellers' catalogs, the governments' lists, and the legal determinations that only a person may make.

## A member with no harness

Ask it, reading only:

1. Its document types and their statuses.
2. For one purchase order: the need date, the promise date, every change with its reason, the shipping notices, receipts and invoices.
3. For one supplier: what it is approved for, its scorecard, open corrective actions and risk alerts.
4. For one part: who makes it, its stage of life, its alternates, and stock and lead time as of when.
5. For one shipment: its events, and who reported each.
6. Open exceptions: lines past due, orders not acknowledged, invoices blocked, alerts not acted on.
