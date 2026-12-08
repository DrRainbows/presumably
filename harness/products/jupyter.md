# Jupyter

Open source.

## Status

Checked in part on 2026-11-26 against the copy installed in this machine's system Python: its version report lists the notebook program 6.5.2, nbconvert 7.2.8 and nbformat 5.7.3, and says JupyterLab is not installed (seen here). No notebook was opened or run. The rest was recalled the same day and is known well.

## At a glance

- **Family:** 20, finding out (computing notebooks), and 16, speech.
- **Memory for:** a notebook: cells of text and of code, with the output each code cell gave when it last ran, in one file.
- **Engine:** a "kernel", a running copy of a programming language, to which cells are sent. Python is the usual one; there are kernels for many languages.
- **Speak to it:** the file is JSON and can be read without the program. `jupyter nbconvert --to script <file>` writes out just the code.
- **Unlike its family:** the common form in which analysis is written, shown and taught, since 2014.

## What it holds

A file ending `.ipynb`. Each code cell has its source, its outputs (text, tables, pictures) and a number saying when in the session it was run. The file also names the kernel. It does not record which versions of which libraries were installed.

## Things an agent gets wrong

- **Trusting the output on the page.** Cells can be run in any order and edited afterwards. The numbers beside them show the order; an output may come from code that is no longer there.
- **Forgetting hidden state.** A variable set by a cell that was later deleted is still alive in the kernel.
- **Running a notebook from someone else.** It is their program.
- **Sharing a notebook with its outputs.** They can contain data and secrets.
- **Comparing two versions as text.** The JSON and the stored pictures make differences hard to read.

## The six things

A notebook mixes the claim, the code and the result, which is its strength. It keeps no date for a result and no record of the environment, which is its weakness as a record.

## Same thing elsewhere

[Quarto](quarto.md), [marimo](marimo.md) and [Observable](observable.md) each answer one of those weaknesses.

## Probes

```probes
jupyter --version => nbconvert
```
