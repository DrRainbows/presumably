# Lean

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead. The assistant's knowledge of recent work around this tool may be out of date.

## At a glance

- **Family:** 10, checking (analysis and proof). Open source.
- **Memory for:** as [Rocq](rocq.md): definitions, theorems and machine-checked proofs. Its community library of formal mathematics is very large and held in one repository.
- **Engine:** a small trusted kernel. It is also a general programming language.
- **Speak to it:** text files, a build tool (`lake`), and an editor extension that shows the state of a proof.
- **Unlike its family:** the proof checker mathematicians have taken up in numbers, and the one most used to check mathematics and code written by language models. A small kernel can stand behind what a model wrote.

## Made because

Started in 2013 at Microsoft Research and rewritten in 2021. Its makers wanted a system fast and pleasant enough for large collaborative projects. A community of mathematicians built a shared library on it, and research groups then adopted it as the judge for machine-generated proofs, because a proof it accepts needs no further trust in whoever, or whatever, wrote it.

## What it holds

- **Source files** of definitions, theorems and proofs.
- **A project** with a file pinning the exact version of the tool, and a list of the libraries it depends on.
- **`sorry`:** a placeholder for a missing proof. The build warns of every declaration that uses one.

## The six things

`#print axioms <theorem>` lists what a theorem rests on, including any `sorry`. Who wrote a proof matters less here than anywhere: the checker's acceptance is the authority.

## Speak to it

`lake build` builds a project and reports errors and uses of `sorry`. The sources are text.

## Hollow use

The statement proved is not the statement meant. The checker guarantees the proof, and only a person can say whether the theorem, as written, is the claim that was wanted.

## Without it

As Rocq.

## Probes

None. Not installed here.
