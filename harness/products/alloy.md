# Alloy

From Daniel Jackson's group at MIT.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 10, checking (analysis and proof). Open source.
- **Memory for:** a model of a design as sets of things and the relations between them, with facts that must hold and assertions to test.
- **Engine:** an analyser that searches for an example, or a counterexample, among all cases up to a small stated size, and draws what it finds.
- **Speak to it:** text files and a Java program.
- **Unlike its family:** made to be light. A few dozen lines and a small bound, on the wager that most design flaws show up in small cases.

## Made because

Formal methods had a reputation for needing weeks of work before giving anything back. This one was built so that a designer could write a model in an afternoon, press a button, and be shown a picture of a case they had not thought of. It has found flaws in published protocols and file system designs.

## The six things

As [TLA+](tla.md): assertions are asks on a design, and a check is a report with a stated basis, "no counterexample among cases up to this size".

## Probes

None. Not installed here. Read the TLA+ file and the family file.
