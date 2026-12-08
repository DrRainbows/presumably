# CBMC

The C Bounded Model Checker.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every option below is a lead.

## At a glance

- **Family:** 10, checking (analysis and proof). Open source.
- **Memory for:** nothing lasting of its own. Proofs are kept as small harness programs in the code repository and rerun on every change.
- **Engine:** it turns a C or C++ program, with every loop unrolled a stated number of times, into one large logical formula and asks a solver whether any input can violate an assertion or cause a memory error. If one can, it prints that input and the path.
- **Speak to it:** the `cbmc` command line, with output as text, JSON or XML.
- **Unlike its family:** a failure comes with a concrete counterexample. A success is a proof up to the stated bound, and the tool can check that the bound was enough.

## Made because

Written in the early 2000s at Carnegie Mellon by students of one of the inventors of model checking, to bring that technique from hardware to C code. It is used today on cryptographic libraries, operating system kernels and boot code at a large cloud provider, where the proofs run automatically on every proposed change.

## What it holds

- **A proof harness:** a function that sets up inputs with no fixed value, states assumptions about them, calls the code, and asserts what must hold.
- **Properties checked:** user assertions, array bounds, pointer validity, arithmetic overflow, memory leaks, as chosen by options.
- **Result per property:** success, failure (with a trace), or unknown.

## The six things

Each proof states its basis in code: the assumptions in the harness and the unwinding bound. A reader can see exactly what was assumed.

## Speak to it

`cbmc <file> --unwind <n> --bounds-check --pointer-check --trace`. Add `--unwinding-assertions` to fail if a loop could run longer than the bound, and `--json-ui` for output a program can read.

## Hollow use

- Assumptions in the harness that rule out the interesting inputs.
- A bound too small, without the check that would say so.

## Without it

Harnesses are text. The proof needs the solver.

## Probes

None. Not installed here.
