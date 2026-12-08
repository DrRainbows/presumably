# Isabelle

From the University of Cambridge and the Technical University of Munich.

## Status

Recalled on 2026-11-26; known thinly. Not checked against the product.

## At a glance

- **Family:** 10, checking (analysis and proof). Open source.
- **Memory for:** as [Rocq](rocq.md): definitions, theorems and machine-checked proofs.
- **Engine:** a small trusted kernel, with strong automation around it: it can hand a goal to outside automatic provers and rebuild their answer as a proof the kernel checks, and it can search for a counterexample before anyone tries to prove a false statement.
- **Speak to it:** text files, a build command, and its own editor.
- **Unlike its family:** its proofs can be written in a structured form that reads like a mathematical argument. It was used to prove an operating system kernel correct.

## Made because

Started in 1986 as a general framework for logics. Its best-known result is the proof, completed in 2009 by an Australian research group, that a small operating system kernel's code does exactly what its specification says. That kernel has since been used in defense and vehicle systems on the strength of the proof.

## Exits

`sorry` ends a proof without proving it, as `Admitted` does in Rocq, and a build must be told explicitly to allow it.

## Probes

None. Not installed here. Read the Rocq file and the family file.
