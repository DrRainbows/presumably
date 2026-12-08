# Nix

Open source.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 8, making (the software factory), and 6, product data and change.
- **Memory for:** exactly what a piece of software was built from, down to the compiler and every library.
- **Engine:** it builds each package apart from the rest of the machine, from declared inputs only, and stores the result under a name that contains a hash of all those inputs.
- **Speak to it:** its command line.
- **Unlike its family:** it applies "a build is a function of its inputs" to a whole computer. Two versions of anything can sit side by side because their names differ. An entire operating system can be one description, and every earlier state of it is kept and can be returned to.

## Made because

A doctoral thesis in the Netherlands, begun in 2003, on why installing software breaks other software, and how naming results by their inputs prevents it.

## What it holds

A store of results, each at `/nix/store/<hash>-<name>`. A project's `flake.nix`, and `flake.lock` with the exact revision of every input. Generations: the numbered past states of an environment.

## Speak to it

- `nix flake metadata` and `nix flake show` describe a project.
- `nix why-depends <a> <b>` says why one thing needs another.
- `nix-store --query --references <path>` lists what a result refers to.

Things an agent gets wrong: its language is unusual and its errors are hard to read. Parts in everyday use are still labelled experimental. After disputes among its developers in 2024 there are forks; ask which one is installed.

## Patterns frozen in

G3 (a name that does not change), G5 (nothing erased), G7 (computed, not stored).

## Probes

None. Not installed here.
