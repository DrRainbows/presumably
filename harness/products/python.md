# Python

The programming language. Open source.

## Status

Checked in part on 2026-11-26: version 3.11.1 is the Python of this project's environment, and the two scripts in this harness folder run under it (seen here). The rest was recalled the same day and is known well.

## At a glance

- **Family:** 20, finding out (designing experiments and statistics), and 5, detailed design and analysis.
- **Memory for:** nothing of its own. Scripts, data and results are files.
- **Engine:** a general language with libraries for arrays, tables, statistics, machine learning and plotting. Most of the tools in this family are driven from it.
- **Speak to it:** `python <file>`; `python -m pip list` prints the installed libraries and their versions.
- **Unlike its family:** it is a general language first. Analysis done in it joins straight on to everything else a program can do.

## Things an agent gets wrong

- **Which Python.** A machine has several, each with its own libraries. This one has at least two: the project's environment and a system one, and tools were found in each. Ask the interpreter where it lives before trusting what is installed.
- **Unknowns dropped quietly.** The usual table library leaves missing values out of a sum or a mean without saying so. That is the opposite of [R](r.md), and a common source of wrong totals.
- **Decimals.** `0.1 + 0.2 == 0.3` is false.
- **An environment nobody wrote down.** A result needs the list of library versions beside it.

## Same thing elsewhere

Its libraries are published at [PyPI](pypi.md). Its notebooks are [Jupyter](jupyter.md).

## Probes

```probes
python --version => Python 3
```
