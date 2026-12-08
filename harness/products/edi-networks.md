# EDI networks

Services that carry standard business documents between companies. The largest is run by OpenText. SPS Commerce and Cleo are two others.

## Status

Recalled on 2026-11-26; known thinly. Not checked against any of them.

## At a glance

- **Family:** 18, integration and data (message pipes), and 9, supply chain.
- **Memory for:** documents in transit between trading partners (orders, acknowledgements, shipping notices, invoices), each partner's mailbox, and the mappings between each company's own format and the standard.
- **Engine:** translation, routing to the partner's mailbox, and checking of each document against the standard and the partner's own rules.
- **Unlike its family:** the oldest carriers of statements between strangers. The kinds of document are described in the [supply chain family file](../families/09-supply-chain.md).

## How the three differ

- **OpenText:** the largest network, descended from one that began in the 1960s, serving big companies in every industry.
- **SPS Commerce:** serves suppliers to large retailers. It does the mapping and the testing for the supplier as a service.
- **Cleo:** software and a service for mid-sized companies, known for the programs that carry the files.

## The six things

A receiver's system answers each document with a standard acknowledgement that says it arrived and was well formed. Receipt has been a stored message of its own here since the 1980s. It does not say the content was accepted.

## Exits

Large retailers fine a supplier whose shipping notice is late or wrong. A promise between strangers, kept by a penalty set out in advance.

## Patterns frozen in

F4 (say it back), B7 (a contract is a loop between strangers), A9 (a standard cut makes a market).

## Probes

None. They are hosted services.
