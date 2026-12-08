# Salesforce

## Status

Recalled on 2026-11-26; known in outline. Not checked against an organization; its command line is not installed here. Every name below is a lead, and every installation changes them.

## At a glance

- **Family:** 2, getting the work (customer records).
- **Memory for:** a company's customers and its dealings with them: organizations, people, possible sales, quotes, contracts, and the calls, mail and meetings logged against each.
- **Engine:** rules for validation and automation that each customer builds (see [Salesforce Flow](salesforce-flow.md)), forecasting from the stages of deals, and sharing rules.
- **Speak to it:** a query language close to SQL, REST interfaces and a command line.
- **Unlike its family:** the first large hosted business application, in 1999, and now a platform on which whole other products are built. Several other tools in this registry belong to it.

## What it holds

Standard objects: lead, account, contact, opportunity, task, event, campaign, case, quote, contract. Custom objects and fields, whose names end in `__c`. An opportunity has a stage, an amount, a close date, a probability and a forecast category.

**Ask the tool what it holds:** every object can describe itself: its fields, their types and the values allowed.

## Speak to it

- `SELECT Id, Name, StageName, Amount, CloseDate FROM Opportunity WHERE IsClosed = false`
- `/services/data/<version>/sobjects/Opportunity/describe`

Things an agent gets wrong:

- **Assuming the standard.** Describe first. Stages, fields and their meanings are local.
- **Assuming history.** Changes are kept only for the fields someone chose to track.
- **Working in the live system.** There are test copies. Check which one the session is in.
- **Seeing everything.** What a query returns depends on who runs it.

## The six things

One forecast category is called "commit". It is the salesperson's promise to their manager about what a customer will do.

## Hollow use

As the family's signs for customer records. This is where most of them were first seen.

## Probes

None. It is a hosted service.
