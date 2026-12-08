# Rocq

Called Coq until 2025. From INRIA, France.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (analysis and proof). Open source.
- **Memory for:** definitions, statements and their proofs, written by people with machine help, and checked line by line by a small trusted program.
- **Engine:** the checker. Whatever was used to find a proof, the kernel accepts it only if every step is valid.
- **Speak to it:** text files compiled from the command line, and editors that show the state of a proof as it is written.
- **Unlike its family:** a proof here holds for all cases with no bound. The price is human effort: major results took teams years.

## Made because

It began in 1984 as an implementation of a logic in which programs and proofs are the same kind of object. It has been used to prove a C compiler correct, so that the compiler cannot introduce a fault into flight software, to verify cryptographic code that ships in web browsers, and to check long mathematical proofs.

## What it holds

- **Source files** (`.v`) of definitions, theorems and proof scripts.
- **A theorem** is accepted only when its proof is complete and checked.
- **`Admitted`:** ends a proof without finishing it. The statement is then taken as given.
- **Axioms:** statements assumed without proof.

## The six things

A proven theorem is a report with the strongest basis there is, and the basis can be asked for: `Print Assumptions <theorem>` lists every axiom and every admitted statement the theorem depends on.

## Exits

`Admitted` is the accepted difference in a proof: "we will take this as true". It stays visible to anyone who asks for the assumptions.

## Speak to it

Compile a file with the compiler command (`coqc`, or `rocq compile` in new versions). Search the sources for `Admitted` and `Axiom` to see what is assumed.

## Hollow use

A development announced as verified whose key lemmas are admitted, or whose theorem states something weaker than what the title claims.

## Without it

Proofs are text. What stays is the small checker that everyone trusts, and people who can say whether the theorem proved is the one that was wanted.

## Probes

None. Not installed here.
