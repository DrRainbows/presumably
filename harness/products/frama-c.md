# Frama-C

From the French atomic energy commission's software laboratory (CEA LIST) and INRIA.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (analysis and proof). Open source.
- **Memory for:** what each function of a C program requires and guarantees, written as contracts in comments, and for each such property whether it has been proven.
- **Engine:** several analysers that share one contract language: one computes every value each variable can take and raises alarms; one turns contracts into proof obligations and hands them to automatic provers; one turns contracts into checks that run with the program.
- **Speak to it:** the `frama-c` command line.
- **Unlike its family:** the contract is in the source file, in a standard notation, so the ask travels with the code that must meet it.

## Made because

It grew from analysers written for French nuclear and aerospace software. Its makers wanted one platform where different kinds of analysis could work on the same code and combine their results, with a common language for saying what the code is supposed to do.

## What it holds

- **A contract** in the ACSL notation, above a function:

      /*@ requires \valid(p);
          assigns *p;
          ensures *p == \old(*p) + 1; */
      void incr(int *p);

  `requires` is what the function asks of its caller. `ensures` is what it promises in return. `assigns` limits what it may change.
- **Loop invariants and assertions** in the same notation inside the code.
- **A status for every property,** combined across analysers: valid, valid under hypothesis, unknown, invalid, dead (never reached).

## The six things

It marks kind inside code: `requires` is an ask, `ensures` is a promise, and a proven status is a report. "Valid under hypothesis" says the proof rests on something else that is not yet proven, so the basis is tracked.

## Speak to it

`frama-c -eva <files>` runs the value analysis. `frama-c -wp -wp-rte <files>` attempts proofs of contracts and of the absence of run-time errors.

## Patterns frozen in

G1 (shall, will, is), written into the program. B2 (agree at the cut): a contract is the agreement between a function and its callers.

## Hollow use

Contracts so weak they prove nothing useful; properties left "unknown" and reported as "no errors found".

## Without it

Contracts are text. The proof needs the provers.

## Probes

None. Not installed here.
