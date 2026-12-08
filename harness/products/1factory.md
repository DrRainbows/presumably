# 1factory

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 11, quality (inspection), and 8, making.
- **Memory for:** every dimension and note on a drawing as a numbered characteristic with its tolerance, and every measurement taken of each characteristic on each part.
- **Engine:** reading a drawing and numbering its characteristics automatically; control charts as data arrives; building the first-article report in the aerospace form.
- **Speak to it:** a hosted application used at the machine and in the inspection room. Data comes in by hand, from gauges and from measuring machines. An interface for programs is not known to the assistant.
- **Unlike its family:** it works at the level of the single characteristic. The balloon number on the drawing is the id of an ask, the inspection plan says how it will be checked, and each measurement is a report against it, by serial number.

## Made because

Founded in California in 2013 for machine shops and the companies that buy from them. A first-article inspection report for an aerospace part means numbering every characteristic on the drawing by hand, measuring each, and typing the results into a form: days of work per part number. Customers then wanted to see suppliers' inspection data before parts shipped, not after they failed at receiving.

## What it holds

- **A ballooned drawing:** each characteristic numbered, with nominal, tolerance and the instrument to use.
- **An inspection plan** per operation: which characteristics, how often.
- **Measurements** by part or serial number, with who, when and which gauge.
- **First-article reports** (the three forms of AS9102) and production part approval packages.
- **Nonconformances** raised from a failing measurement.
- **Gauges** with calibration dates, and a view for customers of their suppliers' data.

## The six things

Close to complete at its scale: each measurement answers a numbered characteristic of a drawing at a revision, and names the person, the time and the gauge.

## Patterns frozen in

C3 (every ask says how it will be answered), one dimension at a time. B8 (see past your supplier).

## Hollow use

Measurements that are all exactly nominal; the same value entered for every part in a lot.

## Without it

The records fit a plain record. Reading a drawing is now within a language model's reach. The measurement is not.

## Probes

None. It is a hosted service.
