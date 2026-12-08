# Q-DAS

Part of Hexagon since 2015. Its best-known program is qs-STAT.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. The field numbers below are leads.

## At a glance

- **Family:** 11, quality (statistics for process control).
- **Memory for:** measured characteristics of parts, in a text format that measuring machines of every make can write, and the statistical evaluation of them.
- **Engine:** capability and measurement-system statistics computed exactly as each car maker specifies.
- **Speak to it:** its data files, which are text.
- **Unlike its family:** it defined how the German car industry exchanges measurement data and how it calculates capability. The software ships with each car maker's own evaluation rules, so a supplier's figure is computed the way the customer will check it.

## Made because

Founded near Heidelberg in 1988. Every car maker demanded capability figures from its suppliers, and every measuring machine stored results in its own format and every statistician computed the index a little differently. A common file format and agreed calculation rules ended the arguments about whose number was right.

## What it holds

The transfer format describes each characteristic and each value by numbered fields:

- **Part and characteristic description** (in a `.dfd` file, or the first part of a `.dfq` file): fields such as K1001 (part number), K2001 (characteristic number), K2002 (its description), K2101 (nominal), K2110 and K2111 (lower and upper specification limits), K2142 (unit).
- **Values** (in a `.dfx` file, or the rest of the `.dfq`): the measured value with fields such as K0004 (date and time), K0006 (batch), K0008 (operator), K0010 (machine).

An **evaluation strategy** is a named set of rules: which distribution model to fit, how to treat outliers, which index to report.

## The six things

For a single measured value the format carries who, when, on which machine and from which batch, and ties it to a numbered characteristic of a numbered part. It is an agreed envelope for one kind of report, used across companies.

## Patterns frozen in

C6 (which definition, which unit, as of when): the customer fixes the definition of the metric it will judge by. G14 (fix the envelope, leave the content), inside one industry.

## Without it

The format is text and the statistics are computation. What stays is the agreement between customer and supplier on how the number is worked out.

## Probes

None. Not installed here.
