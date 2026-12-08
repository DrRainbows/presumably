# Tessy

From Razorcat, Berlin.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 10, checking (software for certified code).
- **Memory for:** unit and integration tests of embedded C and C++, and the reasoning by which the test cases were chosen.
- **Engine:** as [VectorCAST](vectorcast.md), plus a method for designing tests: the classification tree.
- **Speak to it:** its own program, with a batch mode. It runs tests through the debuggers embedded teams already use.
- **Unlike its family:** it records why these test cases and not others. A classification tree splits each input into classes that should behave alike, and test cases are combinations of classes, so the choice of cases can be reviewed.

## Made because

The classification tree method came out of a German car maker's research in the early 1990s, and this tool grew from it. The safety standards ask not only that tests exist but that they were derived systematically.

## The six things

It adds basis for the test set itself: the tree is the argument that the cases cover the input space.

## Probes

None. Not installed here. Read the family file.
