# SPARK

SPARK Ada, with its proof tool GNATprove. From AdaCore.

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (analysis and proof).
- **Memory for:** programs in a restricted form of the Ada language, with contracts on each subprogram, and for every check the tool attempts, whether it was proved.
- **Engine:** analysis of how data flows through the program, and proof by automatic provers that no run-time error can occur and that contracts hold.
- **Speak to it:** the `gnatprove` command line, which writes a summary file.
- **Unlike its family:** the language was cut down so that proof is practical for working engineers, and its makers offer a ladder of five levels of assurance so a project can choose how far to go for each part.

## Made because

It began in England in the 1980s for defense and aviation software, on the view that a language simple enough to analyse completely would cost less over a product's life than testing an unanalysable one. It has been used on aircraft, air traffic control, rail signalling, and recently on firmware at a large graphics chip maker.

## What it holds

- **Contracts** in the language itself: a precondition, a postcondition, and declarations of which global data a subprogram reads and writes.
- **The levels:** stone (the code is in the language subset), bronze (data flow is correct and everything is initialized), silver (no run-time errors), gold (key properties proved), platinum (full functional correctness).
- **The summary:** for each kind of check, how many were proved, how many **justified,** and how many left unproved.
- **A justification:** a line in the source that marks a failed check as a false alarm or as intentional, with a reason in words.
- **An assumption:** a statement the tool is told to take as true.

## Exits

A justification is the accepted difference, written in the source with its reason and counted in its own column of every report. An assumption is an ask on the world outside the proof.

## Patterns frozen in

C10 (rigor in proportion to consequence), as a named ladder.

## Speak to it

`gnatprove -P <project file> --level=2 --report=all`, then read `gnatprove.out`.

## Hollow use

Justifications with the reason "reviewed"; assumptions nobody checked against the hardware.

## Without it

Contracts are text. The proof needs the provers and a tool a certifier accepts.

## Probes

None. Not installed here.
