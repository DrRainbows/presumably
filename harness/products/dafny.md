# Dafny

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (analysis and proof). Open source.
- **Memory for:** programs written together with their specifications, in a language whose compiler refuses code it cannot prove correct.
- **Engine:** an automatic verifier that runs as the programmer types.
- **Speak to it:** the `dafny` command line. Verified programs are translated to an ordinary language (C#, Java, Go, Python, JavaScript, Rust) to run.
- **Unlike its family:** proof is part of writing the program. And it has a command that lists every place where the proof was assumed and not done.

## Made because

Created at Microsoft Research in 2008 to make verification feel like programming with a strict compiler. It is used at a large cloud provider for authorization and encryption libraries, and widely in teaching.

## What it holds

- **Methods** with `requires` and `ensures` clauses, **loop invariants,** and termination measures.
- **Ghost code:** definitions and lemmas that exist only for the proof.
- **Holes:** `assume` statements, declarations marked as axioms, methods with no body, and verification switched off for a declaration.

## Speak to it

`dafny verify <file>` checks. `dafny build` and `dafny run` compile and run. `dafny audit <file>` reports every hole.

## Exits

Each hole is an accepted difference in the proof. `dafny audit` is a list of all of them on demand, which few tools of any kind can give for their own exceptions.

## Hollow use

A specification that says less than the method's name suggests. Proofs that pass on one version of the verifier and time out on the next, patched with assumptions.

## Without it

As [SPARK](spark.md).

## Probes

None. Not installed here.
