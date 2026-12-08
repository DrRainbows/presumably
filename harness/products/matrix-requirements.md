# Matrix Requirements

Products: MatrixALM (design control) and MatrixQMS (quality procedures).

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every address below is a lead.

## At a glance

- **Family:** 3, needs and requirements, and 11, quality.
- **Memory for:** the design history of a medical device: requirements, specifications, risks, tests and the signed documents built from them.
- **Engine:** trace rules. Each category of item states which other categories it must link to, and items that break a rule are flagged.
- **Speak to it:** a web interface returning JSON, with a token.
- **Unlike its family:** made only for medical devices, by people from that trade. Its categories and its signed documents follow what an auditor of a medical device asks to see.

## Made because

A small German company founded around 2014 by engineers who had built medical device software and had assembled design history files by hand. Start-ups making devices or medical software need the file a regulator expects (ISO 13485, IEC 62304, ISO 14971, the FDA's rules) and have nobody to run a large tool.

## What it holds

- **Project > categories > items.** Categories are configured; typical ones are `REQ`, `SPEC`, `RISK`, `TC` (test case), `XTC` (an executed test), `DOC` (a document definition) and `SIGN` (a signed, frozen document). Item ids are the category and a number (`REQ-12`); folders have ids too.
- **Links up and down** between items, checked against the trace rules.
- **Risk items** with the structure of ISO 14971: hazard, harm, probability and severity before and after controls, with the controls linked to requirements and tests.
- **Signed documents:** a `DOC` gathers items into a report; signing it produces a `SIGN` item that never changes.
- History of every item; labels; reviews.

## The six things

As the family, with a gain on "who, and with what authority": a signed document records named people signing a frozen set of items on a date, with the meaning of each signature (author, reviewer, approver).

## Speak to it

`https://<name>.matrixreq.com/rest/1/<project>/item/<id>` reads an item; the project's settings and categories are readable the same way. Send the token as `Authorization: Token <token>`. Recalled, not certain.

## Hollow use

As the family, and: links added to satisfy a trace rule; risk probabilities lowered after controls with no test linked to the control; documents signed by all signers on the same afternoon.

## Without it

As the family. What stays is the signed, frozen document: a record that the maker and the regulator both accept.

## Probes

None. Not installed here.
