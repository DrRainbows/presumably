# AFL++

The community's continuation of AFL (American Fuzzy Lop).

## Status

Recalled on 2026-11-26; known in outline. Not checked against the product. Every command below is a lead.

## At a glance

- **Family:** 10, checking (finding inputs that break it). Open source.
- **Memory for:** a growing collection of inputs that each reach some new part of a program, and separately, every input that made it crash or hang.
- **Engine:** it runs the program millions of times on altered inputs, watches which parts of the code each input exercises, and keeps the ones that reach somewhere new as the starting point for more.
- **Speak to it:** the `afl-fuzz` command line and the files in its output folder.
- **Unlike its family:** each failure it finds is a file. Feeding that file to the program reproduces the fault exactly, on anyone's machine.

## Made because

A Google security engineer released AFL in 2013. Random input testing had existed for decades and rarely got past a program's first checks. Guiding the search by what code each input reached made it find deep faults in widely used software within hours. After its author stopped maintaining it, researchers folded a decade of improvements into this successor.

## What it holds

In the output folder: `queue/` (the inputs kept), `crashes/` (one file per distinct crash), `hangs/`, and `fuzzer_stats`, a text file with how many runs were made, how many inputs are kept, how many crashes were saved, when the last new path was found, and how much of the program's branch map has been touched.

## The six things

A crash file is a report with a perfect basis. "No crashes" is a weak report unless it comes with how long the search ran, how much of the code it reached, and whether the checks that turn silent memory errors into crashes were switched on.

## Speak to it

Build the program with its compiler wrapper, then `afl-fuzz -i <seed folder> -o <output folder> -- <program> @@`. `afl-whatsup <output folder>` summarizes a run without touching it. `afl-tmin` shrinks a crashing input to its essentials.

## Hollow use

A run of an hour that reached a tenth of the code, reported as "fuzzed, nothing found".

## Without it

The findings are files. The search is computation, and it needs to run the real program.

## Probes

None. Not installed here.
