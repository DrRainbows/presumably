# SAP QM

The quality management part of SAP's resource planning system.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Transaction codes below are leads.

## At a glance

- **Family:** 11, quality. It lives inside a family 8 and family 15 system.
- **Memory for:** inspection lots, their results and the decision made on each; and quality notifications, which are its nonconformance and complaint records.
- **Engine:** it creates an inspection automatically when goods are received, made or shipped; chooses the sample size; and reduces or skips inspection for a supplier with a good record.
- **Speak to it:** the SAP screens by transaction code, and the system's services.
- **Unlike its family:** the decision has teeth. Stock that is under inspection cannot be issued, sold or paid for until someone records a usage decision, because the same system holds the stock.

## Made because

A quality check that sits outside the system that moves the goods can be skipped by anyone in a hurry. Inside the planning system, a goods receipt creates the inspection and blocks the stock, and only the decision releases it.

## What it holds

- **Inspection lot:** created by an event (a goods receipt, a production order, a delivery), for a material and a quantity.
- **Inspection plan and characteristics:** what to check, with limits and sampling.
- **Results** per characteristic.
- **Usage decision:** a code accepting or rejecting the lot, and a posting of the stock to unrestricted use, blocked, scrap or return.
- **Quality notification:** a complaint against a supplier, from a customer, or an internal problem, with coded defects, causes, tasks and activities.
- **Quality level:** the running history per supplier and material that sets how strictly the next lot is inspected.

## The six things

As the family. The usage decision is the disposition, with the person and time, and it is tied by the system to the exact stock it concerns.

## Speak to it

Screens: `QA03` shows an inspection lot, `QE03` its results, `QA13` its usage decision, `QM03` a notification. Codes ending in 3 only display.

## Patterns frozen in

C7 (a gate before each step you cannot undo), enforced by the stock. C10 (rigor in proportion to consequence), adjusted automatically from history.

## Hollow use

Usage decisions of "accept" recorded seconds after the lot was created, with no results. Inspection switched off for a material to speed up receiving.

## Without it

The records fit a plain record. What stays is the block on the physical stock, which needs whatever system controls the stock.

## Probes

None. Not installed here.
