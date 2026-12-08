# Calibre

From Siemens (formerly Mentor Graphics).

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product.

## At a glance

- **Family:** 10, checking (chip verification). It also belongs to family 19, records between organizations.
- **Memory for:** every place where the physical layout of a chip breaks one of the manufacturer's rules, and whether the layout implements the intended circuit.
- **Engine:** geometric checking of billions of shapes, and comparison of the circuit extracted from the layout with the circuit that was designed.
- **Speak to it:** a command line that takes a rule file and writes a summary and a results database.
- **Unlike its family:** it is the check that both the design company and the chip factory accept. A design may be sent for manufacture only with a clean run, or with each remaining violation waived by the factory.

## Made because

A chip factory can only build layouts that obey thousands of geometric rules, different for every process. Checking a whole chip was impossible until a tool could exploit the repetition in a layout. This one could, in the late 1990s, and factories began to certify their rule files for it. That made its verdict the common reference between companies.

## What it holds

- **A rule deck:** the factory's rules, written by the factory in the tool's language and delivered with the process kit. It is the factory's ask in executable form.
- **A rule check run:** each violated rule, with the count and the location of every violation.
- **A layout-versus-circuit run:** a report that ends in a plain verdict of correct or incorrect, with the mismatched devices and nets.
- **Waivers:** violations the factory has agreed to accept, by rule and location.

## The six things

The ask (the deck) has a clear author with authority, the factory. The report is accepted by both sides because both run the same checker on the same deck. A waiver is an accepted difference between two companies, on record.

## Patterns frozen in

B7 (a contract is a loop between strangers), with the ask delivered as code. C7 (a gate before each step you cannot undo): releasing a design for manufacture.

## Hollow use

Little, at the gate itself: the factory reruns the check. Before the gate: violations waived inside the design company on the hope the factory will agree.

## Without it

Geometry checking is computation. What stays is the thing this tool supplies socially: one checker whose verdict two companies both accept.

## Probes

None. Not installed here.
